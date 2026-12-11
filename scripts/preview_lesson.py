"""Adapt the reviewed Lesson 1.1 export for local review or publication."""
from argparse import ArgumentParser
from csv import DictWriter
from hashlib import sha256
from html import escape
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

from bs4 import BeautifulSoup
from markupsafe import Markup

import build
from published_lesson import ASSET_PATH, ASSET_TOKEN, IMPORT, LIBRARY, ROUTE
from serve import create_server


PILOT = build.ROOT / LIBRARY
OUTPUT = build.WORK / "lesson-1-1-preview"
SOURCE_HASH = "eebe29047be3e1ed3881249c8fcca635849460574a0a49aa0536612ab9a77c22"
CONVERSION_POINT = "temp.innerHTML=s;restoreProse(temp);patch(block,temp);"
RUNTIME_FILES = ("katex/katex.min.js", "lesson.mjs")
LIVE_FORMULA_PARTS = {27, 43, 55}


def authored_runtime(source, supplements, equations, public, translations):
    _, _, lesson = (str(tag.string) for tag in source.select("script"))
    if lesson.count(CONVERSION_POINT) != 1:
        raise ValueError("The reviewed lesson rendering boundary changed")
    adapter = (PILOT / "adapter.js").read_text(encoding="utf-8")
    renderer = lesson.replace(
        CONVERSION_POINT,
        "const parsed=document.createElement('template');parsed.innerHTML=s;"
        "restoreProse(parsed.content);temp.append(parsed.content);adaptLessonPart(temp,i);patch(block,temp);",
    )
    renderer = renderer.replace("d.querySelector('textarea').value=t;", "d.querySelector('textarea').value=lessonText(t);")
    renderer = renderer.replace('"My result for Lesson 1.1 is "+', 'lessonText("My result for Lesson 1.1 is")+" "+')
    renderer = renderer.replace(
        'q.q+" My answer: "+q.opts[answers[i]]',
        'lessonText(document.documentElement.lang==="fa"?(i+1)+". "+q.q:q.q)+" "+lessonText("My answer:")+" "+lessonText(q.opts[answers[i]])',
    ).replace('+" Please evaluate my understanding."', '+" "+lessonText("Please evaluate my understanding.")')
    renderer, count = re.subn(r"^function typeset\(root\).*?$",
                              "function typeset(root){typesetLessonMath(root);}", renderer, flags=re.M)
    startup = 'render(); MathJax.startup.promise.then(()=>typeset(document.getElementById("lesson")));'
    if count != 1 or renderer.count(startup) != 1:
        raise ValueError("The reviewed math rendering boundary changed")
    renderer = renderer.replace(startup, "render(); localizeLesson(document.getElementById('lesson-extras')); revealReferencedEquation();")
    state = (
        f"const previewMedia = {json.dumps(supplements, ensure_ascii=False)};\n"
        f"const equationReferences = {json.dumps(equations, ensure_ascii=False)};\n"
        f"const publicEdition = {json.dumps(public)};\n"
        f"const persianLesson = {json.dumps(translations, ensure_ascii=False)};\n"
    )
    return state + adapter + "\n" + renderer


def snapshot(runtime, dialog, browser_path, lang="en"):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=browser_path)
        page = browser.new_page()
        page.route("http*/**", lambda route: route.abort())
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.set_content(f'<!doctype html><html lang="{lang}"><base href="http://127.0.0.1/"><div id="lesson"></div>{dialog}')
        page.add_script_tag(path=PILOT / RUNTIME_FILES[0])
        page.add_script_tag(content=runtime, type="module")
        page.locator("#lesson > section.part").first.wait_for()
        payload = page.locator("#lesson").evaluate("""root => {
            const copy = root.cloneNode(true);
            for (const element of copy.querySelectorAll('figure img, figure .visual-fallback')) {
                element.removeAttribute('hidden');
            }
            const outline = [...copy.querySelectorAll('h2, h3')].map(heading => {
                const text = heading.cloneNode(true);
                for (const math of text.querySelectorAll('.tex')) {
                    math.textContent = math.dataset.tex.replace(/^\\\\mathbf\\s+/, '');
                }
                return [heading.id, text.textContent.trim(), Number(heading.tagName.slice(1))];
            });
            return {html: copy.innerHTML, outline};
        }""")
        if errors:
            raise RuntimeError(f"Lesson renderer failed: {errors}")
        payload["extras"] = page.locator("#lesson-extras").inner_html()
        browser.close()
    return payload


