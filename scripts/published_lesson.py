"""Assemble reviewed interactive lessons inside the static book template."""
import base64
import csv
from html import escape
import re
from pathlib import Path
import json
import shutil

from markupsafe import Markup
from bs4 import BeautifulSoup


ROUTE = "chapters/electromagnetics/what-is-a-field/"
IMPORT = Path("imports/lesson-1-1")
LIBRARY = Path("preview/lesson-1-1")
ASSET_PATH = "_bioem/lesson-1-1/"
ASSET_TOKEN = "__BIOEM_LESSON_1_1_ASSETS__/"
WAVE_ROUTE = "chapters/electromagnetics/what-is-a-wave/"
WAVE_IMPORT = Path("imports/lesson-1-2")
WAVE_ASSET_TOKEN = "__BIOEM_LESSON_1_2_ASSETS__/"
WAVE_ROUTES = {
    WAVE_ROUTE: 2,
    "chapters/electromagnetics/wave-properties/": 3,
    "chapters/electromagnetics/electromagnetic-and-acoustic-waves/": 4,
    "chapters/electromagnetics/what-is-a-spectrum/": 5,
    "chapters/electromagnetics/epsilon-and-mu/": 6,
    "chapters/electromagnetics/wave-generation/": 7,
    "chapters/electromagnetics/what-is-an-antenna/": 8,
    "chapters/electromagnetics/what-is-a-waveguide/": 9,
}
CELL_ROUTE = "chapters/biology/cell-biology/"
MOLECULAR_ROUTE = "chapters/biology/molecular-foundations/"
BIOLOGY_TITLES = {
    1: ("Cell biology and organization", "زیست‌شناسی سلول و سازمان‌یافتگی آن"),
    2: ("Molecular and submolecular foundations", "مبانی مولکولی و زیرمولکولی"),
}
INTERACTIVE_LESSON_ROUTES = {
    **{route: (1, number) for route, number in WAVE_ROUTES.items()},
    CELL_ROUTE: (2, 1),
    MOLECULAR_ROUTE: (2, 2),
}
WAVE_TITLES = {
    2: ("What is a wave?", "موج چیست؟"),
    3: ("Frequency, amplitude and wave properties", "بسامد، دامنه و ویژگی‌های موج"),
    4: ("Electromagnetic and acoustic waves", "موج‌های الکترومغناطیسی و صوتی"),
    5: ("What is a spectrum?", "طیف چیست؟"),
    6: ("Material parameters epsilon and mu", "پارامترهای ماده: ε و μ"),
    7: ("How electromagnetic waves are generated", "موج‌های الکترومغناطیسی چگونه تولید می‌شوند؟"),
    8: ("What is an antenna?", "آنتن چیست؟"),
    9: ("What is a waveguide?", "موج‌بر چیست؟"),
}
ULTRASOUND_IMAGE = "fetal-ultrasound.jpg"


def install_lesson(root, static, url, lang):
    source = root / IMPORT
    shared = root / LIBRARY
    destination = static / "lesson-1-1"
    prefix = url(ASSET_PATH)
    if not destination.exists():
        destination.mkdir()
        for folder in ("katex", "media"):
            shutil.copytree(shared / folder, destination / folder)
        shutil.copyfile(shared / "lesson.css", destination / "lesson.css")
        shutil.copyfile(source / "image-inventory.csv", destination / "image-inventory.csv")
        runtime = (source / "lesson.mjs").read_text(encoding="utf-8").replace(ASSET_TOKEN, prefix)
        (destination / "lesson.mjs").write_text(runtime, encoding="utf-8")
    suffix = "-fa" if lang == "fa" else ""
    return {
        "html": Markup((source / f"article{suffix}.html").read_text(encoding="utf-8").replace(ASSET_TOKEN, prefix)),
        "outline": json.loads((source / f"outline{suffix}.json").read_text(encoding="utf-8")),
        "search": (source / f"search{suffix}.txt").read_text(encoding="utf-8"),
        "scripts": [(f"{prefix}katex/katex.min.js", False), (f"{prefix}lesson.mjs", True)],
        "styles": [f"{prefix}katex/katex.min.css", f"{prefix}lesson.css"],
        "asset_credit": f"{prefix}image-inventory.csv",
    }


def _data_url(path):
    kind = {".webp": "image/webp", ".jpg": "image/jpeg", ".svg": "image/svg+xml",
            ".png": "image/png", ".gif": "image/gif",
            ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf",
            ".py": "text/x-python", ".webm": "video/webm"}[path.suffix]
    return f"data:{kind};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def _inline_styles(path):
    css = path.read_text(encoding="utf-8")
    imports = re.compile(r'''@import url\(["']?([^"')]+)["']?\);''')
    rules = imports.sub("", css)
    if path.name == "katex.min.css":
        rules = re.sub(r',url\([^)]*\.(?:woff|ttf)\) format\("[^"]+"\)', "", rules)
    urls = re.compile(r'''url\(["']?([^"')]+)["']?\)''')
    rules = urls.sub(lambda match: f'url("{_data_url(path.parent / match[1])}")', rules)
    return "\n".join([*(_inline_styles(path.parent / match[1]) for match in imports.finditer(css)), rules])


