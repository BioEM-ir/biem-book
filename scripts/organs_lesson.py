"""Attach the organ models to the MyST article in the standard book reader."""
import json
from pathlib import Path
import shutil

from bs4 import BeautifulSoup
from markupsafe import Markup

from published_lesson import _inline_styles, _offline_wave


ORGANS_ROUTE = "chapters/biology/cells-to-organs/"
NAME = "lesson-2-5"


def install_organs_lesson(page, root, static, url):
    source = root / "imports" / NAME
    destination = static / NAME
    destination.mkdir(exist_ok=True)
    for name in ("image-inventory.csv", "lesson.mjs", "models.mjs"):
        shutil.copyfile(source / name, destination / name)
    shutil.copyfile(static / "mark.svg", destination / "citation.svg")
    prefix = url(f"_bioem/{NAME}/")
    lang = page["lang"]
    article = BeautifulSoup('<div class="organs-lesson" lang="en" dir="ltr"></div>', "html.parser")
    reader = article.div
    reader.append(BeautifulSoup(str(page["html"]), "html.parser"))
    components = BeautifulSoup((source / "components.html").read_text(encoding="utf-8"), "html.parser")
    slots = {f"bioem25-{node['id']}": node for node in components.find_all("template")}
    for paragraph in reader.select("p"):
        key = paragraph.get_text(strip=True)
        if key.startswith("bioem25-"):
            node = slots.pop(key)
            paragraph.replace_with(*list(node.contents))
        elif key and "\u0600" <= key[0] <= "\u06ff":
            paragraph.attrs.update(lang="fa", dir="rtl")
    if slots:
        raise ValueError(f"Missing activity placements: {list(slots)}")
    if lang == "fa":
        reader.insert(0, BeautifulSoup(
            '<p lang="fa" dir="rtl">این درس با متن اصلی انگلیسی و عنوان‌های فارسی ارائه شده است.</p>',
            "html.parser",
        ))
    for link in reader.select('a[href^="https://"], a[href^="http://"]'):
        link.attrs.update(target="_blank", rel="noopener noreferrer")
    for number, link in enumerate(reader.select("a[aria-label='Link to this Equation']"), 96):
        link.string = f"(2.{number})"
    for row in reader.select("table tr"):
        cell = row.find("td")
        if cell and cell.get_text(strip=True) in {f"2.5.{i}" for i in range(1, 16)}:
            section = cell.get_text(strip=True)
            cell.clear()
            anchor = article.new_tag("a", href="#s" + section.split(".")[-1])
            anchor.string = section
            cell.append(anchor)
    offline_name = f"{NAME}-{lang}.html"
    reader.select_one("#download-lesson")["href"] = prefix + offline_name
    search = " ".join(reader.stripped_strings)
    payload = article.new_tag("script", type="application/json", id="lesson-25-data")
    payload.string = json.dumps(json.loads((source / "data.json").read_text(encoding="utf-8")),
                                ensure_ascii=False).replace("<", r"\u003c")
    reader.append(payload)
    page.update(html=Markup(str(reader)), asset_credit=prefix + "image-inventory.csv",
                scripts=[(prefix + "lesson.mjs", True)])
    # Keep the downloadable reader functional under file:// without module requests.
    styles = [static / "katex/katex.min.css", static / "site.css", static / "organs-lesson.css"]
    css = "\n".join(_inline_styles(path) for path in styles)
    models = (source / "models.mjs").read_text(encoding="utf-8").replace("export function", "function")
    script = (source / "lesson.mjs").read_text(encoding="utf-8")
    runtime = script.replace('import { chain, dipole } from "./models.mjs";', models)
    offline = _offline_wave(str(reader), lang, page["title"], destination, css,
                            runtime.replace("</script", r"<\/script"), include_title=True)
    (destination / offline_name).write_text(offline, encoding="utf-8")
    return [url("_bioem/katex/katex.min.css"), url("_bioem/organs-lesson.css")], search