def index_equations(part_html):
    soup = BeautifulSoup(part_html, "html.parser")
    result = {}
    heading = "Lesson 1.1"
    for part, section in enumerate(soup.select("section.part")):
        formula = 0
        for element in section.select("h2, h3, .tex.display"):
            if element.name in {"h2", "h3"}:
                heading = " ".join(str(text).strip() for text in element.find_all(string=True, recursive=False) if str(text).strip())
                continue
            if part not in LIVE_FORMULA_PARTS:
                index = len(result) + 1
                result[f"{part}:{formula}"] = {"number": f"1.{index}", "anchor": f"eq-1-1-{index}", "title": heading}
            formula += 1
    return result


def inventory(part_html, media):
    soup = BeautifulSoup(part_html, "html.parser")
    figures = []
    for position, figure in enumerate(soup.select("figure.visual"), 1):
        topic = figure["title"]
        image = figure.select_one("img:not([data-supplement]), a[data-original-image]")
        supplement = media.get(topic, {})
        figures.append({
            "slot": f"1.1-{position:02d}", "topic": topic,
            "source_image": (image.get("src") or image.get("href")) if image else "",
            "source_page": figure.select_one(".image-link")["href"],
            "addition": supplement.get("file", ""),
            "addition_credit": supplement.get("credit", ""),
            "addition_source": supplement.get("source", ""),
            "addition_license": supplement.get("license", ""),
            "status": "credited local visual" if supplement else "source link and export schematic",
        })
    return soup, figures


def equation_index(equations, translations):
    groups = {}
    for entry in equations.values():
        groups.setdefault(entry["title"], []).append(entry)
    paragraphs = []
    for heading, items in groups.items():
        links = " ".join(f'<a href="#{entry["anchor"]}">({entry["number"]})</a>' for entry in items)
        title = translations.get(heading, heading)
        paragraphs.append(f"<li>{escape(title)} {links}</li>")
    summary = translations.get("Equation references", "Equation references")
    return f'<details class="equation-index"><summary>{summary}</summary><ul>' + "".join(paragraphs) + "</ul></details>"


def compose(source_path, prefix, browser_path, public=False, lang="en"):
    source_bytes = source_path.read_bytes()
    if sha256(source_bytes).hexdigest() != SOURCE_HASH:
        raise ValueError("Use the reviewed Bioelectromagnetics_Lesson_1.1_Revised.html export")
    source = BeautifulSoup(source_bytes, "html.parser")
    media = build.load_json(PILOT / "media.json")
    supplements = {topic: {**item, "src": f"{prefix}media/{item['file']}"} for topic, item in media.items()}
    for item in media.values():
        if not (PILOT / "media" / item["file"]).is_file():
            raise ValueError(f"Missing credited media: {item['file']}")
    translations = build.load_json(PILOT / "fa.json")
    note = str(source.select_one("details.export-note"))
    dialog = f'<div id="lesson-extras">{note}{source.select_one("#copy-dialog")}</div>'
    initial = snapshot(authored_runtime(source, supplements, {}, public, translations), dialog, browser_path)
    equations = index_equations(initial["html"])
    runtime = authored_runtime(source, supplements, equations, public, translations)
    capture = snapshot(runtime, dialog, browser_path, lang=lang)
    soup, figures = inventory(initial["html"], media)
    if len(figures) != 34 or len(soup.select(".tex > .katex, .tex > .katex-display")) != 89 or len(soup.select("section.part")) != 75:
        raise ValueError("The adapted export is missing part of the reviewed lesson")
    localized = BeautifulSoup(capture["html"], "html.parser")
    if len(localized.select(".lesson-equation-number")) != len(equations):
        raise ValueError("One or more display equations lost their reference")
    index = equation_index(equations, translations if lang == "fa" else {})
    article = f'<div class="pilot-lesson">{index}<div id="lesson">{capture["html"]}</div>{capture["extras"]}</div>'
    prose = " ".join(localized.stripped_strings)
    print(f"{lang}: {len(figures)} figure slots, 89 equations ({len(equations)} numbered) and 75 content blocks.", flush=True)
    return article, runtime, capture["outline"], prose, figures


