"""Adapt the reviewed molecular foundations export to the Academy reader."""
from argparse import ArgumentParser
import base64
import csv
from hashlib import sha256
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup

from import_cell_lesson import UI, add_reader_controls
from import_wave_lesson import add_equations
from published_lesson import WAVE_ASSET_TOKEN
from wave_translation import catalog_keys, original_text, translate_lesson


ROOT = Path(__file__).resolve().parents[1]
NAME = "lesson-2-2"
SOURCE_DIGEST = "803c8821e4fe199d64ff191665eb2e7431a6810875886be871afe6fdc2851b6e"
DESTINATION = ROOT / "imports" / NAME
MEDIA = ROOT / "preview" / NAME / "media"
THEME = ROOT / "theme/static"
LABELS = {
    **UI,
    "Lesson 2.2": "درس ۲٫۲",
    "Resume reading": "ادامهٔ مطالعه",
    "Virtual laboratories": "آزمایشگاه‌های مجازی",
    "Study progress": "پیشرفت مطالعه",
    "Export progress": "دریافت گزارش پیشرفت",
    "Export CSV": "دریافت CSV",
    "Download notebook": "دریافت دفترچهٔ آزمایشگاه",
    "Copy laboratory notebook": "کپی دفترچهٔ آزمایشگاه",
    "Reset progress": "بازنشانی پیشرفت",
    "Expand image": "بزرگ‌نمایی تصویر",
    "Open figure": "باز کردن شکل",
    "Expanded view": "نمای بزرگ‌شده",
    "Caution": "نکتهٔ احتیاطی",
}


def source_document(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != SOURCE_DIGEST:
        raise ValueError(f"{path.name} differs from the reviewed Lesson 2.2 export")
    return BeautifulSoup(raw, "html.parser")


def label(english, lang):
    return LABELS.get(english, english) if lang == "fa" else english


def prepare_article(document, soup):
    main = soup.main
    header = main.article.header
    header.h1.decompose()
    header["id"] = "molecular-lesson-start"
    for repeated in header.select("p.persian"):
        repeated.decompose()
    for control in main.footer.select("#source-download, [href='#top']"):
        control.decompose()
    if main.footer.h2:
        main.footer.h2["id"] = "molecular-edition"
    for svg in main.select("svg"):
        svg["data-translation-skip"] = ""
    for details in main.select("details.snapshot, details.unresolved"):
        details["class"].append("source-reference")
    for node in main.find_all(True):
        for attr in tuple(node.attrs):
            if attr.startswith("on"):
                del node[attr]
    for math in main.select("math"):
        raw = math.select_one("annotation[encoding='application/x-tex']").get_text()
        block = math.get("display") == "block"
        tex = raw.replace(r"\_", "_").strip()
        token = soup.new_tag("span", attrs={
            "class": "math-display" if block else "math-inline",
            "data-math": "block" if block else "inline",
            "data-display": str(block).lower(), "dir": "ltr", "data-tex": tex,
        })
        if tex != raw:
            token["data-source-tex"] = raw
        token.string = tex
        replaced = math.parent if block and "equation" in math.parent.get("class", []) else math
        replaced.replace_with(token)
    assert len(main.select("[data-math=block]")) == 6 and len(main.select("[data-math=inline]")) == 13
    for widget in main.select("div.lab[id^=lab-], #checklist"):
        widget["data-authored-widget"] = ""
    return main


def source_payload(document):
    runtime, = (node.string for node in document.find_all("script") if not node.get("id") and node.string)
    models = json.loads(document.select_one("#models").string)
    questions = json.loads(document.select_one("#practice-bank").string)
    return runtime, models, questions


def write_catalog(document, path):
    soup = BeautifulSoup(str(document.main), "html.parser")
    main = prepare_article(document, soup)
    script, _, questions = source_payload(document)
    dynamic = dict.fromkeys(LABELS)

    def add(text):
        text = original_text(text)
        if re.search(r"[A-Za-z]{2}", text) and not re.search(r"[<>]|https://|^[:#./]|\$\{|data:|\\", text):
            dynamic.setdefault(text)

    for question, choices, _, feedback, _section in questions:
        for text in [question, *choices, feedback]:
            add(text)
    for match in re.finditer(r'"(?:[^"\\\n]|\\.){2,520}"', script):
        try:
            text = json.loads(match[0])
        except ValueError:
            continue
        if re.search(r"[A-Z][a-z]+|[a-z]{3} [a-z]{3}", text):
            add(text)
    for text in main.select("svg text, svg title, svg desc"):
        add(text.get_text())
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {"static": catalog_keys(main), "interactive": list(dynamic)}
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(data['static'])} static and {len(dynamic)} interactive translation keys.")


