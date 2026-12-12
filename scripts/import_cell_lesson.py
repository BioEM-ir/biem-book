"""Import the supplied Cell Biology and Organization lesson into the Academy reader."""
from argparse import ArgumentParser
import base64
import csv
from hashlib import sha256
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup

from import_extended_lessons import USER_INTERFACE
from import_wave_lesson import add_equations
from published_lesson import WAVE_ASSET_TOKEN
from wave_translation import catalog_keys, original_text, translate_lesson


ROOT = Path(__file__).resolve().parents[1]
NAME = "lesson-2-1"
SOURCE_DIGEST = "242c0f4aa437e7d6380ea105ebf21aa25e8af0d6058bd381036fb567ae717187"
DESTINATION = ROOT / "imports" / NAME
MEDIA = ROOT / "preview" / NAME / "media"
THEME = ROOT / "theme/static"
UI = {
    **USER_INTERFACE,
    "Lesson 2.1": "درس ۲٫۱",
    "Expand view": "بزرگ‌نمایی",
    "Enlarge illustration": "بزرگ‌نمایی شکل",
    "Copy Python": "کپی کد پایتون",
    "Continue reading": "ادامهٔ مطالعه",
    "Double-click to copy LaTeX": "برای کپی لاتک دوبار کلیک کنید",
    "Browser storage is unavailable. Export progress to keep a copy.": (
        "ذخیره‌سازی در مرورگر در دسترس نیست. برای نگه‌داشتن پیشرفت، خروجی بگیرید."
    ),
    "Clear checklist selections, examination scores, worksheet entries and reading progress?": (
        "انتخاب‌های فهرست وارسی، نمره‌های آزمون، داده‌های کاربرگ و پیشرفت مطالعه پاک شوند؟"
    ),
    "Downloaded": "دریافت شد",
}