def add_shell(page, chapters, article, outline, asset_url, styles):
    book = build.make_environment().get_template("page.html")
    prefix = asset_url(ASSET_PATH)
    page.update(status="draft", html=Markup(article), outline=outline)
    html = book.render(
        page=page, chapters=chapters, url=asset_url, styles=styles,
        repository=None, primary=build.PRIMARY, images={}, **build.locale_context(page, asset_url),
    )
    scripts = "".join(
        f'<script {"type=module " if name.endswith(".mjs") else "defer "}src="{prefix}{name}"></script>\n'
        for name in RUNTIME_FILES
    )
    html = html.replace("</head>", f'<meta name="robots" content="noindex, nofollow">\n{scripts}</head>', 1)
    label = ('</h1><p class="pilot-preview-label">Local lesson preview · 1.1</p>'
             f'<div class="document-actions"><a href="{prefix}image-inventory.csv" download>Image inventory and credits</a></div>')
    return html.replace("</h1>", label, 1)


def copy_book():
    output = OUTPUT.resolve()
    if output != OUTPUT or output.parent != build.WORK:
        raise ValueError("Unexpected local preview output")
    if output.exists():
        shutil.rmtree(output)
    shutil.copytree(build.PUBLIC, output)
    return output


def write_inventory(destination, figures):
    with destination.open("w", newline="", encoding="utf-8-sig") as file:
        writer = DictWriter(file, fieldnames=figures[0].keys())
        writer.writeheader()
        writer.writerows(figures)


def assemble(source, base, browser):
    def url(path):
        return build.site_url(base, path)

    article, runtime, outline, _, figures = compose(source, url(ASSET_PATH), browser)
    output = copy_book()
    static = output / ASSET_PATH
    static.mkdir(exist_ok=True)
    for folder in ("katex", "media"):
        shutil.copytree(PILOT / folder, static / folder, dirs_exist_ok=True)
    shutil.copyfile(PILOT / "lesson.css", static / "lesson.css")
    (static / "lesson.mjs").write_text(runtime, encoding="utf-8")
    write_inventory(static / "image-inventory.csv", figures)

    project, = build.load_json(build.EXPORT / "config.json")["projects"]
    pages, chapters, _ = build.load_pages(project)
    draft, = (page for page in pages if page["route"] == ROUTE)
    styles = [url(f"{ASSET_PATH}katex/katex.min.css"), url(f"{ASSET_PATH}lesson.css")]
    (output / ROUTE / "index.html").write_text(add_shell(draft, chapters["en"], article, outline, url, styles), encoding="utf-8")


def prepare_publication(source, browser, lang):
    article, runtime, outline, prose, figures = compose(source, ASSET_TOKEN, browser, public=True, lang=lang)
    directory = build.ROOT / IMPORT
    directory.mkdir(parents=True, exist_ok=True)
    suffix = "-fa" if lang == "fa" else ""
    for name, value in {
        f"article{suffix}.html": article,
        f"outline{suffix}.json": json.dumps(outline, ensure_ascii=False, indent=2),
        f"search{suffix}.txt": prose,
    }.items():
        (directory / name).write_text(value + "\n", encoding="utf-8")
    if lang == "en":
        (directory / "lesson.mjs").write_text(runtime + "\n", encoding="utf-8")
        write_inventory(directory / "image-inventory.csv", figures)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--browser", default=os.environ.get("BIOEM_BROWSER"))
    parser.add_argument("--base-url", default="/biem-book")
    parser.add_argument("--reuse-book", action="store_true", help="Reuse a matching local academy build")
    parser.add_argument("--prepare-publication", action="store_true", help="Export the reviewed public edition to the import directory")
    parser.add_argument("--serve", action="store_true")
    parser.add_argument("--port", type=int, default=8011)
    args = parser.parse_args()
    base = args.base_url.rstrip("/")
    if args.prepare_publication:
        prepare_publication(args.source, args.browser, "en")
        prepare_publication(args.source, args.browser, "fa")
        return
    if not args.reuse_book:
        subprocess.run(
            [sys.executable, str(build.ROOT / "scripts" / "build.py"), "--base-url", base],
            cwd=build.ROOT, check=True,
        )
    else:
        html = (build.PUBLIC / "index.html").read_text(encoding="utf-8")
        if f'href="{build.site_url(base, "_bioem/site.css")}"' not in html:
            parser.error("--base-url must match the existing local academy build")
    assemble(args.source, base, args.browser)
    if args.serve:
        with create_server(base, args.port, public=OUTPUT) as server:
            print(f"http://127.0.0.1:{server.server_port}{base}/{ROUTE}", flush=True)
            server.serve_forever()


if __name__ == "__main__":
    main()
