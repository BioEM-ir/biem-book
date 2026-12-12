"""Generate the reviewed English and Persian Lesson 1.2 editions."""
from argparse import ArgumentParser
import base64
from csv import DictWriter
from hashlib import sha256
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup
import build
from published_lesson import WAVE_ASSET_TOKEN, WAVE_IMPORT
from wave_translation import catalog_keys, original_text, translate_lesson


LESSON = build.ROOT / "preview" / "lesson-1-2"
SOURCE_HASH = "740a5268421bcce090b5ed61734acd52fdcdd9e8cbd30a7bed4a55583a197507"
EXPECTED = {"[data-math]": 250, "[data-math=block]": 142, "img": 51, "figure": 50,
            "[data-lab]": 9, ".question": 12, "[data-diagram]": 3, ".check": 14}


def load_source(path):
    source = path.read_bytes()
    if sha256(source).hexdigest() != SOURCE_HASH:
        raise ValueError("Supply the reviewed Bioelectromagnetics_Lesson_1.2.html export")
    soup = BeautifulSoup(source.replace(b"\r\n", b"\n"), "html.parser")
    for selector, total in EXPECTED.items():
        if len(soup.main.select(selector)) != total:
            raise ValueError(f"Unexpected source count for {selector}")
    return soup


def image_inventory(main, media, destination):
    rows = []
    for position, (figure, name) in enumerate(zip(main.find_all("img"), media["slots"], strict=True), 1):
        reviewed = media["figures"].get(name, {})
        image_type, encoded = figure["src"].split(",", 1)
        if image_type not in {"data:image/jpeg;base64", "data:image/png;base64"}:
            raise ValueError(f"Unexpected source image format at slot {position}")
        payload = base64.b64decode(encoded, validate=True)
        source = figure.find_parent("a", href=True)
        resource = figure.find_parent(class_="resource")
        resource_links = resource.select("a[href]:not(:has(img))") if resource else []
        rows.append({
            "item": position, "source_alt": figure["alt"], "export_sha256": sha256(payload).hexdigest(),
            "export_link": source["href"] if source else "",
            "related_reading": next((link["href"] for link in resource_links), ""),
            "published_image": reviewed.get("file", "BioEM citation mark"),
            "published_credit": reviewed.get("credit", "BioEM Academy"),
            "published_source": reviewed.get("source", ""),
            "published_license": reviewed.get("license", "Original BioEM artwork"),
            "license_url": reviewed.get("license_url", ""),
        })
    with (destination / "image-inventory.csv").open("w", encoding="utf-8-sig", newline="") as file:
        writer = DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def extract_download(main, destination):
    code = main.select_one("a.file-link[download]")
    script_data = base64.b64decode(code["href"].split(",", 1)[1], validate=True)
    script_name = "wave-equation-experiment.py"
    compile(script_data, script_name, "exec")
    (destination / script_name).write_bytes(script_data)
    code["href"] = WAVE_ASSET_TOKEN + script_name
    code["download"] = script_name


def apply_media(main, soup, media, label, lang):
    for image, name in zip(main.find_all("img"), media["slots"], strict=True):
        if name == "citation":
            image.attrs.update(src=WAVE_ASSET_TOKEN + "citation.svg", alt="", width="16", height="16")
            continue
        graphic = media["figures"][name]
        image.attrs.update(src=WAVE_ASSET_TOKEN + "media/" + graphic["file"],
                           alt=graphic["alt"][lang], width=graphic["width"], height=graphic["height"],
                           decoding="async")
        if image.find_parent(class_="hero") is None:
            image["loading"] = "lazy"
        figure = image.find_parent("figure")
        caption = soup.new_tag("figcaption", attrs={"class": "wave-visual-credit"})
        caption.append(graphic["alt"][lang])
        detail = soup.new_tag("span")
        if "source" in graphic:
            detail.append(label("Image credit") + " · ")
            author = soup.new_tag("a", href=graphic["source"], lang="en", dir="ltr")
            author.string = graphic["credit"]
            license_link = soup.new_tag("a", href=graphic["license_url"], lang="en", dir="ltr")
            license_link.string = graphic["license"]
            detail.extend([author, " · ", license_link])
        else:
            detail.append(label("BioEM Academy · Illustrative model"))
        caption.append(detail)
        if figure is None:
            raise ValueError(f"Expected media slot for {name}")
        figure.append(caption)
        original_link = image.find_parent("a")
        original_link["aria-label"] = f'{label("Original image from the supplied lesson")} · {image["alt"]}'