def localize_media(main, document, manifest, translations, lang):
    rows = []
    original = document.select("main figure img, main figure video")
    for element, source in zip(main.select("figure img, figure video"), original, strict=True):
        data = base64.b64decode(source["src"].split(",", 1)[1], validate=True)
        figure = element.find_parent("figure")
        caption = figure.figcaption
        alt = source.get("alt", source.get("aria-label", ""))
        entry = manifest[sha256(data).hexdigest()]
        local = MEDIA / entry["file"]
        rows.append({"slot": figure.get("data-image-line", ""), "alt": alt, **entry})
        local.write_bytes(data)
        if lang == "fa":
            alt = translations.get(alt, alt)
        element["src"] = WAVE_ASSET_TOKEN + "media/" + local.name
        if element.name == "img":
            element["alt"] = alt
            element["loading"] = "lazy"
            if element.parent.name == "button":
                element.parent["aria-label"] = f'{label("Enlarge illustration", lang)} · {alt}'
        else:
            element["aria-label"] = alt
            element["playsinline"] = ""
        figure["class"] = ["media", "extended-figure"]
        original_license = source.find_parent("figure").figcaption.select("a[href]")[1]["href"]
        license_anchor = caption.find("a", href=original_license)
        license_anchor["href"] = entry["license_url"]
        license_anchor.string = entry["license"]
        if entry["license"] == "CC BY-NC-ND 4.0":
            caption.append(" · شکل کامل و بدون تغییر برای کاربرد آموزشی غیرتجاری"
                           if lang == "fa" else " · Unmodified figure for noncommercial education")
    assert len(rows) == 35
    for details in main.select("details.unresolved"):
        source = details.find("a", href=True)
        if source:
            rows.append({"slot": details.get("data-image-line", ""), "alt": source.get_text(" ", strip=True),
                         "source": source["href"], "file": "", "credit": "", "license": "",
                         "license_url": "", "status": "source link"})
    return rows


def edition(document, lang, translations, manifest):
    soup = BeautifulSoup(str(document.main), "html.parser")
    main = prepare_article(document, soup)
    if lang == "fa":
        used = set(catalog_keys(main))
        values = {**translations, **LABELS}
        translate_lesson(main, {key: value for key, value in values.items() if key in used}, soup)
    rows = localize_media(main, document, manifest, translations, lang)
    add_reader_controls(main, soup, lang, name=NAME)
    for block in main.select(".table-wrap"):
        block["class"].append("table-scroll")
        block["tabindex"] = "0"
        block["role"] = "region"
        block["aria-label"] = label("Scrollable data table", lang)
    for worked in main.select(".worked"):
        worked["class"].extend(["lecture-callout", "lecture-example"])
    for graphic in main.select("[data-translation-skip]"):
        del graphic["data-translation-skip"]

    outline = [[node["id"], node.get_text(" ", strip=True), 2 if node.name == "h2" else 3]
               for node in main.select("h2[id], h3[id]") if not node.find_parent(["figure", "details"])]
    add_equations(main, soup, lambda text: label(text, lang), lesson=2, previous_total=89, chapter=2)
    search = " ".join(original_text(node.get_text(" ", strip=True)) for node in main.select("p,h2,h3,li,figcaption")
                      if not node.find_parent("details", class_="source-reference"))
    article = ('<div class="wave-lesson compact-lesson extended-lesson cell-lesson molecular-lesson"'
               f' data-lesson="2" data-chapter="2">{main.decode_contents()}</div>\n')
    return article, outline, search.strip(), rows


def remove_between(script, start, end):
    return script[:script.index(start)] + script[script.index(end):]


