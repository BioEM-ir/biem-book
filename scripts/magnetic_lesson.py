"""Assemble the bilingual Lesson 2.6 reading and downloadable interactive edition."""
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


MAGNETIC_ROUTE = "chapters/biology/magnetic-field-effects/"
NAME = "lesson-2-6"
STYLES = ("katex/katex.min.css", "molecular-lesson.css", "membranes-lesson.css", "magnetic-lesson.css")
LABS_FA = (
    "پذیرفتاری و مغناطش", "مغناطیس هسته‌ای آب", "ساختار هموگلوبین", "پذیرفتاری خون",
    "زنجیرهٔ مگنتوزوم", "چرخش باکتری", "انرژی مغناطیسی و گرمایی", "تقارن پاسخ حسی",
    "سازوکار جفت رادیکال", "بازده واکنش اسپینی", "ولتاژ حرکتی در رگ", "سازوکار دهلیزی",
    "میدان متغیر و میدان القایی", "بررسی شواهد", "ساختارهای مولکولی", "میکروسکوپی باکتری",
    "توزیع جهت‌گیری", "محاسبهٔ پذیرفتاری خون",
)
DIAGRAMS = {
    1: ("Electronic responses in biomolecules", "Nuclear spin populations", "Mineral ordering", "Sensory and physiological transduction"),
    2: ("Paired electron spin states", "Unpaired electron contribution", "Orbital response and interactions"),
    4: ("Neural activity", "Hemodynamic changes", "Deoxyhemoglobin and local field variation", "BOLD signal"),
    6: ("Compensated contributions · small net moment", "Unequal opposing contributions · finite net moment"),
    9: ("Magnetosome chain couples to field", "Bacterium reorients", "Flagella power swimming"),
    10: ("Magnetic stimulus", "Primary detector", "Biochemical or mechanical coupling", "Sensory response"),
    11: ("Photoexcited flavin", "Electron transfer", "Spin-correlated radical pair", "Competing products"),
    13: ("Electronic and nuclear magnetism", "Ordered biological minerals", "Magnetically sensitive reactions",
         "Motional and induced electrical effects", "Endogenous biomagnetic fields"),
}
NOTES = {
    "1": "Linear, isotropic teaching model with H ≈ B/μ₀. Water uses −9.05 ppm SI. The other susceptibility settings are illustrative.",
    "2": "Equilibrium spin-½ approximation for water at 1000 kg/m³ in a 1 L specimen. The calculation uses water protons.",
    "3": "Conceptual four-site schematic. Use the experimental views below for molecular geometry.",
    "4": "Change relative to fully oxygenated blood at the same hematocrit. The model uses Δχdo = 3.4 ppm SI.",
    "5": "Spherical crystals with magnetization 4.8 × 10⁵ A/m. The alignment factor summarizes departures from parallel moments.",
    "6": "Fixed dipole at 298 K. The energy ratio is an orientational scale. The model omits drag and active swimming.",
    "7": "Compare fixed-moment energies in units of kBT. The dashed guide marks mB = kBT.",
    "8": "Cosine and its square illustrate odd and even symmetry under a full reversal of the field vector.",
    "10": "Ideal two-state mixing with spin-independent exponential termination. The effective frequency describes the model's mixing.",
    "11": "Ideal uniform, open-circuit model. E = |v × B|. Voltage is measured across the transverse separation.",
    "13": "Ideal spatially uniform axial field and circular symmetry. A static field gives zero temporal induction.",
    "16": "The trajectory control illustrates a U-turn. Use the experimental footage for actual observations.",
    "17": "Equilibrium distribution of freely rotating noninteracting dipoles. Compare with the dashed zero-field distribution.",
    "18": "Representative SI difference of 3.4 ppm per fully deoxygenated red-cell volume fraction. The inverse exercise assumes known hematocrit.",
}


def embed_structures(soup, reader, entries):
    for entry in entries:
        pdb = entry["id"]
        links = reader.select(f'a[href^="https://www.rcsb.org/3d-view/{pdb}"]')
        if not links:
            raise ValueError(f"No placement for PDB {pdb}")
        for i, link in enumerate(links):
            attrs = {"class": "membrane-embedded-structure"}
            if i == len(links) - 1:
                attrs["id"] = f"magnetic-pdb-{pdb}"
            figure = make_node(soup, "figure", **attrs)
            figure.append(make_node(soup, "div", **{"data-mag-structure": pdb}))
            caption = make_node(soup, "figcaption")
            caption.extend([
                make_node(soup, "strong", f"{entry['label']} · {pdb}"),
                make_node(soup, "span", "Drag or use the angle and zoom controls. Carbon-alpha traces and selected cofactors from the deposited biological assembly (PDB, CC0)."),
                make_node(soup, "a", "RCSB structure record", href=f"https://www.rcsb.org/structure/{pdb}"),
            ])
            if pdb == "9BPJ":
                caption.append(make_node(soup, "a", "Experimental mineral density map", href="https://www.ebi.ac.uk/emdb/EMD-44779"))
            figure.append(caption)
            link.find_parent("p").insert_after(figure)
            link.string = "Full RCSB viewer"


