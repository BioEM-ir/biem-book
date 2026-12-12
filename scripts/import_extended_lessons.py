"""Import the expanded Chapter 1 teaching exports using their authored models."""
from argparse import ArgumentParser
import base64
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from bs4 import BeautifulSoup

from import_wave_lesson import add_equations, mark_callouts
from published_lesson import WAVE_ASSET_TOKEN
from wave_translation import catalog_keys, original_text, translate_lesson

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "_build/extended"
SOURCES = {
    7: ("Bioelectromagnetics_Lesson_1.7_Expanded.html",
        "4afcbf0f973a64c9a5241ae33f1156d32d17134d6426fa3f0e816c6ef43dd834", 358, 232, 164),
    8: ("Bioelectromagnetics_Lesson_1.8.html",
        "7409a6bbfbc55a24512f3ca93c20ef22def2c159c411d5b7ff72a23ebb5c057c", 522, 255, 175),
    9: ("Bioelectromagnetics_Lesson_1.9_Standalone.html",
        "2f43d565affebac668e4d97ac9a5d7dd6b38da456b3dfc8e8dae9c40ccad6cae", 697, 416, 302),
}
ORIGINAL_NINE = "Bioelectromagnetics_Lesson_1.9.html"
ORIGINAL_NINE_HASH = "6c24abc99e39d4d031ac6f4f5e1c817bebb1eb3c76feb77d374f64965283b37b"
CTA_TEXT = ("HTML edition — Separate production stage", "Lesson 1.8 teaching edition",
            "Lesson 1.9 — Teaching edition summary")
USER_INTERFACE = {
    "Equation references": "ارجاع به معادله‌ها",
    "Displayed equation": "معادله",
    "Permanent link to Equation": "پیوند مستقیم به معادلهٔ",
    "Scrollable data table": "جدول دادهٔ پیمایش‌پذیر",
    "Key equation": "معادلهٔ کلیدی",
    "Caution": "نکتهٔ احتیاطی",
    "Worked example": "مثال حل‌شده",
    "Download this lesson for offline use": "دریافت درس برای مطالعهٔ آفلاین",
    "Download Python": "دریافت کد پایتون",
    "Copy code": "کپی کد",
    "Copy Python": "کپی کد پایتون",
    "Copied": "کپی شد",
    "Close": "بستن",
    "Copy": "کپی",
    "Original source": "منبع اصلی",
    "Published figure": "شکل منتشرشده",
    "Image available at the original source": "تصویر در منبع اصلی در دسترس است",
    "Original export notes": "یادداشت‌های نسخهٔ اولیه",
    "Reference material": "منابع تکمیلی",
    "Original author plot": "نمودار نسخهٔ اصلی درس",
    "Play time evolution": "پخش تغییرات زمانی",
    "Pause time evolution": "توقف تغییرات زمانی",
    "Show animation": "نمایش پویانمایی",
    "Reset laboratory": "بازنشانی آزمایشگاه",
    "Reset experiment": "بازنشانی آزمایش",
    "Reset study progress": "بازنشانی پیشرفت مطالعه",
    "Submit examination": "ارسال پاسخ‌ها",
    "Retake examination": "تکرار ارزشیابی",
    "Copy results for instructor": "کپی پاسخ‌ها برای مدرس",
    "Correct": "درست",
    "Correct answer": "پاسخ درست",
    "Incorrect": "نادرست",
    "Next chapter": "فصل بعد",
    "No": "خیر",
    "Yes": "بله",
    "Lesson 1.7": "درس ۱٫۷",
    "Lesson 1.8": "درس ۱٫۸",
    "Lesson 1.9": "درس ۱٫۹",
}
PROTECTED = {"source", "img", "video", "audio", "script", "pre", "code", "svg", "math"}


def require_source(directory, name, digest):
    path = directory / name
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"{name} differs from the reviewed export")
    return path, data