def add_equations(main, soup, label, lesson=2, previous_total=54, *, chapter=1):
    index = soup.new_tag("details", attrs={"class": "equation-index"})
    summary = soup.new_tag("summary")
    summary.string = label("Equation references")
    groups = soup.new_tag("ul")
    index.extend([summary, groups])
    main.insert(0, index)
    section = label(f"Lesson {chapter}.{lesson}")
    previous = ""
    number = previous_total
    for node in main.select("h2, [data-math=block]"):
        if node.name == "h2":
            section = node.get_text(" ", strip=True)
            continue
        number += 1
        anchor = f"eq-{chapter}-{lesson}-{number - previous_total}"
        node.wrap(soup.new_tag("span", attrs={"class": "wave-equation", "id": anchor, "dir": "ltr"}))
        node["tabindex"] = "0"
        node["role"] = "group"
        node["aria-label"] = label("Displayed equation")
        link = soup.new_tag("a", href=f"#{anchor}", attrs={"class": "equation-number"})
        link.string = f"({chapter}.{number})"
        link["aria-label"] = f"{label('Permanent link to Equation')} {chapter}.{number}"
        node.parent.append(link)
        if section != previous:
            group = soup.new_tag("li")
            group.append(f"{section} ")
            groups.append(group)
            previous = section
        reference = soup.new_tag("a", href=f"#{anchor}", dir="ltr")
        reference.string = link.string
        group.extend([" ", reference])


def mark_callouts(main, soup, label):
    for paragraph in main.find_all("p"):
        if paragraph.has_attr("data-admonition"):
            kind = paragraph["data-admonition"]
        else:
            continue
        paragraph["class"] = [*paragraph.get("class", []), "lecture-callout", f"lecture-{kind}"]
        chip = soup.new_tag("span", attrs={"class": "lecture-callout-label"})
        chip.string = label({"example": "Worked example", "caution": "Caution", "equation": "Key equation"}[kind])
        paragraph.insert(0, chip)
    for heading in main.select("[data-worked-example]"):
        example = soup.new_tag("section", attrs={"class": "lecture-callout lecture-example",
                                                 "aria-labelledby": heading["id"]})
        heading["class"] = ["lecture-callout-label"]
        heading.insert_before(example)
        for node in [heading, *heading.next_siblings]:
            if node is not heading and getattr(node, "name", "") in {"h2", "h3"}:
                break
            example.append(node.extract())


def adapt_content(soup, translations, ui, media, lang):
    main = soup.main
    for paragraph in main.find_all("p"):
        title = original_text(paragraph.get_text())
        if title.startswith(("However, not every spatially and temporally varying field",
                             "These relationships describe the plane-wave solution",
                             "This ratio alone does not determine")):
            paragraph["data-admonition"] = "caution"
        elif title.startswith("Local dynamics + spatial coupling"):
            paragraph["data-admonition"] = "equation"
    for heading in main.find_all("h3"):
        if heading.get_text(" ", strip=True) == "Worked example":
            heading["data-worked-example"] = ""
    if translations:
        translate_lesson(main, translations, soup)
    for equation in main.select("[data-math=block]"):
        if equation["data-tex"].lstrip().startswith(r"\boxed{"):
            wrapper = soup.new_tag("p", attrs={"data-admonition": "equation"})
            if equation.parent.name == "p" and len(equation.parent.find_all(recursive=False)) == 1:
                equation.parent["data-admonition"] = "equation"
            elif equation.parent.name != "p":
                equation.wrap(wrapper)

    label = lambda text: ui.get(text, text)
    apply_media(main, soup, media, label, lang)
    download = main.select_one("#download-lesson")
    filename = f"lesson-1-2-{lang}.html"
    download["data-original-url"] = WAVE_ASSET_TOKEN + filename
    download["data-filename"] = filename
    note = soup.new_tag("p")
    note.string = label("This book edition keeps original preview links for reference and uses credited or original teaching visuals. The interactive HTML download contains the book edition.")
    main.select_one("details.export").append(note)
    main.h1.name = "h2"
    outline = []
    for position, heading in enumerate(main.select("h2, h3"), 1):
        heading["id"] = heading.get("id", f"wave-heading-{position}")
        outline.append([heading["id"], heading.get_text(" ", strip=True), int(heading.name[-1])])
    add_equations(main, soup, label)
    mark_callouts(main, soup, label)
    for table in main.select(".table-wrap"):
        table["class"].append("table-scroll")
        table["tabindex"] = "0"
        table["role"] = "region"
        table["aria-label"] = label("Scrollable data table")
    search_text = " ".join(original_text(run) for run in main.stripped_strings)
    return f'<div class="wave-lesson">{main.decode_contents()}</div>', outline, search_text


def load_translations(path):
    data = build.load_json(path)
    return data["prose"], data["interface"]


