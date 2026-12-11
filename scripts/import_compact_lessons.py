"""Import the reviewed inline-SVG lesson exports as bilingual book snapshots."""
from argparse import ArgumentParser
import csv
from hashlib import sha256
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup

from import_wave_lesson import add_equations, mark_callouts
from published_lesson import ULTRASOUND_IMAGE, WAVE_ASSET_TOKEN
from wave_translation import catalog_keys, translate_lesson

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    3: ("8d1f2b7665789aa8891a5f0f07da7da0886ff799da5c3a44e3d1e777b8208105", 196, 122, 42),
    4: ("22a02313593a0c021dc9d7c1cacbe45221e2688c6127b2cdc7501028207b96bf", 238, 86, 39),
}
UI = {
    "Equation references": "ارجاع به معادله‌ها",
    "Displayed equation": "معادله",
    "Permanent link to Equation": "پیوند مستقیم به معادلهٔ",
    "Scrollable data table": "جدول دادهٔ پیمایش‌پذیر",
    "Download this lesson for offline use": "دریافت درس برای مطالعهٔ آفلاین",
    "Download Python": "دریافت کد پایتون",
    "Caution": "نکتهٔ احتیاطی",
    "Key equation": "معادلهٔ کلیدی",
    "BioEM Academy · Illustrative model": "آکادمی BioEM · مدل آموزشی",
    "Lesson 1.3": "درس ۱٫۳",
    "Lesson 1.4": "درس ۱٫۴",
}
FETAL_SOURCE = "https://commons.wikimedia.org/wiki/File:Ultrasound_image_of_a_fetus.jpg"
FETAL_LICENSE = "https://creativecommons.org/licenses/by-sa/2.0/"
FETAL_CAPTIONS = (
    "A fetal B-mode ultrasound image. The grayscale intensities are reconstructed from returning echoes.",
    "تصویر فراصوت جنین در حالت B. روشنایی خاکستری تصویر از پژواک‌های بازگشتی بازسازی شده است.",
)
PLOTS = {
    3: [
        ("6.1 Pulse duration", "gaussian-bandwidth.webp",
         "A transform-limited Gaussian pulse of 1 ps intensity FWHM has a 0.441 THz spectral intensity FWHM.",
         "پالس گاوسی محدود به تبدیل فوریه با پهنای شدت ۱ پیکوثانیه، پهنای شدت طیفی ۰٫۴۴۱ تراهرتز دارد."),
    ],
    4: [
        ("5.1 Acoustic reflection", "acoustic-reflectance.webp",
         "Acoustic intensity reflectance at normal incidence. The minimum occurs when the two lossless fluid impedances match.",
         "بازتابندگی شدت صوت در فرود عمودی. کمینه هنگامی رخ می‌دهد که امپدانس دو سیال بی‌اتلاف برابر باشد."),
        ("6. Attenuation", "acoustic-attenuation.webp",
         "Illustrative pulse-echo attenuation at 2, 5 and 10 MHz in a homogeneous medium with 0.5 dB/(cm·MHz) one-way attenuation.",
         "تضعیف پالس‌پژواک در بسامدهای ۲، ۵ و ۱۰ مگاهرتز در محیط همگن با ضریب تضعیف یک‌طرفهٔ ۰٫۵ دسی‌بل بر سانتی‌متر بر مگاهرتز."),
    ],
}
CAUTIONS = (
    "These are idealized calculations.", "The laboratory calculates lossless",
    "The simulation assumes an infinite", "This is a single-relaxation",
    "The similarity is mathematical", "The model reports the signed",
    "The initial pressure depends", "This is a circuit analogy",
)


def add_figures(main, soup, lesson, lang, label):
    plots = PLOTS[lesson]
    if lesson == 4:
        plots = [*plots, ("7.1 Pulse-echo imaging", ULTRASOUND_IMAGE, *FETAL_CAPTIONS)]
    for anchor, name, en, fa in plots:
        heading = next(node for node in main.select("[data-source-heading]")
                       if node["data-source-heading"].startswith(anchor))
        figure = soup.new_tag("figure", attrs={"class": "media compact-figure"})
        description = fa if lang == "fa" else en
        image = soup.new_tag("img", src=WAVE_ASSET_TOKEN + "media/" + name, alt=description, loading="lazy")
        caption = soup.new_tag("figcaption")
        credit = soup.new_tag("small")
        if name == ULTRASOUND_IMAGE:
            author = soup.new_tag("a", href=FETAL_SOURCE)
            author.string = "Biagio Azzarelli"
            license_link = soup.new_tag("a", href=FETAL_LICENSE)
            license_link.string = "CC BY-SA 2.0"
            credit.extend([author, " · ", license_link])
            figure["class"].append("clinical-figure")
        else:
            image["width"] = "1000"
            image["height"] = "416"
            credit.string = label("BioEM Academy · Illustrative model")
        caption.extend([description + " ", credit])
        figure.extend([image, caption])
        heading.insert_after(figure)


