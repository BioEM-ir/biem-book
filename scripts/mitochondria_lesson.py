"""Add the Lesson 2.3 media and interactive controls to the rendered MyST reading."""
import csv
from html import unescape
import json
import re
import shutil

from bs4 import BeautifulSoup
from markupsafe import Markup

from membranes_lesson import gallery_script, make_node
from persian_reading import load_persian_catalog, localize_reader, translated, translated_data
from published_lesson import WAVE_ASSET_TOKEN, _inline_styles, _offline_wave


MITOCHONDRIA_ROUTE = "chapters/biology/mitochondria/"
NAME = "lesson-2-3"
STYLES = ("katex/katex.min.css", "molecular-lesson.css", "membranes-lesson.css", "mitochondria-lesson.css")
LABS_FA = (
    "مسیر متابولیکی مسدود", "جفت‌شدن واکنش‌ها", "انتقال الکترون", "کالبدشناسی میتوکندری",
    "مساحت کریستاها", "نقشهٔ تنفس", "حساب گلیکولیز", "چرخهٔ اسید سیتریک", "مجموعه‌های تنفسی",
    "ردگیری الکترون", "گرادیان الکتروشیمیایی", "چرخش سنتاز ATP", "استوکیومتری چرخانه",
    "محاسبهٔ ATP", "تنظیم انرژی", "همجوشی و شکافت", "میکروسکوپی سلول زنده", "ساختارهای مولکولی",
    "تحلیل تنفس", "پتانسیل غشا", "شبیه‌سازی موازنهٔ انرژی",
)
FIGURES = {
    1: ("Nutrients and O₂*", "Respiring cell", "CO₂*, waste and heat"),
    3: ("Nutrients", "Catabolism → ATP", "Anabolism → biomass"),
    4: ("ADP + Pᵢ", "Regeneration → ATP", "Hydrolysis → ADP + Pᵢ"),
    6: ("Ancestral host", "Bacterial endosymbiont", "Integrated mitochondrion"),
    7: ("Glucose · 6 C", "Investment · −2 ATP", "Payoff · two 3 C pyruvates · +4 ATP"),
    8: ("NADH via Complex I / Succinate via Complex II", "Ubiquinone", "Complex III · Cyt c · Complex IV"),
    9: ("Intermembrane space · higher H⁺ activity", "Selective inner membrane", "Matrix · lower H⁺ activity"),
    11: ("H⁺ crosses Fₒ", "Rotor and shaft turn", "F₁ makes ATP"),
    12: ("Pyruvate + NADH + H⁺", "Lactate dehydrogenase", "Lactate + NAD⁺"),
    15: ("Nutrient oxidation", "Carrier redox reactions", "H⁺ gradient", "Rotation", "ATP"),
}
VIDEO_IDS = (
    ("Glycolysis", "BO0zL03CtDs", "https://www.wehi.edu.au/wehi-tv/respiration-teacher-resources"),
    ("Pyruvate dehydrogenase", "rSPUYA3gWK8", "https://www.biointeractive.org/classroom-resources/cellular-respiration-hub"),
    ("Citric acid cycle", "IlSFn0gRyC4", "https://www.biointeractive.org/classroom-resources/citric-acid-cycle"),
    ("Electron transport chain", "zNpeuA4gtq0", "https://www.biointeractive.org/classroom-resources/electron-transport-chain"),
    ("ATP synthesis", "CSrtewCJbpg", "https://www.biointeractive.org/classroom-resources/atp-synthesis"),
    ("ATP in use", "vUC5njkOq7o", "https://www.biointeractive.org/classroom-resources/atp-use"),
)
ALLEN_PATH = "https://www.allencell.org/uploads/8/1/9/9/81996008/"


def video_figure(soup, title, source, credit_url, credit, native=False):
    figure = make_node(soup, "figure", **{"class": "membrane-simulation mito-video", "lang": "en", "dir": "ltr"})
    container = make_node(soup, "div", **{"class": "membrane-simulation-screen"})
    if native:
        player = make_node(soup, "video", src=source, controls="", preload="none", playsinline="",
                           **{"aria-label": title, "poster": source.replace(".mp4", ".jpg")})
    else:
        player = make_node(soup, "iframe", src=source, title=title, width="800", height="450",
                           loading="lazy", allowfullscreen="", allow="encrypted-media; picture-in-picture",
                           referrerpolicy="strict-origin-when-cross-origin")
    container.append(player)
    caption = make_node(soup, "figcaption")
    caption.extend([make_node(soup, "strong", title), make_node(soup, "a", credit, href=credit_url)])
    figure.extend([container, caption])
    return figure