def prepare_publication(original):
    source = load_source(original)
    assets = build.ROOT / WAVE_IMPORT
    assets.mkdir(parents=True, exist_ok=True)
    prose, interface = load_translations(LESSON / "fa.json")
    keys = catalog_keys(source.main)
    missing = set(keys) - prose.keys()
    if missing:
        raise ValueError(f"Persian lesson is missing {len(missing)} strings: {next(iter(sorted(missing)))}")
    media = build.load_json(LESSON / "media.json")
    image_inventory(source.main, media, assets)
    extract_download(source.main, assets)
    (assets / "lesson.mjs").write_text(authored_runtime(source, interface), encoding="utf-8", newline="\n")
    original_markup = str(source.main)
    for lang in ("en", "fa"):
        article, outline, search_text = adapt_content(
            BeautifulSoup(original_markup, "html.parser"),
            prose if lang == "fa" else {}, interface if lang == "fa" else {}, media, lang,
        )
        suffix = "-fa" if lang == "fa" else ""
        for name, value in {
            f"article{suffix}.html": article,
            f"outline{suffix}.json": json.dumps(outline, ensure_ascii=False, indent=2),
            f"search{suffix}.txt": search_text,
        }.items():
            (assets / name).write_text(value + "\n", encoding="utf-8", newline="\n")
    print(f"Lesson 1.2 English and Persian editions generated at {assets}", flush=True)


def authored_runtime(soup, interface):
    script = re.sub(r"\r+\n", "\n", soup.select("script")[-1].string)
    start = script.index('"use strict";')
    stop = script.index("MathJax.startup.promise")
    script = script[start:stop]
    script = re.sub(r'document\.getElementById\("download-lesson"\).*?(?=document\.getElementById\("next-lesson"\))',
                    "", script, flags=re.S)
    replacements = {
        'node.setAttribute(key, value)': 'node.setAttribute(key, key === "aria-label" ? waveText(value) : value)',
        'node.append(...children);': 'node.append(...children.map(child => typeof child === "string" ? waveText(child) : child));',
        'readout.textContent=content;': 'readout.textContent=waveText(String(content));',
        'g.font = "12px system-ui";': 'g.font = waveIsPersian ? "12px Vazirmatn Variable, sans-serif" : "12px system-ui";\n  g.direction = "ltr";',
        'g.fillText(yLabel || "",': 'g.fillText(waveText(yLabel || ""),',
        'g.fillText(xLabel || "",': 'g.fillText(waveText(xLabel || ""),',
        'g.fillText("Propagation",': 'g.fillText(waveText("Propagation"),',
        '"/12 answered"': 'waveText("/12 answered")',
        '"Score: "+total': 'waveText("Score: ")+total',
        'missing+" unanswered"': 'missing+waveText(" unanswered")',
        '" of "+checkboxes.length+" learning objectives completed"': 'waveText(" of ")+checkboxes.length+waveText(" learning objectives completed")',
        '"Instantaneous detector signal: "+u(detector,time).toFixed(4)+" amplitude units"': 'waveText("Instantaneous detector signal: ")+u(detector,time).toFixed(4)+waveText(" amplitude units")',
        'regime.textContent="Conduction current is zero. The curve at the lower plot limit represents a ratio of zero.";':
            'regime.textContent=waveText("Conduction current is zero. The curve at the lower plot limit represents a ratio of zero.");',
        'regime.textContent=r>10?"Conduction-dominated regime":r<.1?"Displacement-dominated regime":"Both currents are significant";':
            'regime.textContent=waveText(r>10?"Conduction-dominated regime":r<.1?"Displacement-dominated regime":"Both currents are significant");',
        'feedback.textContent=(correct?"Correct. ":choice?"Incorrect. Correct answer: "+option+". ":"Unanswered. Correct answer: "+option+". ")+explanations[i];':
            'feedback.textContent=waveText(correct?"Correct. ":choice?"Incorrect. Correct answer: ":"Unanswered. Correct answer: ")+(correct?"":option+". ")+waveText(explanations[i]);',
        'const prompt="Start Lesson 1.3 — Frequency, amplitude and wave properties.";':
            'const prompt=waveText("Start Lesson 1.3 — Frequency, amplitude and wave properties.");',
        'status.textContent="Lesson 1.3 prompt copied.";': 'status.textContent=waveText("Lesson 1.3 prompt copied.");',
        'status.textContent="The Lesson 1.3 prompt is selected and ready to copy.";':
            'status.textContent=waveText("The Lesson 1.3 prompt is selected and ready to copy.");',
        '#1764a8': '#244fab',
        '#be611f': '#966000',
        '#253746': '#17273a',
    }
    for before, after in replacements.items():
        if before not in script:
            raise ValueError(f"An authored wave presentation boundary is missing: {before}")
        script = script.replace(before, after)
    adapter = (LESSON / "adapter.js").read_text(encoding="utf-8")
    return f"const persian = {json.dumps(interface, ensure_ascii=False)};\n{adapter}\n{script.rstrip()}\nmountWaveLesson();\n"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    prepare_publication(args.source)


if __name__ == "__main__":
    main()