def layout(soup, translations, number, language, previous_count):
    main = soup.main
    label = lambda value: UI.get(value, value) if language == "fa" else value
    course, title = main.find_all("h1")
    course.name = "p"
    course["class"] = ["course-name"]
    title.name = "h2"
    for heading in main.select("h2, h3"):
        heading["data-source-heading"] = heading.get_text(" ", strip=True)
    for paragraph in main.find_all("p"):
        source = paragraph.get_text(" ", strip=True)
        if source.startswith(CAUTIONS):
            paragraph["data-admonition"] = "caution"
        elif source.startswith("Worked example."):
            paragraph["class"] = ["lecture-callout", "lecture-example"]
    if translations:
        translate_lesson(main, translations, soup)

    for math in main.select("[data-tex]"):
        display = math["data-display"] == "true"
        math["data-math"] = "block" if display else "inline"
        math["class"] = ["math-display" if display else "math-inline"]
        math["dir"] = "ltr"
        if display and math["data-tex"].lstrip().startswith(r"\boxed{"):
            math.parent["data-admonition"] = "equation"
    for table in main.find_all("table"):
        table.wrap(soup.new_tag("div", attrs={"class": "table-wrap table-scroll", "tabindex": "0",
                                             "role": "region", "aria-label": label("Scrollable data table")}))
    for widget in main.find_all(id=True):
        widget["data-authored-widget"] = ""
        if widget["id"].startswith("lab") or widget["id"] == "malus":
            widget["class"] = [*widget.get("class", []), "lab"]
    for solution in main.select("details:not(.export-note)"):
        solution["class"] = ["solution"]
    add_figures(main, soup, number, language, label)

    copy = main.select_one(".codewrap button")
    del copy["onclick"]
    copy["data-copy-python"] = ""
    python_link = soup.new_tag("a", href=WAVE_ASSET_TOKEN + "experiment.py", download="experiment.py",
                               attrs={"class": "file-link"})
    python_link.string = label("Download Python")
    copy.insert_after(python_link)
    offline = soup.new_tag("button", id="download-lesson", type="button")
    filename = f"lesson-1-{number}-{language}.html"
    offline["data-original-url"] = WAVE_ASSET_TOKEN + filename
    offline["data-filename"] = filename
    offline.string = label("Download this lesson for offline use")
    main.select_one(".export-note").insert_after(offline)

    outline = []
    for index, heading in enumerate(main.select("h2, h3"), 1):
        source_heading = heading.attrs.pop("data-source-heading")
        heading["id"] = f"wave-heading-{index}"
        if re.match(r"\d+\.\s", source_heading):
            heading["data-section"] = ""
        if source_heading.startswith("Worked example"):
            heading["data-worked-example"] = ""
        outline.append([heading["id"], heading.get_text(" ", strip=True), int(heading.name[-1])])

    add_equations(main, soup, label, lesson=number, previous_total=previous_count)
    mark_callouts(main, soup, label)
    search = " ".join(main.stripped_strings)
    article = f'<div class="wave-lesson compact-lesson" data-lesson="{number}">{main.decode_contents()}</div>'
    return article, outline, search


def authored_runtime(soup, catalog):
    original, = (tag.string for tag in soup.select("script:not([src])")
                 if tag.string and "function lab(" in tag.string)
    models, marker, _ = original.rpartition("MathJax.startup.promise.then")
    if not marker:
        raise ValueError("Missing original MathJax renderer")
    palette = {"#528fbe": "#377cdb", "#589b84": "#2f9477", "#c58b45": "#db7c21"}
    for color, replacement in palette.items():
        models = models.replace(color, replacement)
    adapter = (ROOT / "theme/static/compact-lesson.js").read_text(encoding="utf-8")
    return "(() => {\n" + models + "\nconst lessonPersian = " + json.dumps(
        catalog, ensure_ascii=False
    ) + ";\n" + adapter + "\n})();\n"


def make_inventory(destination, number):
    with (destination / "image-inventory.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["file", "credit", "source", "usage", "alt_en", "alt_fa"])
        for _, name, en, fa in PLOTS[number]:
            writer.writerow([f"media/{name}", "BioEM Academy", "illustrate_compact_lessons.py",
                             "Original illustrative teaching plot", en, fa])
        if number == 4:
            writer.writerow([f"media/{ULTRASOUND_IMAGE}", "Biagio Azzarelli", FETAL_SOURCE,
                             f"Unmodified, CC BY-SA 2.0 ({FETAL_LICENSE})", *FETAL_CAPTIONS])
        writer.writerow(["inline SVG", "BioEM lesson source", f"Bioelectromagnetics_Lesson_1.{number}.html",
                         "Original authored diagrams and interactive laboratories"])


def import_lesson(source, number):
    data = source.read_bytes()
    expected_hash, count_before, all_count, display_count = SOURCES[number]
    if sha256(data).hexdigest() != expected_hash:
        raise ValueError(f"{source.name} differs from the reviewed source")
    destination = ROOT / "imports" / f"lesson-1-{number}"
    original = BeautifulSoup(data.decode("utf-8-sig"), "html.parser")
    formulae = original.main.select("[data-tex]")
    if len(formulae) != all_count or len(original.main.select('[data-display="true"]')) != display_count:
        raise ValueError("Unexpected equation count")
    keys = catalog_keys(original.main)
    values = (destination / "static-fa.txt").read_text(encoding="utf-8").splitlines()
    translations = dict(zip(keys, values, strict=True))
    catalog = json.loads((destination / "interactive-fa.json").read_text(encoding="utf-8"))
    (destination / "experiment.py").write_text(original.main.select_one("pre code").get_text(), encoding="utf-8")
    (destination / "lesson.mjs").write_text(authored_runtime(original, catalog), encoding="utf-8")
    for language, suffix, dictionary in (("en", "", {}), ("fa", "-fa", translations)):
        options = layout(BeautifulSoup(str(original.main), "html.parser"), dictionary, number, language, count_before)
        for file, value in zip(("article.html", "outline.json", "search.txt"), options, strict=True):
            stem, extension = file.split(".")
            if extension == "json":
                value = json.dumps(value, ensure_ascii=False, indent=2)
            (destination / f"{stem}{suffix}.{extension}").write_text(value + "\n", encoding="utf-8")
    make_inventory(destination, number)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("lesson", type=int, choices=SOURCES)
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    import_lesson(args.source, args.lesson)
