"""Assemble reviewed interactive lessons inside the static book template."""
import base64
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
            ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf",
            ".py": "text/x-python"}[path.suffix]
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


def _offline_wave(article, lang, destination, styles, runtime):
    soup = BeautifulSoup(article, "html.parser")
    soup.select_one("#download-lesson").decompose()
    for node in soup.select("[src], [href]"):
        for attribute in ("src", "href"):
            value = node.get(attribute, "")
            if value.startswith(WAVE_ASSET_TOKEN):
                node[attribute] = _data_url(destination / value.removeprefix(WAVE_ASSET_TOKEN))
    direction = "rtl" if lang == "fa" else "ltr"
    title = "موج چیست؟" if lang == "fa" else "What is a wave?"
    layout = ".document{width:min(980px,100%);margin:1rem auto}.wave-lesson{margin-block-start:1rem}"
    return (
        f'<!doctype html><html lang="{lang}" dir="{direction}" data-theme="light"><head>'
        f'<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>{escape(title)} | BioEM Academy</title><style>{styles}\n{layout}</style></head>'
        f'<body><main class="document"><article class="myst-content">{soup}</article></main>'
        f'<script>{runtime}</script></body></html>'
    )


def install_wave_lesson(root, static, url, lang):
    source = root / WAVE_IMPORT
    library = root / "preview" / "lesson-1-2"
    katex = root / LIBRARY / "katex"
    destination = static / "lesson-1-2"
    asset_path = "_bioem/lesson-1-2/"
    prefix = url(asset_path)
    katex_url = url(ASSET_PATH + "katex/")
    if not destination.exists():
        destination.mkdir()
        shutil.copytree(library / "media", destination / "media")
        for name in ("image-inventory.csv", "lesson.mjs", "wave-equation-experiment.py"):
            shutil.copyfile(source / name, destination / name)
        shutil.copyfile(library / "lesson.css", destination / "lesson.css")
        shutil.copyfile(static / "mark.svg", destination / "citation.svg")
        styles = "\n".join(_inline_styles(path) for path in (katex / "katex.min.css", library / "lesson.css", static / "site.css"))
        runtime = (katex / "katex.min.js").read_text(encoding="utf-8") + "\n" + (source / "lesson.mjs").read_text(encoding="utf-8")
        for edition, suffix in (("en", ""), ("fa", "-fa")):
            article = (source / f"article{suffix}.html").read_text(encoding="utf-8")
            offline = _offline_wave(article, edition, destination, styles, runtime.replace("</script", r"<\/script"))
            (destination / f"lesson-1-2-{edition}.html").write_text(offline, encoding="utf-8")
    suffix = "-fa" if lang == "fa" else ""
    return {
        "html": Markup((source / f"article{suffix}.html").read_text(encoding="utf-8").replace(WAVE_ASSET_TOKEN, prefix)),
        "outline": json.loads((source / f"outline{suffix}.json").read_text(encoding="utf-8")),
        "search": (source / f"search{suffix}.txt").read_text(encoding="utf-8"),
        "scripts": [(katex_url + "katex.min.js", False), (prefix + "lesson.mjs", True)],
        "styles": [katex_url + "katex.min.css", prefix + "lesson.css"],
        "asset_credit": prefix + "image-inventory.csv",
    }