def capture(path, number, browser_path):
    """Render the local export with external network requests blocked."""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=browser_path)
        page = browser.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.route("http*/**", lambda request: request.abort())
        page.goto(path.resolve().as_uri(), wait_until="domcontentloaded")
        markup = page.locator("main" if number == 8 else "#lesson").evaluate("node => node.outerHTML")
        browser.close()
    if errors:
        raise ValueError(f"Original browser errors: {errors}")
    return markup


def unwrap_export_notes(main, soup, number):
    """Place source notes after the reader with export and chat controls removed."""
    for selector in ("details.toc", "details.audit"):
        for note in main.select(selector):
            note.decompose()
    header = next(node for node in main.select("h2") if node.get_text(" ", strip=True) in CTA_TEXT)
    note = soup.new_tag("details", attrs={"class": "source-notes"})
    summary = soup.new_tag("summary")
    summary.string = "Original export notes"
    note.append(summary)
    if number == 9:
        part = header.find_parent("section", class_="part")
        part.insert_before(note)
        for node in [part, *part.find_next_siblings("section")]:
            note.append(node.extract())
    else:
        header.insert_before(note)
        for node in [header, *header.find_next_siblings()]:
            note.append(node.extract())
    for button in note.find_all("button"):
        button.decompose()
    for paragraph in note.find_all("p"):
        source = paragraph.get_text(" ", strip=True)
        if source.startswith(("When you approve the content", "When generating the HTML",
                              "Following our established two-stage workflow",
                              "Following our newly established two-stage workflow")):
            paragraph.decompose()
    return note


def define_widgets(main, number):
    if number in (7, 8):
        selector = ".region" if number == 7 else "[data-lab],#quiz,#checklist"
        for widget in main.select(selector):
            widget["data-authored-widget"] = ""
    if number == 9:
        for index, part in enumerate(main.find_all("section", recursive=False)):
            if part.select_one("[data-input],[data-change]"):
                part["data-authored-widget"] = ""
                part["data-wave-part"] = str(index)
    for widget in main.select("[data-authored-widget]"):
        if widget.select_one('input[type="range"]'):
            widget["class"] = list(dict.fromkeys([*widget.get("class", []), "lab"]))


def normalize_markup(markup, number):
    soup = BeautifulSoup(markup, "html.parser")
    main = soup.find()
    define_widgets(main, number)
    unwrap_export_notes(main, soup, number)
    if number == 7:
        for duplicate in main.select(".play"):
            duplicate.decompose()
    for node in main.find_all(True):
        for attr in tuple(node.attrs):
            if attr.startswith("on"):
                del node[attr]
        if node.name == "svg":
            node["data-translation-skip"] = ""
        if node.get("lang") == "en":
            del node["lang"]
    for math in main.select("[data-tex]"):
        display = "display" in math.get("class", [])
        math["data-display"] = "true" if display else "false"
        math["data-math"] = "block" if display else "inline"
        math["class"] = ["math-display" if display else "math-inline"]
        math["dir"] = "ltr"
        math.string = math["data-tex"]
        if display and math["data-tex"].lstrip().startswith(r"\boxed{") and math.parent.name == "p":
            math.parent["data-admonition"] = "equation"
    return soup, main


def source_payload(directory, number, browser_path=None, refresh=False):
    name, digest, _, count, displays = SOURCES[number]
    path, data = require_source(directory, name, digest)
    CACHE.mkdir(parents=True, exist_ok=True)
    file = CACHE / f"rendered-{number}.html"
    if refresh or not file.exists():
        file.write_text(capture(path, number, browser_path), encoding="utf-8")
    if number == 9 and refresh and (directory / ORIGINAL_NINE).is_file():
        regular, _ = require_source(directory, ORIGINAL_NINE, ORIGINAL_NINE_HASH)
        (CACHE / "rendered-90.html").write_text(capture(regular, 90, browser_path), encoding="utf-8")
    soup, main = normalize_markup(file.read_text(encoding="utf-8"), number)
    if len(main.select("[data-tex]")) != count or len(main.select('[data-display="true"]')) != displays:
        raise ValueError(f"Unexpected equations in Lesson 1.{number}")
    original = BeautifulSoup(data.decode("utf-8-sig"), "html.parser")
    script, = (tag.string for tag in original.select("script")
               if len(tag.string or "") > 20000 and tag.get("type") != "application/json")
    return soup, main, script