def _offline_wave(article, lang, title, destination, styles, runtime, *, include_title=False):
    soup = BeautifulSoup(article, "html.parser")
    soup.select_one("#download-lesson").decompose()
    for node in soup.select("[src], [href]"):
        for attribute in ("src", "href"):
            value = node.get(attribute, "")
            if value.startswith(WAVE_ASSET_TOKEN):
                node[attribute] = _data_url(destination / value.removeprefix(WAVE_ASSET_TOKEN))
    direction = "rtl" if lang == "fa" else "ltr"
    layout = ".document{width:min(980px,100%);margin:1rem auto}.wave-lesson{margin-block-start:1rem}"
    heading = f'<h1>{escape(title)}</h1>' if include_title else ""
    return (
        f'<!doctype html><html lang="{lang}" dir="{direction}" data-theme="light"><head>'
        f'<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>{escape(title)} | BioEM Academy</title>'
        f'<link rel="icon" href="{_data_url(destination / "citation.svg")}" type="image/svg+xml">'
        f'<style>{styles}\n{layout}</style></head>'
        f'<body><main class="document"><article class="myst-content">{heading}{soup}</article></main>'
        f'<script>{runtime}</script></body></html>'
    )


def add_molecular_gallery(source, static, destination):
    """Keep the original export reproducible and attach the bilingual viewer at build time."""
    with (source / "preview-labels.tsv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
    labels = {row["line"]: [row["en"], row["fa"]] for row in rows}
    for locale in ("article.html", "article-fa.html"):
        article = (source / locale).read_text(encoding="utf-8")
        slots = re.findall(r'data-image-line="(\d+)"', article)
        if slots != list(labels) or len(slots) != len(rows) or not all(all(pair) for pair in labels.values()):
            raise ValueError(f"Missing, duplicate or out-of-order preview caption for {locale}")
    script = (static / "molecular-gallery.js").read_text(encoding="utf-8")
    with (destination / "lesson.mjs").open("a", encoding="utf-8") as file:
        file.write("\n;(" + script + ")(" + json.dumps(labels, ensure_ascii=False) + ");\n")


def install_wave_lesson(root, static, url, lang, number=2, *, chapter=1):
    name = f"lesson-{chapter}-{number}"
    is_biology_lesson = chapter == 2
    first_wave_lesson = (chapter, number) == (1, 2)
    extra_styles = ["extended-lesson.css"] if number >= 7 or is_biology_lesson else []
    if is_biology_lesson:
        extra_styles.append("cell-lesson.css")
    if (chapter, number) == (2, 2):
        extra_styles.append("molecular-lesson.css")
    titles = BIOLOGY_TITLES[number] if is_biology_lesson else WAVE_TITLES[number]
    source = root / "imports" / name
    library = root / "preview" / name
    katex = root / LIBRARY / "katex"
    destination = static / name
    asset_path = f"_bioem/{name}/"
    prefix = url(asset_path)
    katex_url = url(ASSET_PATH + "katex/")
    if not destination.exists():
        destination.mkdir()
        shutil.copytree(library / "media", destination / "media")
        if (chapter, number) == (1, 4):
            shutil.copyfile(root / "preview" / "lesson-1-2" / "media" / ULTRASOUND_IMAGE,
                            destination / "media" / ULTRASOUND_IMAGE)
        for file in (source / "image-inventory.csv", source / "lesson.mjs", *source.glob("*.py")):
            shutil.copyfile(file, destination / file.name)
        if (chapter, number) == (2, 2):
            add_molecular_gallery(source, static, destination)
        shutil.copyfile(static / "mark.svg", destination / "citation.svg")
        base_styles = root / "preview" / "lesson-1-2" / "lesson.css"
        lesson_styles = base_styles if first_wave_lesson else static / "compact-lesson.css"
        shutil.copyfile(lesson_styles, destination / "lesson.css")
        sources = [katex / "katex.min.css", base_styles, static / "site.css"]
        if not first_wave_lesson:
            sources.append(lesson_styles)
        sources.extend(static / filename for filename in extra_styles)
        styles = "\n".join(_inline_styles(path) for path in sources)
        runtime = (katex / "katex.min.js").read_text(encoding="utf-8") + "\n" + (destination / "lesson.mjs").read_text(encoding="utf-8")
        for edition, suffix, title in zip(("en", "fa"), ("", "-fa"), titles, strict=True):
            article = (source / f"article{suffix}.html").read_text(encoding="utf-8")
            offline = _offline_wave(article, edition, title, destination, styles,
                                    runtime.replace("</script", r"<\/script"), include_title=is_biology_lesson)
            (destination / f"{name}-{edition}.html").write_text(offline, encoding="utf-8")
    suffix = "-fa" if lang == "fa" else ""
    return {
        "html": Markup((source / f"article{suffix}.html").read_text(encoding="utf-8").replace(WAVE_ASSET_TOKEN, prefix)),
        "outline": json.loads((source / f"outline{suffix}.json").read_text(encoding="utf-8")),
        "search": (source / f"search{suffix}.txt").read_text(encoding="utf-8"),
        "scripts": [(katex_url + "katex.min.js", False), (prefix + "lesson.mjs", True)],
        "styles": [katex_url + "katex.min.css", url("_bioem/lesson-1-2/lesson.css"),
                   *([prefix + "lesson.css"] if not first_wave_lesson else []),
                   *(url(f"_bioem/{filename}") for filename in extra_styles)],
        "asset_credit": prefix + "image-inventory.csv",
    }