def embed_media(soup, reader, entries):
    for entry in entries:
        pdb = entry["id"]
        for launch in list(reader.select(f'a[href^="https://www.rcsb.org/3d-view/{pdb}"]')):
            paragraph = launch.find_parent("p")
            figure = make_node(soup, "figure", **{"class": "membrane-embedded-structure"})
            figure.append(make_node(soup, "div", **{"data-mito-structure": pdb}))
            caption = make_node(soup, "figcaption")
            caption.extend([
                make_node(soup, "strong", f"{entry['label']} · {pdb}"),
                make_node(soup, "span", "Drag or use the angle and zoom controls. Carbon-alpha traces from deposited PDB coordinates (CC0)."),
                make_node(soup, "a", "RCSB structure record", href=f"https://www.rcsb.org/structure/{pdb}"),
            ])
            figure.append(caption)
            paragraph.insert_after(figure)
            # Retain the full viewer for the worksheet's surface/ribbon tasks.
            launch.string = "Full RCSB viewer with ribbon and surface modes"

    for title, video_id, original in VIDEO_IDS:
        links = reader.select(f'a[href^="{original}"]')
        if not links:
            raise ValueError(f"No location for {title} video")
        for link in links:
            credit = "HHMI BioInteractive · source and transcript"
            if "wehi.edu.au" in original:
                credit = "WEHI respiration resources"
            link.find_parent("p").insert_after(video_figure(
                soup, title, "https://www.youtube-nocookie.com/embed/" + video_id, original, credit))

    link = reader.select_one('a[href^="https://www.allencell.org/cell-observations/mitochondria-visualized-via-tom20"]')
    if link is None:
        raise ValueError("Missing live-cell microscopy placement")
    paragraph = link.find_parent("p")
    for title, filename in (
        ("Live hiPS cell · mitochondrial Tom20 time series", "20160424_i06_010fr20to60scalept75_8bit5fps__converted__446.mp4"),
        ("Live mitochondrial dynamics · high magnification", "tomm20_sr_100x_compare_3_airyscan_processingscalecrop8bit5fps__converted__324.mp4"),
    ):
        figure = video_figure(soup, title, ALLEN_PATH + filename, link["href"], "Allen Institute for Cell Science · Tom20 movies", native=True)
        paragraph.insert_after(figure)
        paragraph = figure


