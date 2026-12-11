"""Assemble the reviewed Lesson 1.1 import inside the static book template."""
from pathlib import Path
import json
import shutil

from markupsafe import Markup


ROUTE = "chapters/electromagnetics/what-is-a-field/"
IMPORT = Path("imports/lesson-1-1")
LIBRARY = Path("preview/lesson-1-1")
ASSET_PATH = "_bioem/lesson-1-1/"
ASSET_TOKEN = "__BIOEM_LESSON_1_1_ASSETS__/"


def install_lesson(root, static, url):
    source = root / IMPORT
    shared = root / LIBRARY
    destination = static / "lesson-1-1"
    prefix = url(ASSET_PATH)
    destination.mkdir(exist_ok=True)
    for folder in ("katex", "media"):
        shutil.copytree(shared / folder, destination / folder)
    shutil.copyfile(shared / "lesson.css", destination / "lesson.css")
    shutil.copyfile(source / "image-inventory.csv", destination / "image-inventory.csv")
    runtime = (source / "lesson.mjs").read_text(encoding="utf-8").replace(ASSET_TOKEN, prefix)
    (destination / "lesson.mjs").write_text(runtime, encoding="utf-8")
    return {
        "html": Markup((source / "article.html").read_text(encoding="utf-8").replace(ASSET_TOKEN, prefix)),
        "outline": json.loads((source / "outline.json").read_text(encoding="utf-8")),
        "search": (source / "search.txt").read_text(encoding="utf-8"),
        "scripts": [(f"{prefix}katex/katex.min.js", False), (f"{prefix}lesson.mjs", True)],
        "styles": [f"{prefix}katex/katex.min.css", f"{prefix}lesson.css"],
        "asset_credit": f"{prefix}image-inventory.csv",
    }