def dynamic_text(main, script, number):
    expressions = (
        "exam17x" if number == 7 else "questions" if number == 8 else "exam19",
        "tasks17x" if number == 7 else "tasks" if number == 8 else "tasks19",
    )
    keys = {}
    add = lambda text: keys.setdefault(original_text(text), None)
    for root in main.select("[data-authored-widget],svg"):
        for node in root.find_all(string=True):
            if not any(parent.name in PROTECTED - {"svg"} for parent in node.parents):
                add(node)
        for element in root.find_all(True):
            for attr in ("aria-label", "title"):
                if element.has_attr(attr):
                    add(element[attr])
    for name in expressions:
        match = re.search(rf"(?m)^\s*const {name}\s*=\s*", script)
        if not match:
            continue
        data, _ = json.JSONDecoder().raw_decode(script[match.end():])
        for item in data:
            if isinstance(item, str):
                add(item)
            else:
                question, options, _, explanation = item
                for text in [question, *options, explanation]:
                    add(text)
    candidates = []
    for key in keys:
        if not re.search(r"[A-Za-z]{2}", key) or any(t in key for t in ("data:image", "https://")):
            continue
        # Promote readable labels while keeping pure numeric readouts and scientific notation.
        if re.fullmatch(r"[-−+.\d,% °]+(?:\s*(?:GHz|THz|MHz|kHz|Hz|dB[mBi]?|W|mW|µW|mV|µV|V|A|mA|Ω|s|ms|ns|cm|m|mm|nm|µm))?", key):
            continue
        candidates.append(key)
    return list(dict.fromkeys([*USER_INTERFACE, *candidates]))


def clear_widget_contents(main):
    for node in main.select("[data-authored-widget]"):
        node.clear()


def write_catalog(directory, number, browser_path, refresh):
    _, main, script = source_payload(directory, number, browser_path, refresh)
    dynamic = dynamic_text(main, script, number)
    clear_widget_contents(main)
    static = catalog_keys(main)
    file = CACHE / f"catalog-{number}.json"
    file.write_text(json.dumps({"static": static, "interactive": dynamic}, ensure_ascii=False, indent=2),
                    encoding="utf-8")
    print(f"Lesson 1.{number}: {len(static)} static strings, {len(dynamic)} interactive labels, "
          f"{sum(len(s.split()) for s in static + dynamic)} source words.")


def safe_source_url(value):
    if not value:
        return ""
    parsed = urlsplit(value)
    return value if parsed.scheme in {"http", "https"} and parsed.netloc else ""


def approved_manifest(number):
    media_file = ROOT / "imports" / f"lesson-1-{number}" / "media-sources.json"
    if not media_file.exists():
        return {}
    return json.loads(media_file.read_text(encoding="utf-8"))


