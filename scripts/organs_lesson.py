"""Attach the organ models to the MyST article in the standard book reader."""
import csv
import json
import shutil

from bs4 import BeautifulSoup
from markupsafe import Markup

from published_lesson import _inline_styles, _offline_wave


ORGANS_ROUTE = "chapters/biology/cells-to-organs/"
NAME = "lesson-2-5"
PREVIEW_PREFIX = "https://images.openai.com/static-rsc-4/"


def embed_previews(article, reader, source, lang):
    with (source / "image-inventory.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    links = reader.select(f'a[href^="{PREVIEW_PREFIX}"]')
    if [link["href"] for link in links] != [row["source"] for row in rows]:
        raise ValueError(f"Preview positions in Lesson 2.5 ({lang}) differ from the image inventory")

    def figure(link, row):
        alt = link.get_text(" ", strip=True).rstrip(" ↗")
        frame = article.new_tag("figure", attrs={"class": "organs-preview", "id": row["slot"]})
        original = article.new_tag("a", href=link["href"], target="_blank", rel="noopener noreferrer")
        image = article.new_tag("img", src=link["href"], alt=alt, loading="lazy", decoding="async",
                                referrerpolicy="no-referrer")
        original.append(image)
        caption = article.new_tag("figcaption")
        caption.string = alt
        frame.extend([original, caption])
        return frame

    images = dict(zip(map(id, links), rows, strict=True))
    for link, row in zip(links, rows, strict=True):
        if not link.parent:
            continue
        paragraph = link.find_parent("p")
        if paragraph:
            group = article.new_tag("div", attrs={"class": "organs-previews"})
            nearby = paragraph.select(f'a[href^="{PREVIEW_PREFIX}"]')
            for other in nearby:
                group.append(figure(other, images[id(other)]))
            paragraph.replace_with(group)
            for other in nearby:
                other.extract()
        else:
            link.replace_with(figure(link, row))

    # Give the opening illustrations room on phones without requiring a table swipe.
    overview = reader.find(id=rows[0]["slot"]).find_parent("table")
    if overview:
        gallery = article.new_tag("div", attrs={"class": "organs-previews"})
        for preview in overview.select(".organs-preview"):
            gallery.append(preview.extract())
        for row in overview.select("tr"):
            row.find_all(["th", "td"], recursive=False)[-1].decompose()
        overview.parent.insert_before(gallery)


def install_organs_lesson(page, root, static, url):
    source = root / "imports" / NAME
    destination = static / NAME
    destination.mkdir(exist_ok=True)
    for name in ("image-inventory.csv", "lesson.mjs", "models.mjs"):
        shutil.copyfile(source / name, destination / name)
    shutil.copyfile(static / "mark.svg", destination / "citation.svg")
    prefix = url(f"_bioem/{NAME}/")
    lang = page["lang"]
    direction = "rtl" if lang == "fa" else "ltr"
    article = BeautifulSoup(f'<div class="organs-lesson" lang="{lang}" dir="{direction}"></div>', "html.parser")
    reader = article.div
    reader.append(BeautifulSoup(str(page["html"]), "html.parser"))
    if lang == "fa":
        # MyST labels are unique within the project. Preserve public deep links
        # once each language edition has its own HTML document.
        for node in reader.select('[id^="organs-fa-"]'):
            node["id"] = node["id"].removeprefix("organs-fa-")
        for node in reader.select('a[href^="#organs-fa-"]'):
            node["href"] = "#" + node["href"].removeprefix("#organs-fa-")
        page["outline"] = [(anchor.removeprefix("organs-fa-"), title, level)
                           for anchor, title, level in page["outline"]]
    component_file = "components-fa.html" if lang == "fa" else "components.html"
    components = BeautifulSoup((source / component_file).read_text(encoding="utf-8"), "html.parser")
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
    embed_previews(article, reader, source, lang)
    for link in reader.select('a[href^="https://"], a[href^="http://"]'):
        link.attrs.update(target="_blank", rel="noopener noreferrer")
    for number, link in enumerate(reader.select("a[aria-label='Link to this Equation']"), 96):
        link.string = f"(2.{number})"
    if lang == "fa":
        accessibility_labels = {
            "Scrollable data table": "جدول دادهٔ پیمایش‌پذیر",
            "Displayed equation": "معادله",
            "Link to this Equation": "پیوند به این معادله",
            "Link to this Section": "پیوند به این بخش",
        }
        for node in reader.select("[aria-label], [title]"):
            for attr in ("aria-label", "title"):
                if node.get(attr) in accessibility_labels:
                    node[attr] = accessibility_labels[node[attr]]
    digits = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩٫", "01234567890123456789.")
    for row in reader.select("table tr"):
        cell = row.find("td")
        if cell and cell.get_text(strip=True).translate(digits) in {f"2.5.{i}" for i in range(1, 16)}:
            section = cell.get_text(strip=True)
            cell.clear()
            anchor = article.new_tag("a", href="#s" + section.translate(digits).split(".")[-1])
            anchor.string = section
            cell.append(anchor)
    offline_name = f"{NAME}-{lang}.html"
    reader.select_one("#download-lesson")["href"] = prefix + offline_name
    search = " ".join(reader.stripped_strings)
    payload = article.new_tag("script", type="application/json", id="lesson-25-data")
    data = json.loads((source / "data.json").read_text(encoding="utf-8"))
    if lang == "fa":
        data.update(json.loads((source / "strings-fa.json").read_text(encoding="utf-8")))
    payload.string = json.dumps(data,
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