def embed_microscopy(soup, reader, media):
    launch = reader.select_one('a[href^="https://pmc.ncbi.nlm.nih.gov/articles/PMC12414722/"]')
    if not launch:
        raise ValueError("Missing microscopy article")
    placement = launch.find_parent("p")
    for item in media:
        figure = make_node(soup, "figure", lang="en", dir="ltr", **{"class": "membrane-simulation magnetic-video"})
        screen = make_node(soup, "div", **{"class": "membrane-simulation-screen"})
        screen.append(make_node(soup, "video", src=item["src"], controls="", preload="none",
                                playsinline="", **{"aria-label": item["title"]}))
        caption = make_node(soup, "figcaption")
        caption.extend([make_node(soup, "strong", item["title"]),
                        make_node(soup, "span", item["context"]),
                        make_node(soup, "a", item["credit"], href=item["source"])])
        figure.extend([screen, caption])
        placement.insert_after(figure)
        placement = figure


def install_magnetic_lesson(page, root, static, url, english_article=None):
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
    media = json.loads(read("microscopy.json"))
    catalog = load_persian_catalog(source)
    captions = {line: [row["caption"], translated(row["caption"], catalog)]
                for line, row in previews.items() if row["display"] == "inline"}

    soup = BeautifulSoup('<div class="membrane-lesson molecular-lesson magnetic-lesson"></div>', "html.parser")
    reader = soup.div
    reader["dir"] = local("ltr", "rtl")
    reader.append(BeautifulSoup(str(page["html"]), "html.parser"))
    if fa:
        original = make_node(soup, "article", lang="en", dir="ltr")
        original.append(BeautifulSoup(str(english_article["html"]), "html.parser"))
        original.find("p", string="bioem26-reader").decompose()
        reader.find("p", string="bioem26-full-lesson").replace_with(original)
        page["outline"].extend(english_article["outline"])

    lab_ids = {f"magnetic-lab-{i}": f"virtual-lab-{i}" for i in range(1, 19)}
    for number, persian in enumerate(LABS_FA, 1):
        heading = reader.find(id=f"magnetic-lab-{number}")
        if heading is None:
            raise ValueError(f"Laboratory heading {number} is missing")
        heading["id"] = f"virtual-lab-{number}"
        heading["tabindex"] = "-1"
        if fa:
            heading["data-lab-label"] = persian
    for anchor in reader.select('a[href^="#magnetic-lab-"]'):
        fragment = anchor["href"].removeprefix("#")
        if fragment in lab_ids:
            anchor["href"] = "#" + lab_ids[fragment]
    page["outline"] = [(lab_ids.get(anchor, anchor), label, level) for anchor, label, level in page["outline"]]

    hero = make_node(soup, "header", **{"class": "hero membrane-intro"})
    tools = make_node(soup, "div", **{"class": "hero-tools"})
    tools.extend([
        make_node(soup, "a", local("Virtual laboratories", "آزمایشگاه‌های مجازی"), href="#virtual-lab-1"),
        make_node(soup, "a", local("Study progress", "پیشرفت یادگیری"), href="#magnetic-progress"),
        make_node(soup, "a", local("Download HTML", "دریافت HTML"), href=prefix + f"{NAME}-{lang}.html",
                  id="download-lesson", download=f"{NAME}-{lang}.html"),
    ])
    hero.append(tools)
    reader.find("p", string="bioem26-reader").replace_with(hero)

    found = []
    figures = []
    widgets = []
    answers = []
    for node in list(reader.find_all("p")):
        if not (match := re.fullmatch(r"bioem26-(preview|widget|figure|answer)-([\w-]+)", node.get_text(strip=True))):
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
                              loading="eager" if len(found) < 3 else "lazy", referrerpolicy="no-referrer")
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
            if len(found) < 3:
                for _ in range(2):
                    description = figure.find_next_sibling("p")
                    if description and "bioem26-" not in description.get_text(strip=True):
                        caption.append(description.extract())
                previous = reader.select_one(f'[data-image-line="{found[-1]}"]') if found else hero
                previous.insert_after(figure.extract())
            found.append(key)
        elif category == "widget":
            if key in states:
                snapshot = make_node(soup, "details", **{"class": "source-reference membrane-snapshot", "dir": "ltr", "lang": "en"})
                title = (local("Pre-publication note in the export", "یادداشت پیش از انتشار") if key == "export-note" else
                         local("Visible state in the supplied export", "وضعیت نمایان در متن منبع"))
                snapshot.extend([make_node(soup, "summary", title), make_node(soup, "pre", unescape(states[key]))])
                node.replace_with(snapshot)
            else:
                snapshot = node
            if key == "export-note":
                continue
            if key == "17-python":
                content = make_node(soup, "div", **{"class": "membrane-actions"})
            else:
                content = make_node(soup, "div", **{"class": "membrane-activity", "data-magnetic-lab": key,
                                                  "dir": local("ltr", "rtl"), "lang": lang})
                widgets.append(key)
            if key in NOTES:
                note = translated(NOTES[key], catalog) if fa else NOTES[key]
                content.append(make_node(soup, "p", note, **{"class": "membrane-note", "lang": lang,
                                                              "dir": local("ltr", "rtl")}))
            if key == "exam":
                content.append(make_node(soup, "p", local(
                    "The export showed question 1. Questions 2–20 were written from the lesson.",
                    "متن اولیه پرسش نخست را داشت. پرسش‌های ۲ تا ۲۰ از محتوای درس نوشته شدند."),
                    **{"class": "membrane-note"}))
            if key in {"17-python", "18"}:
                script = "magnetic_orientation.py" if key == "17-python" else "blood_susceptibility.py"
                content.append(make_node(soup, "a", local("Download tested Python program", "دریافت برنامهٔ آزمودهٔ پایتون"),
                                         href=WAVE_ASSET_TOKEN + script, download=script))
                code = make_node(soup, "details", **{"class": "membrane-snapshot", "dir": "ltr", "lang": "en"})
                code.extend([make_node(soup, "summary", local("Read Python code", "نمایش کد پایتون")),
                             make_node(soup, "pre", read(script))])
                content.append(code)
            if snapshot is node:
                node.replace_with(content)
            else:
                snapshot.insert_before(content)
        elif category == "figure":
            index = int(key)
            caption = node.find_next_sibling("p")
            if caption is None or not caption.get_text(strip=True).startswith(f"Figure 2.6.{key} "):
                raise ValueError(f"Missing caption for Figure 2.6.{key}")
            if index not in DIAGRAMS and index != 12:
                caption["id"] = f"magnetic-figure-{key}"
                caption["class"] = ["membrane-caption"]
                node.decompose()
            else:
                figure = make_node(soup, "figure", id=f"magnetic-figure-{key}", **{"class": "membrane-original"})
                if index == 12:
                    figure.append(make_node(soup, "div", **{"data-mag-figure": key}))
                else:
                    diagram = make_node(soup, "ol", **{"class": "magnetic-diagram", "aria-label": "Teaching schematic"})
                    for item in DIAGRAMS[index]:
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
                answer.insert_after(make_node(soup, "div", **{"data-mag-homework": str(index - 6),
                                                           "dir": local("ltr", "rtl"), "lang": lang}))
            answers.append(index)
    assert found == list(captions) and figures == list(range(1, 14)) and answers == list(range(1, 17))
    assert {str(i) for i in range(1, 19)} <= set(widgets)
    embed_structures(soup, reader, data["structures"])
    embed_microscopy(soup, reader, media)
    for anchor in reader.select('a[href^="https://"]'):
        anchor.attrs.update(target="_blank", rel="noopener noreferrer")
    for row in reader.select("tr"):
        first = row.find("td")
        if first and (match := re.fullmatch(r"2\.6\.(\d+)", first.get_text(strip=True))):
            label = first.get_text(strip=True)
            first.clear()
            first.append(make_node(soup, "a", label, href="#magnetic-section-" + match[1]))

    if fa:
        localize_reader(soup, reader, page, catalog)
        for field in ("questions", "cases", "milestones"):
            data[field] = translated_data(data[field], catalog)
        data["ui"] = json.loads(read("ui-fa.json"))
    search = " ".join(reader.stripped_strings)
    payload = make_node(soup, "script", type="application/json", id="magnetic-data")
    payload.string = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    reader.append(payload)
    module = read("lesson.mjs")
    gallery = gallery_script(static, captions)
    if not (dest / "lesson.mjs").exists():
        for name in ("models.mjs", "study.mjs", "magnetic_orientation.py", "blood_susceptibility.py", "image-inventory.csv"):
            shutil.copyfile(source / name, dest / name)
        shutil.copyfile(static / "mark.svg", dest / "citation.svg")
        (dest / "lesson.mjs").write_text(module + gallery, encoding="utf-8")
    helpers = "\n".join(re.sub(r"\nexport \{[^}]+\};\s*$", "", read(name)) for name in ("models.mjs", "study.mjs"))
    runtime = helpers + "\n" + re.sub(r"^import \{[^}]+\} from \"./[^\"\n]+\";\n", "", module, flags=re.MULTILINE) + gallery
    styles = "\n".join(_inline_styles(static / name) for name in ("site.css", *STYLES))
    offline = _offline_wave(str(reader), lang, page["title"], dest, styles,
                            runtime.replace("</script", r"<\/script"), include_title=True)
    (dest / f"{NAME}-{lang}.html").write_text(offline, encoding="utf-8")
    page.update(html=Markup(str(reader).replace(WAVE_ASSET_TOKEN, prefix)),
                asset_credit=prefix + "image-inventory.csv", scripts=[(prefix + "lesson.mjs", True)])
    return [url("_bioem/" + name) for name in STYLES], search