def install_mitochondria_lesson(page, root, static, url, english_article=None):
    lang = page["lang"]
    fa = lang == "fa"
    source = root / "imports" / NAME
    dest = static / NAME
    prefix = url(f"_bioem/{NAME}/")
    dest.mkdir(exist_ok=True)

    def read(name):
        return (source / name).read_text(encoding="utf-8")

    def local(en, persian):
        return persian if fa else en

    with (source / "image-inventory.csv").open(encoding="utf-8", newline="") as file:
        previews = {row["line"]: row for row in csv.DictReader(file)}
    states = json.loads(read("source-states.json"))
    data = json.loads(read("assessment.json"))
    data["milestones"] = states["milestones"]
    data["structures"] = json.loads(read("structures.json"))
    catalog = load_persian_catalog(source)
    captions = {line: [row["caption"], translated(row["caption"], catalog)]
                for line, row in previews.items() if row["display"] == "inline"}

    soup = BeautifulSoup('<div class="membrane-lesson molecular-lesson mitochondria-lesson"></div>', "html.parser")
    reader = soup.div
    reader["dir"] = local("ltr", "rtl")
    reader.append(BeautifulSoup(str(page["html"]), "html.parser"))
    if fa:
        original = make_node(soup, "article", lang="en", dir="ltr")
        original.append(BeautifulSoup(str(english_article["html"]), "html.parser"))
        original.find("p", string="bioem23-reader").decompose()
        reader.find("p", string="bioem23-full-lesson").replace_with(original)
        page["outline"].extend(english_article["outline"])

    for number, persian in enumerate(LABS_FA, 1):
        heading = reader.find(id=f"virtual-lab-{number}")
        if heading is None:
            raise ValueError(f"Laboratory heading {number} is missing")
        heading["tabindex"] = "-1"
        if fa:
            heading["data-lab-label"] = persian
    hero = make_node(soup, "header", **{"class": "hero membrane-intro"})
    tools = make_node(soup, "div", **{"class": "hero-tools"})
    tools.extend([
        make_node(soup, "a", local("Virtual laboratories", "آزمایشگاه‌های مجازی"), href="#virtual-lab-1"),
        make_node(soup, "a", local("Study progress", "پیشرفت یادگیری"), href="#mitochondria-progress"),
        make_node(soup, "a", local("Download HTML", "دریافت HTML"), href=prefix + f"{NAME}-{lang}.html",
                  id="download-lesson", download=f"{NAME}-{lang}.html"),
    ])
    hero.append(tools)
    reader.find("p", string="bioem23-reader").replace_with(hero)

    found = []
    figures = []
    widgets = []
    answers = []
    for node in list(reader.find_all("p")):
        if not (match := re.fullmatch(r"bioem23-(preview|widget|figure|answer)-([\w-]+)", node.get_text(strip=True))):
            continue
        category, key = match.groups()
        if category == "preview":
            photo = previews[key]
            if photo["display"] == "reference":
                details = make_node(soup, "details", **{"class": "source-reference"})
                details.extend([make_node(soup, "summary", local("Source export reference", "ارجاع در متن اولیه")),
                                make_node(soup, "a", photo["title"], href=photo["source"])])
                node.replace_with(details)
                continue
            title = captions[key][int(fa)]
            figure = make_node(soup, "figure", **{"data-image-line": key, "class": "linked-figure",
                                                 "id": f"picture-{key}"})
            opener = make_node(soup, "a", href=photo["source"],
                               **{"class": "preview-button", "data-image-trigger": ""})
            image = make_node(soup, "img", src=photo["source"], alt=title, decoding="async",
                              loading="lazy" if found else "eager", referrerpolicy="no-referrer")
            if not found:
                image["fetchpriority"] = "high"
            opener.append(image)
            credit = make_node(soup, "details", **{"class": "source-reference"})
            credit.extend([make_node(soup, "summary", local("Source", "منبع")),
                           make_node(soup, "strong", photo["title"]),
                           make_node(soup, "a", local("Original image", "تصویر اصلی"), href=photo["source"])])
            caption = make_node(soup, "figcaption")
            caption.extend([make_node(soup, "span", title, **{"class": "preview-title"}), credit])
            figure.extend([opener, caption])
            node.replace_with(figure)
            if fa and len(found) < 3:
                previous = reader.select_one(f'[data-image-line="{found[-1]}"]') if found else hero
                previous.insert_after(figure.extract())
            found.append(key)
        elif category == "widget":
            snapshot = make_node(soup, "details", **{"class": "source-reference membrane-snapshot", "dir": "ltr", "lang": "en"})
            title = (local("Pre-publication note in the export", "یادداشت پیش از انتشار")
                     if key == "original-publication-note" else
                     local("Visible state in the supplied export", "وضعیت نمایان در متن منبع"))
            snapshot.append(make_node(soup, "summary", title))
            if key == "21":
                snapshot.append(make_node(soup, "pre", states["plot"]))
            snapshot.append(make_node(soup, "pre", unescape(states[key])))
            node.replace_with(snapshot)
            if key == "original-publication-note":
                continue
            content = make_node(soup, "div", **{"class": "membrane-activity", "data-mito-lab": key,
                                              "dir": local("ltr", "rtl"), "lang": lang})
            if key == "exam":
                content.append(make_node(soup, "p", local(
                    "The export showed question 1. Questions 2–20 were written from the lesson.",
                    "متن اولیه پرسش نخست را داشت. پرسش‌های ۲ تا ۲۰ از محتوای درس نوشته شدند."),
                    **{"class": "membrane-note"}))
            if key == "21":
                content.append(make_node(soup, "a", local("Download tested Python program", "دریافت برنامهٔ آزمودهٔ پایتون"),
                                         href=WAVE_ASSET_TOKEN + "gradient_balance.py", download="gradient_balance.py"))
            snapshot.insert_before(content)
            widgets.append(key)
        elif category == "figure":
            index = int(key)
            caption = node.find_next_sibling("p")
            if caption is None or not caption.get_text(strip=True).startswith(f"Figure 2.3.{key} "):
                raise ValueError(f"Missing caption for Figure 2.3.{key}")
            if index not in FIGURES and index != 14:
                caption["id"] = f"mitochondria-figure-{key}"
                caption["class"] = ["membrane-caption"]
                node.decompose()
            else:
                figure = make_node(soup, "figure", id=f"mitochondria-figure-{key}", **{"class": "membrane-original"})
                if index == 14:
                    figure.append(make_node(soup, "div", **{"data-mito-figure": key}))
                else:
                    diagram = make_node(soup, "ol", **{"class": "mito-diagram", "aria-label": "Teaching schematic"})
                    for item in FIGURES[index]:
                        diagram.append(make_node(soup, "li", item))
                    figure.append(diagram)
                caption.name = "figcaption"
                figure.append(caption.extract())
                node.replace_with(figure)
            figures.append(index)
        else:
            index = int(key)
            answer = make_node(soup, "details", **{"class": "membrane-guidance"})
            answer.extend([make_node(soup, "summary", local("Show solution or research guidance", "نمایش راهنمای پاسخ")),
                           make_node(soup, "p", data["guidance"][index - 1], lang="en", dir="ltr")])
            node.replace_with(answer)
            if index > 6:
                answer.insert_after(make_node(soup, "div", **{"data-mito-homework": str(index - 6),
                                                           "dir": local("ltr", "rtl"), "lang": lang}))
            answers.append(index)
    assert found == list(captions) and figures == list(range(1, 16)) and answers == list(range(1, 19))
    assert {str(i) for i in range(1, 22)} <= set(widgets)
    embed_media(soup, reader, data["structures"])
    for anchor in reader.select('a[href^="https://"]'):
        anchor.attrs.update(target="_blank", rel="noopener noreferrer")
    for row in reader.select("tr"):
        first = row.find("td")
        if first and (match := re.fullmatch(r"2\.3\.(\d+)", first.get_text(strip=True))):
            label = first.get_text(strip=True)
            first.clear()
            first.append(make_node(soup, "a", label, href="#mitochondria-section-" + match[1]))

    if fa:
        localize_reader(soup, reader, page, catalog)
        data["questions"] = translated_data(data["questions"], catalog)
        data["milestones"] = translated_data(data["milestones"], catalog)
        data["ui"] = json.loads(read("ui-fa.json"))
    search = " ".join(reader.stripped_strings)
    payload = make_node(soup, "script", type="application/json", id="mitochondria-data")
    payload.string = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    reader.append(payload)
    module = read("lesson.mjs")
    gallery = gallery_script(static, captions)
    if not (dest / "lesson.mjs").exists():
        for name in ("models.mjs", "gradient_balance.py", "image-inventory.csv"):
            shutil.copyfile(source / name, dest / name)
        shutil.copyfile(static / "mark.svg", dest / "citation.svg")
        (dest / "lesson.mjs").write_text(module + gallery, encoding="utf-8")
    models = re.sub(r"\nexport \{[^}]+\};\s*$", "", read("models.mjs"))
    runtime = models + "\n" + re.sub(r"^import \{[^}]+\} from \"./models\.mjs\";", "", module) + gallery
    styles = "\n".join(_inline_styles(static / name) for name in ("site.css", *STYLES))
    offline_reader = BeautifulSoup(str(reader), "html.parser")
    for frame in offline_reader.select(".mito-video iframe[src]"):
        frame["data-mito-video"] = frame["src"]
        del frame["src"]
        frame["hidden"] = ""
        play = make_node(offline_reader, "button", local("Load embedded animation", "بارگذاری پویانمایی"),
                         type="button", **{"class": "mito-load-video"})
        frame.insert_before(play)
        frame.insert_before(make_node(offline_reader, "p", local(
            "The animation requires an internet connection.", "پویانمایی به اتصال اینترنت نیاز دارد."),
            **{"class": "membrane-note", "role": "status", "hidden": ""}))
    offline = _offline_wave(str(offline_reader), lang, page["title"], dest, styles,
                            runtime.replace("</script", r"<\/script"), include_title=True)
    (dest / f"{NAME}-{lang}.html").write_text(offline, encoding="utf-8")
    page.update(html=Markup(str(reader).replace(WAVE_ASSET_TOKEN, prefix)),
                asset_credit=prefix + "image-inventory.csv", scripts=[(prefix + "lesson.mjs", True)])
    return [url("_bioem/" + name) for name in STYLES], search