def retain_assets(main, soup, number, lang):
    """Keep local originals and verified copies while retaining the other source links."""
    media = ROOT / "preview" / f"lesson-1-{number}" / "media"
    media.mkdir(parents=True, exist_ok=True)
    manifest = approved_manifest(number)
    records = []
    for index, figure in enumerate(main.select("figure"), 1):
        image = figure.img
        caption = figure.figcaption
        if caption is None:
            caption = soup.new_tag("figcaption")
            figure.append(caption)
        slot = figure.get("data-slot") or figure.get("data-image") or str(index)
        display = original_text(image.get("alt", "")) if image else original_text(caption.get_text(" ", strip=True))
        links = [a["href"] for a in caption.select("a[href]") if safe_source_url(a["href"])]
        url = safe_source_url(image.get("src")) if image else ""
        if not url and links:
            url = links[0]
        record = {"slot": slot, "alt": display, "source": url, "file": "", "credit": "",
                  "license": "", "license_url": "", "status": "source link"}
        if image and image["src"].startswith("data:"):
            mime, encoded = image["src"].split(",", 1)
            raw = base64.b64decode(encoded)
            digest = sha256(raw).hexdigest()
            ext = {"data:image/png;base64": "png", "data:image/jpeg;base64": "jpg",
                   "data:image/gif;base64": "gif", "data:image/webp;base64": "webp"}[mime]
            entry = manifest.get(digest)
            if entry is not None:
                record.update(entry)
                (media / entry["file"]).write_bytes(raw)
            elif "experiment" in display.lower() or "Python" in display:
                filename = f"experiment-{digest[:10]}.{ext}"
                (media / filename).write_bytes(raw)
                record.update(file=filename, credit="BioEM Academy source export", status="original teaching plot")
        elif image and url in manifest:
            entry = manifest[url]
            if (media / entry["file"]).is_file():
                record.update(entry)

        if record["file"]:
            figure["class"] = ["media", "extended-figure"]
            image["src"] = WAVE_ASSET_TOKEN + "media/" + record["file"]
            image["loading"] = "lazy"
            image.attrs.pop("hidden", None)
            if record["file"].endswith(".gif"):
                image.attrs.pop("loading", None)
                presentation = image.parent if image.parent.name == "a" else image
                details = soup.new_tag("details", attrs={"class": "animated-reference"})
                summary = soup.new_tag("summary")
                summary.string = USER_INTERFACE["Show animation"] if lang == "fa" else "Show animation"
                presentation.insert_before(details)
                details.extend([summary, presentation.extract()])
            figure.attrs.pop("style", None)
            for fallback in figure.select(".visual-fallback,.image-fallback,.fallback,.missing-media"):
                fallback.decompose()
            if record["credit"] and not any(record["credit"] in el.get_text(" ", strip=True) for el in caption.find_all(True)):
                credit = soup.new_tag("small")
                if record["source"]:
                    owner = soup.new_tag("a", href=record["source"])
                    owner.string = record["credit"]
                    credit.append(owner)
                else:
                    credit.string = record["credit"]
                if record["license_url"]:
                    license_link = soup.new_tag("a", href=record["license_url"])
                    license_link.string = record["license"]
                    credit.extend([" · ", license_link])
                caption.append(credit)
        else:
            figure["class"] = ["extended-reference"]
            if image:
                holder = image.parent
                if holder.name == "a" and len(holder.contents) == 1:
                    if not links and url:
                        source_link = soup.new_tag("a", href=url)
                        source_link.string = "Original source"
                        caption.extend([" ", source_link])
                    holder.decompose()
                else:
                    image.decompose()
                if not caption.get_text(strip=True) and display:
                    caption.string = display
            for fallback in figure.select(".visual-fallback, .image-fallback, .fallback, .missing-media"):
                if fallback is not caption:
                    fallback.decompose()
            if not caption.get_text(strip=True) and display:
                caption.string = display
        records.append(record)
    return records


def add_python_downloads(main, soup, destination, label, lang):
    for index, wrapper in enumerate(main.select(".codewrap:has(pre)"), 1):
        code = wrapper.select_one("pre code")
        filename = f"experiment-{index}.py"
        if lang == "en":
            (destination / filename).write_text(code.get_text(), encoding="utf-8")
        button = wrapper.find("button")
        if button:
            button["data-copy-code"] = ""
            button["type"] = "button"
        download = soup.new_tag("a", href=WAVE_ASSET_TOKEN + filename, download=filename,
                                attrs={"class": "file-link"})
        download.string = label("Download Python")
        (button or wrapper.pre).insert_before(download)


def make_outline(main, soup, english_headings):
    outline = []
    for index, (heading, english) in enumerate(zip(main.select("h2,h3,h4"), english_headings, strict=True), 1):
        heading["id"] = heading.get("id") or f"wave-heading-{index}"
        if re.match(r"\d+\.\s", english):
            heading["data-section"] = ""
        if english.startswith("Worked example"):
            heading["data-worked-example"] = ""
        if heading.find_parent("details", class_="source-notes") is None:
            outline.append([heading["id"], heading.get_text(" ", strip=True), 2 if heading.name == "h2" else 3])
    return outline