def authored_runtime(script):
    script = remove_between(script, 'const contents=$("#contents")', "function milestones()")
    script = remove_between(script, '$("#source-download").addEventListener', "// Visible defaults")
    replacements = {
        "root = document": "root = extendedRoot",
        "getComputedStyle(document.documentElement)": "getComputedStyle(extendedRoot)",
        'theme:"light", font:18, ': "",
        'el.textContent=label;': 'el.textContent=molecularLabel(label);',
        'trigger.textContent="Copied";': 'trigger.textContent=molecularLabel("Copied");',
        'el.textContent=text;': 'el.textContent=molecularLabel(text);',
        'esc(label)': 'esc(molecularLabel(label))',
        'wrap.append(input," "+label);': 'wrap.append(input," "+molecularLabel(label));',
        'wrap.append(document.createTextNode(label));': 'wrap.append(document.createTextNode(molecularLabel(label)));',
        'setAttribute("aria-label",label);': 'setAttribute("aria-label",molecularLabel(label));',
        'Object.assign(opt,{value,textContent:name});': 'Object.assign(opt,{value,textContent:molecularLabel(name)});',
        '|| "Expanded figure"': '|| molecularLabel("Expanded figure")',
        'document.addEventListener("click",event=>{': 'extendedRoot.addEventListener("click",event=>{',
        'plain.append(figure.querySelector("img,.figure-frame").cloneNode(true));': (
            'const art=figure.querySelector("img,.figure-frame").cloneNode(true);\n'
            '  if (art instanceof HTMLImageElement) art.loading="eager";\n  plain.append(art);'
        ),
        'total+" / 37 milestones";': 'molecularLabel(total+" / 37 milestones");',
        'if (!confirm("Clear the 37 checklist selections?"))': 'if (!confirm(molecularLabel("Clear the 37 checklist selections?")))',
        'if(!confirm("Clear saved reading, assessment, worksheet, and display preferences for this lesson?"))': (
            'if(!confirm(molecularLabel("Clear saved reading, assessment, worksheet, and display preferences for this lesson?")))'
        ),
        'history.replaceState(null,"","#top");': 'history.replaceState(null,"","#molecular-lesson-start");',
        '...state,lesson:"2.2",milestones': (
            '...state,lesson:"2.2",theme:document.documentElement.dataset.theme,'
            'font:parseFloat(getComputedStyle(extendedRoot).fontSize),milestones'
        ),
        'const molecularModels=JSON.parse($("#models").textContent);': "",
        'const items=JSON.parse($("#practice-bank").textContent);': 'const items=molecularQuestions;',
        'name+" — "+id': 'molecularLabel(name)+" — "+id',
        'esc(prompt)': 'esc(molecularLabel(prompt))',
        'esc(answer)': 'esc(molecularLabel(answer))',
        'link.textContent="Return to the relevant section";': (
            'link.textContent=molecularLabel("Return to the relevant section");'
        ),
        'status.textContent="Question "+position+" of "+items.length+" · "+answered()+" answered"+\n'
        '      (score===null?"":" · Score "+score+"/"+items.length);': (
            'status.textContent=molecularLabel("Question "+position+" of "+items.length+" · "+answered()+" answered"+\n'
            '      (score===null?"":" · Score "+score+"/"+items.length));'
        ),
        'control.setAttribute("aria-label","Question "+(i+1)+(Object.hasOwn(answers,i+1)?", answered":""));': (
            'control.setAttribute("aria-label",molecularLabel("Question "+(i+1)+(Object.hasOwn(answers,i+1)?", answered":"")));'
        ),
        'feedback.textContent=(response===correct?"Correct. ":"Incorrect. ")+explanation+" ";': (
            'feedback.textContent=molecularLabel(response===correct?"Correct.":"Incorrect.")+" "+molecularLabel(explanation)+" ";'
        ),
    }
    for old, new in replacements.items():
        if old not in script:
            raise ValueError(f"Authored runtime changed at {old}")
        script = script.replace(old, new)
    return script


def build(document):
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
    fields = ("slot", "alt", "source", "file", "credit", "license", "license_url", "status")
    with (DESTINATION / "image-inventory.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(inventory)

    script, models, questions = source_payload(document)
    parts = [
        "const extendedRoot = document.querySelector('.molecular-lesson');",
        "const extendedFa = " + json.dumps({**translations["interactive"], **LABELS}, ensure_ascii=False) + ";",
        "const molecularModels = " + json.dumps(models, ensure_ascii=False, separators=(",", ":")) + ";",
        "const molecularQuestions = " + json.dumps(questions, ensure_ascii=False) + ";",
        (THEME / "extended-lesson.js").read_text(encoding="utf-8"),
        (THEME / "molecular-lesson.js").read_text(encoding="utf-8"),
        authored_runtime(script),
        "milestones(); homeworkProgress(); save(); trackMolecularReading();",
    ]
    (DESTINATION / "lesson.mjs").write_text("(() => {\n" + "\n".join(parts) + "\n})();\n",
                                           encoding="utf-8")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--catalog", type=Path)
    args = parser.parse_args()
    document = source_document(args.source)
    if args.catalog:
        write_catalog(document, args.catalog)
    else:
        build(document)