def source_document(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != SOURCE_DIGEST:
        raise ValueError(f"{path.name} differs from the reviewed Lesson 2.1 export")
    return BeautifulSoup(raw, "html.parser")


def label(english, lang):
    return UI.get(english, english) if lang == "fa" else english


def prepare_article(document, soup):
    main = soup.main
    main.header.h1.decompose()
    for heading in main.select("h1"):
        heading.name = "h4"
    main.header["id"] = "cell-lesson-start"
    main.header.select_one("p.note").decompose()
    main.footer.decompose()
    for anchor in main.select("[href='#top']"):
        anchor["href"] = "#cell-lesson-start"
    for node in main.find_all(True):
        for attr in tuple(node.attrs):
            if attr.startswith("on"):
                del node[attr]
    for svg in main.select("svg"):
        svg["data-translation-skip"] = ""
    for element in main.select("details.originals"):
        # Keep the annotated export references without including them in the reader outline.
        element["class"].append("source-reference")
    for math in main.select("[data-tex]"):
        math.name = "span"
        math["class"] = ["math-display"]
        math["data-math"] = "block"
        math["data-display"] = "true"
        math["dir"] = "ltr"
        math.string = math["data-tex"]
    assert len(main.select("[data-math=block]")) == len(document.main.select("[data-tex]")) == 89
    for math in main.select("math"):
        tex = math.select_one("annotation[encoding='application/x-tex']")
        if tex is None:
            math["data-translation-skip"] = ""
            continue
        token = soup.new_tag("span", attrs={
            "class": "math-inline", "data-math": "inline", "data-display": "false",
            "dir": "ltr", "data-tex": tex.get_text(),
        })
        token.string = tex.get_text()
        math.replace_with(token)
    for widget in main.select("div.lab[id^='lab-'], #milestones"):
        widget["data-authored-widget"] = ""
    return main


def retain_media(main, document, lang, translations, manifest):
    original_images = document.select("main figure img")
    figures = main.select("figure:has(img)")
    assert len(original_images) == len(figures) == 20
    rows = []
    for figure, original in zip(figures, original_images, strict=True):
        image = figure.img
        encoded = original["src"].split(",", 1)[1]
        data = base64.b64decode(encoded, validate=True)
        digest = sha256(data).hexdigest()
        caption = figure.figcaption
        link = caption.select_one("a[href]")
        record = {"slot": figure.get("data-image-line", ""), "alt": original["alt"],
                  "source": link["href"] if link else "", "file": "", "credit": "",
                  "license": "", "license_url": "", "status": "source link"}
        if digest in manifest:
            entry = manifest[digest]
            record.update({column: value for column, value in entry.items() if column in record})
            local = MEDIA / entry["file"]
            if "replacement" in entry:
                if not local.is_file() or sha256(local.read_bytes()).hexdigest() != entry["replacement"]:
                    raise ValueError(f"Missing verified replacement {local.name}")
                for attribute in ("width", "height"):
                    image.attrs.pop(attribute, None)
                image["alt"] = entry["alt_fa"] if lang == "fa" else entry["alt"]
                caption.clear()
                caption.append(entry["caption_fa"] if lang == "fa" else entry["caption"])
                credit = BeautifulSoup("", "html.parser")
                if entry["source"]:
                    owner = credit.new_tag("a", href=entry["source"])
                    owner.string = entry["credit"]
                    caption.extend([" · ", owner])
                else:
                    caption.extend([" · ", entry["credit"]])
                if entry["license_url"]:
                    license_link = credit.new_tag("a", href=entry["license_url"])
                    license_link.string = entry["license"]
                    caption.extend([" · ", license_link])
            else:
                local.write_bytes(data)
                if lang == "fa":
                    image["alt"] = translations.get(original["alt"], original["alt"])
            image["src"] = WAVE_ASSET_TOKEN + "media/" + local.name
            image["loading"] = "lazy"
            image.parent["aria-label"] = f'{label("Enlarge illustration", lang)} · {image["alt"]}'
            figure["class"] = ["media", "extended-figure"]
        else:
            image.parent.decompose()
            figure["class"] = ["extended-reference"]
        rows.append(record)
    return rows


def add_code_files(main, soup, lang):
    for details in main.select("details.code[data-file]"):
        filename = details["data-file"]
        if filename not in {"brownian.py", "dielectric.py"}:
            raise ValueError(f"Unexpected Python filename {filename}")
        code = details.select_one(".copy-source")
        program = code.get_text()
        compile(program, filename, "exec")
        (DESTINATION / filename).write_text(program.rstrip("\n") + "\n", encoding="utf-8")
        code.decompose()
        visible = details.pre
        visible["dir"] = "ltr"
        visible.clear()
        listing = soup.new_tag("code", attrs={"class": "language-python"})
        listing.string = program
        visible.append(listing)
        details["class"].append("codewrap")
        tools = details.select_one(".tools")
        copy = soup.new_tag("button", type="button", attrs={"data-copy-code": ""})
        copy.string = label("Copy Python", lang)
        download = soup.new_tag("a", href=WAVE_ASSET_TOKEN + filename, download=filename,
                                attrs={"class": "file-link"})
        download.string = label("Download Python", lang)
        tools.extend([copy, download])


def add_reader_controls(main, soup, lang, *, name=NAME):
    offline = soup.new_tag("button", type="button", id="download-lesson", attrs={
        "data-filename": f"{name}-{lang}.html",
        "data-original-url": WAVE_ASSET_TOKEN + f"{name}-{lang}.html",
    })
    offline.string = label("Download this lesson for offline use", lang)
    expanded = soup.new_tag("dialog", id="expanded", attrs={"class": "cell-expanded"})
    close = soup.new_tag("button", type="button", id="expand-close")
    close.string = label("Close", lang)
    expanded.extend([close, soup.new_tag("div", id="expanded-body")])
    status = soup.new_tag("p", id="copy-status", attrs={"class": "sr-only", "role": "status"})
    main.select_one("#storage-status")["role"] = "status"

    copy_dialog = soup.new_tag("dialog", attrs={"class": "extended-copy"})
    form = soup.new_tag("form", method="dialog")
    close_copy = soup.new_tag("button", type="submit")
    close_copy.string = label("Close", lang)
    form.append(close_copy)
    copy = soup.new_tag("button", type="button", attrs={"class": "copy"})
    copy.string = label("Copy", lang)
    field = soup.new_tag("textarea", readonly=True, rows="7", attrs={"aria-label": label("Copy", lang)})
    copy_status = soup.new_tag("p", attrs={"class": "status", "role": "status"})
    copy_dialog.extend([form, field, copy, copy_status])
    main.extend([offline, expanded, status, copy_dialog])


def style_article(main, soup, lang):
    for block in main.select(".table-wrap"):
        block["class"].append("table-scroll")
        block["tabindex"] = "0"
        block["role"] = "region"
        block["aria-label"] = label("Scrollable data table", lang)
    for heading in main.select("h4[id^='worked-example']"):
        callout = soup.new_tag("section", attrs={
            "class": "lecture-callout lecture-example", "aria-labelledby": heading["id"],
        })
        heading.insert_before(callout)
        heading["class"] = ["lecture-callout-label"]
        for element in [heading, *heading.next_siblings]:
            if element is not heading and getattr(element, "name", "") in {"h2", "h3", "h4"}:
                break
            callout.append(element.extract())
    for svg in main.select("[data-translation-skip]"):
        del svg["data-translation-skip"]


def edition(document, lang, translations, manifest):
    soup = BeautifulSoup(str(document.main), "html.parser")
    main = prepare_article(document, soup)
    if lang == "fa":
        used = set(catalog_keys(main))
        translate_lesson(main, {key: value for key, value in translations.items() if key in used}, soup)
    rows = retain_media(main, document, lang, translations, manifest)
    add_code_files(main, soup, lang)
    add_reader_controls(main, soup, lang)
    style_article(main, soup, lang)
    outline = [[node["id"], node.get_text(" ", strip=True), 2 if node.name == "h2" else 3]
               for node in main.select("h2[id], h3[id]")
               if not node.find_parent(["figure", "details"])]
    add_equations(main, soup, lambda text: label(text, lang), lesson=1, previous_total=0, chapter=2)
    search = " ".join(original_text(node.get_text(" ", strip=True)) for node in main.select("p,h2,h3,li,figcaption")
                      if not node.find_parent("details", class_="originals"))
    article = ('<div class="wave-lesson compact-lesson extended-lesson cell-lesson"'
               f' data-lesson="1" data-chapter="2">{main.decode_contents()}</div>\n')
    return article, outline, search.strip(), rows


def remove_between(script, start, end):
    return script[:script.index(start)] + script[script.index(end):]


def authored_runtime(script):
    script = script[:script.index("function applyPreferences()")]
    script = remove_between(script, 'for(const block of $$("details.code[data-file]"))',
                            'for (const eq of $$')
    script = remove_between(script, '$("#source-download").addEventListener', "const setting =")
    script = script.replace("root = document", "root = extendedRoot")
    patches = {
        'theme:"light", font:18, ': "",
        'el.textContent = label;': 'el.textContent = cellLabel(label);',
        'dialog.setAttribute("aria-label", label);': 'dialog.setAttribute("aria-label", cellLabel(label));',
        'document.createTextNode(setting.label)': 'document.createTextNode(cellLabel(setting.label))',
        'input.addEventListener("input", () => { updateOne': (
            'input.setAttribute("aria-label", cellLabel(setting.label));\n    '
            'input.addEventListener("input", () => { updateOne'
        ),
        'c.setAttribute("aria-label",label);': 'c.setAttribute("aria-label",cellLabel(label));',
        'div.setAttribute("data-plot", label);': 'div.setAttribute("data-plot", cellLabel(label));',
        'esc(xLabel)': 'esc(cellLabel(xLabel))',
        'esc(yLabel)': 'esc(cellLabel(yLabel))',
        'esc(s.name)': 'esc(cellLabel(s.name))',
        '$$(".equation[data-tex]")': '$$("[data-math=block]")',
        'eq.title="Double-click to copy LaTeX";': 'eq.title=cellLabel("Double-click to copy LaTeX");',
        'copyText(eq.dataset.tex,$("#copy-status"))': 'copyExtendedText(eq.dataset.tex,$("#copy-status"))',
        'theme:state.theme, fontPixels:state.font,': (
            'theme:document.documentElement.dataset.theme,'
            ' fontPixels:parseFloat(getComputedStyle(extendedRoot).fontSize),'
        ),
        'if(!confirm("Clear checklist selections, examination scores, worksheet entries and reading progress?"))return;': (
            'if(!confirm(cellLabel("Clear checklist selections, examination scores, worksheet entries and reading progress?")))return;'
        ),
        'state={...defaults(), theme:state.theme,font:state.font};': 'state=defaults();',
        'textContent=checked+" of "+count+" learning milestones completed";': (
            'textContent=cellLabel(checked+" of "+count+" learning milestones completed");'
        ),
        'status.textContent=state.graded?"Score "+score()+" / 12 · Question "+(index+1)+" of 12":"Question "+(index+1)+" of 12 · "+count+" answered";': (
            'status.textContent=cellLabel(state.graded?"Score "+score()+" / 12 · Question "+(index+1)+" of 12"'
            ':"Question "+(index+1)+" of 12 · "+count+" answered");'
        ),
        'b.setAttribute("aria-label","Go to question "+(i+1)+(state.answers[i]===undefined?" (unanswered)":" (answered)"));': (
            'b.setAttribute("aria-label",cellLabel("Go to question "+(i+1)'
            '+(state.answers[i]===undefined?" (unanswered)":" (answered)")));'
        ),
        '+"#top");': '+"#cell-lesson-start");',
    }
    for old, new in patches.items():
        if old not in script:
            raise ValueError(f"Authored runtime changed at {old}")
        script = script.replace(old, new)
    return script


def build(path):
    document = source_document(path)
    DESTINATION.mkdir(parents=True, exist_ok=True)
    MEDIA.mkdir(parents=True, exist_ok=True)
    translations = json.loads((DESTINATION / "translations-fa.json").read_text(encoding="utf-8"))
    manifest = json.loads((DESTINATION / "media-sources.json").read_text(encoding="utf-8"))
    inventory = []
    for lang, suffix in (("en", ""), ("fa", "-fa")):
        article, outline, search, rows = edition(document, lang, translations["static"], manifest)
        (DESTINATION / f"article{suffix}.html").write_text(article, encoding="utf-8")
        (DESTINATION / f"outline{suffix}.json").write_text(json.dumps(outline, ensure_ascii=False) + "\n",
                                                           encoding="utf-8")
        (DESTINATION / f"search{suffix}.txt").write_text(search + "\n", encoding="utf-8")
        if lang == "en":
            inventory = rows
    with (DESTINATION / "image-inventory.csv").open("w", encoding="utf-8", newline="") as file:
        fields = ("slot", "alt", "source", "file", "credit", "license", "license_url", "status")
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(inventory)

    source_script, = (tag.string for tag in document.find_all("script") if not tag.get("id") and tag.string)
    ui = {**translations["interactive"], **UI}
    layers = [
        "const extendedRoot = document.querySelector('.cell-lesson');",
        "const extendedFa = " + json.dumps(ui, ensure_ascii=False) + ";",
        (THEME / "extended-lesson.js").read_text(encoding="utf-8"),
        (THEME / "cell-lesson.js").read_text(encoding="utf-8"),
        authored_runtime(source_script),
        "trackCellReading();",
    ]
    (DESTINATION / "lesson.mjs").write_text("(() => {\n" + "\n".join(layers) + "\n})();\n",
                                           encoding="utf-8")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    build(parser.parse_args().source)