def layout(base, number, translations, destination, lang):
    soup = BeautifulSoup(str(base), "html.parser")
    main = soup.find()
    figure_records = retain_assets(main, soup, number, lang)
    clear_widget_contents(main)
    course, *headings = main.find_all("h1")
    course.name = "p"
    course["class"] = ["course-name"]
    for heading in headings:
        heading.name = "h2"
    english_headings = [h.get_text(" ", strip=True) for h in main.select("h2,h3,h4")]
    label = lambda value: USER_INTERFACE.get(value, value) if lang == "fa" else value
    for element in main.select("details.reveal, details:has(>summary)"):
        summary = element.summary
        if summary and "Reveal detailed solution" in summary.get_text(" ", strip=True):
            element["class"] = list(dict.fromkeys([*element.get("class", []), "solution"]))
    if translations:
        translate_lesson(main, translations, soup)
    for table in main.find_all("table"):
        table.wrap(soup.new_tag("div", attrs={"class": "table-scroll", "tabindex": "0",
                                             "role": "region", "aria-label": label("Scrollable data table")}))
    for figure in main.select("figure.extended-figure"):
        alt = figure.img.get("alt", "")
        if lang == "fa" and alt in translations:
            figure.img["alt"] = translations[alt]
    add_python_downloads(main, soup, destination, label, lang)
    offline = soup.new_tag("button", id="download-lesson", type="button",
                           attrs={"data-filename": f"lesson-1-{number}-{lang}.html",
                                  "data-original-url": WAVE_ASSET_TOKEN + f"lesson-1-{number}-{lang}.html"})
    offline.string = label("Download this lesson for offline use")
    main.select_one(".source-notes").insert_before(offline)
    dialog_id = "prompt" if number == 8 else "copy-dialog"
    dialog = soup.new_tag("dialog", id=dialog_id, attrs={"class": "extended-copy"})
    form = soup.new_tag("form", method="dialog")
    close = soup.new_tag("button", type="submit")
    close.string = label("Close")
    form.append(close)
    copy = soup.new_tag("button", type="button", attrs={"class": "copy"})
    copy.string = label("Copy")
    area = soup.new_tag("textarea", readonly=True, rows="7", attrs={"aria-label": label("Copy")})
    status = soup.new_tag("p", attrs={"class": "status", "role": "status"})
    dialog.extend([form, area, copy, status])
    main.append(dialog)
    outline = make_outline(main, soup, english_headings)
    add_equations(main, soup, label, lesson=number, previous_total=SOURCES[number][2])
    mark_callouts(main, soup, label)
    for tag in main.select("[data-translation-skip]"):
        del tag["data-translation-skip"]
    search = " ".join(original_text(tag.get_text(" ", strip=True)) for tag in main.select("p,h2,h3,li,figcaption")
                      if tag.find_parent("details", class_="source-notes") is None)
    article = f'<div class="wave-lesson compact-lesson extended-lesson" data-lesson="{number}">{main.decode_contents()}</div>'
    return article, outline, search, figure_records


def original_runtime(script, number):
    if number == 7:
        core = script.split("function insertMath()", 1)[0]
        regions = script[script.index("function region0()"):script.index("function staticRender()")]
        if "regionFn.push" not in regions:
            regions += "\nregionFn.push(" + ",".join(f"region{i}" for i in range(13)) + ");"
        play = next(line for line in script.splitlines() if "for(const id of [0,2,7])" in line)
        return core + regions + "\nfor (let i=0; i<regionFn.length; i++) renderRegion(i, true);\n" + "\n".join(
            f'extendedRoot.addEventListener("{event}",eventHandler);' for event in ("input", "change", "click")
        ) + "\n" + play
    if number == 8:
        lines = script.splitlines()
        return "\n".join(line for line in lines if not line.startswith((
            "for(const el of document.querySelectorAll('[data-fig]')",
            "document.querySelectorAll('.copy-code')",
            "document.querySelectorAll('a[href^=",
        )))
    head, _ = script.split("const last=[];function render(", 1)
    head = re.sub(r"(?m)^const (?:sourceAssets|mathMarkup)=.*\n", "", head)
    section_start = head.index("\nreturn [", head.index("function makeParts()"))
    section_end = head.rindex("\n];}")
    section_lines = head[section_start:section_end].splitlines()
    slots = [line for line in section_lines if line.strip().startswith("()=>")]
    if len(slots) != 198:
        raise ValueError(f"Expected 198 original parts, found {len(slots)}")
    active = {17, 27, 29, 33, 35, 43, 55, 57, 67, 73, 79, 83, 105, 125, 145, 189}
    filtered = "\n".join(line if i in active else "()=>''," for i, line in enumerate(slots))
    head = head[:section_start] + "\nreturn [\n" + filtered + head[section_end:]
    return head + """
function renderWavePart(id, initial = false) {
  const partNode = extendedRoot.querySelector('[data-wave-part="' + id + '"]');
  if (!partNode) return;
  part = id;
  seq = 0;
  const html = makeParts()[id]();
  if (initial) {
    partNode.innerHTML = html;
    return;
  }
  const fresh = partNode.cloneNode(false);
  fresh.innerHTML = html;
  patch(partNode, fresh);
}
for (const partNode of extendedRoot.querySelectorAll("[data-wave-part]")) {
  renderWavePart(Number(partNode.dataset.wavePart), true);
}
for (const type of ["click", "input", "change"]) extendedRoot.addEventListener(type, event => {
  const node = event.target.closest("[data-" + type + "]");
  if (!node) return;
  const id = node.getAttribute("data-" + type);
  const listener = handlers[id];
  if (!listener) return;
  const value = node.type === "checkbox" ? node.checked : node.type === "range" ? Number(node.value) : node.value;
  listener(value);
  renderWavePart(Number(id.split("-")[0]));
});
"""


def build_edition(directory, number, browser_path, refresh):
    soup, main, script = source_payload(directory, number, browser_path, refresh)
    destination = ROOT / "imports" / f"lesson-1-{number}"
    translations = json.loads((destination / "translations-fa.json").read_text(encoding="utf-8"))
    inventory = []
    for lang, suffix in (("en", ""), ("fa", "-fa")):
        values = translations["static"] if lang == "fa" else {}
        article, outline, search, records = layout(main, number, values, destination, lang)
        (destination / f"article{suffix}.html").write_text(article + "\n", encoding="utf-8")
        (destination / f"outline{suffix}.json").write_text(json.dumps(outline, ensure_ascii=False), encoding="utf-8")
        (destination / f"search{suffix}.txt").write_text(search.strip() + "\n", encoding="utf-8")
        if lang == "en":
            inventory = records
    with (destination / "image-inventory.csv").open("w", encoding="utf-8", newline="") as file:
        fields = ("slot", "alt", "source", "file", "credit", "license", "license_url", "status")
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(inventory)
    ui = {**translations["interactive"], **USER_INTERFACE}
    adapter = (ROOT / "theme/static/extended-lesson.js").read_text(encoding="utf-8")
    program = "(() => {\nconst extendedRoot = document.querySelector('.extended-lesson');\n"
    program += "const extendedFa = " + json.dumps(ui, ensure_ascii=False) + ";\n"
    program += original_runtime(script, number) + "\n" + adapter + "\n})();\n"
    (destination / "lesson.mjs").write_text(program, encoding="utf-8")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int, choices=SOURCES)
    parser.add_argument("sources", type=Path)
    parser.add_argument("--browser")
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--catalog", action="store_true")
    args = parser.parse_args()
    action = write_catalog if args.catalog else build_edition
    action(args.sources, args.number, args.browser, args.refresh)
