"""Assemble the MyST lesson, bilingual study tools and downloadable reader."""
import csv
import json
import re
import shutil

from bs4 import BeautifulSoup
from markupsafe import Markup

from persian_reading import load_persian_catalog, localize_reader, translated
from published_lesson import WAVE_ASSET_TOKEN, _inline_styles, _offline_wave


MEMBRANES_ROUTE = "chapters/biology/membranes-pumps-channels/"
NAME = "lesson-2-4"


def make_node(soup, tag, content=None, **attrs):
    result = soup.new_tag(tag, attrs=attrs)
    if content is not None:
        result.string = content
    return result


def embed_structures(soup, reader, entries, lang):
    """Keep the PDB evidence beside the corresponding discussion."""
    for entry in entries:
        pdb = entry["id"]
        launch = reader.select_one(f'a[href^="https://www.rcsb.org/3d-view/{pdb}"]')
        if launch is None:
            raise ValueError(f"Missing structure placement for {pdb}")
        paragraph = launch.find_parent("p")
        model = make_node(soup, "figure", lang=lang, dir="rtl" if lang == "fa" else "ltr",
                          **{"class": "membrane-embedded-structure"})
        model.append(make_node(soup, "div", **{"data-membrane-structure": pdb}))
        caption = make_node(soup, "figcaption")
        title = entry["fa"] if lang == "fa" else entry["label"]
        caption.append(make_node(soup, "strong", f"{title} · {pdb}"))
        caption.append(make_node(soup, "span", (
            "برای چرخاندن مدل، آن را بکشید یا از لغزنده‌ها استفاده کنید. مختصات کربن آلفا از آرشیو PDB (CC0) است."
            if lang == "fa" else
            "Drag to rotate, or use the angle sliders. Deposited carbon-alpha coordinates from the PDB archive (CC0)."
        )))
        caption.append(make_node(soup, "a", "رکورد ساختار در RCSB" if lang == "fa" else "RCSB structure record",
                                 href=f"https://www.rcsb.org/structure/{pdb}"))
        model.append(caption)
        if paragraph.find("a", href=re.compile(r"https://www\.rcsb\.org/structure/")):
            paragraph.replace_with(model)
        else:
            launch.replace_with(launch.get_text(strip=True))
            paragraph.insert_after(model)


def embed_simulations(soup, reader, lang):
    simulations = (
        ("membrane-transport", "Membrane Transport", "انتقال از غشا", "en", 2,
         "https://media.hhmi.org/biointeractive/simulations/membrane-transport.html"),
        ("neuron", "Neuron", "نورون", lang, 14,
         "https://phet.colorado.edu/sims/html/neuron/"),
    )
    fa = lang == "fa"
    for slug, en_title, fa_title, simulation_lang, lab, original in simulations:
        launch = reader.select_one(f'a[href^="{original}"]')
        if launch is None:
            raise ValueError(f"Missing simulation placement for {slug}")
        source = f"https://phet.colorado.edu/sims/html/{slug}/latest/{slug}_{simulation_lang}.html"
        title = fa_title if fa else en_title
        figure = make_node(soup, "figure", lang=lang, dir="rtl" if fa else "ltr",
                           **{"class": "membrane-simulation", "data-membrane-simulation": slug})
        screen = make_node(soup, "div", **{"class": "membrane-simulation-screen"})
        screen.append(make_node(soup, "iframe", src=source, title=title, lang=simulation_lang,
                                width="800", height="600", loading="lazy", allowfullscreen="",
                                referrerpolicy="no-referrer"))
        caption = make_node(soup, "figcaption")
        caption.append(make_node(soup, "strong", title))
        credit = make_node(soup, "span", lang="en", dir="ltr", **{"class": "membrane-simulation-credit"})
        credit.append("Simulation by PhET Interactive Simulations, University of Colorado Boulder, licensed under CC BY-NC 4.0 (")
        credit.append(make_node(soup, "a", "https://phet.colorado.edu", href="https://phet.colorado.edu/"))
        credit.append(").")
        caption.append(credit)
        if slug == "membrane-transport":
            caption.append(make_node(soup, "a", "راهنمای فعالیت HHMI BioInteractive" if fa else "HHMI BioInteractive activity guide",
                                     href="https://www.biointeractive.org/classroom-resources/membrane-transport"))
        caption.append(make_node(soup, "a", (f"برای استفادهٔ آفلاین، آزمایشگاه {lab}" if fa else f"Offline alternative in Lab {lab}"),
                                 href=f"#virtual-lab-{lab}"))
        figure.extend([screen, caption])
        launch.find_parent("p").replace_with(figure)


def install_membranes_lesson(page, root, static, url, english_article=None):
    lang = page["lang"]
    fa = lang == "fa"
    source = root / "imports" / NAME
    dest = static / NAME
    prefix = url(f"_bioem/{NAME}/")
    dest.mkdir(exist_ok=True)

    def read(name):
        return (source / name).read_text(encoding="utf-8")

    def local(en, fa_text):
        return fa_text if fa else en

    with (source / "image-inventory.csv").open(encoding="utf-8", newline="") as file:
        previews = {row["line"]: row for row in csv.DictReader(file)}
    states = json.loads(read("source-states.json"))
    data = json.loads(read("activities.json"))
    guidance = json.loads(read("guidance.json"))
    data["milestones"] = states["milestones"]
    data["structures"] = json.loads(read("structures.json"))
    catalog = load_persian_catalog(source)
    captions = {line: [row["caption"], translated(row["caption"], catalog)] for line, row in previews.items()}
    for line, caption in data.get("imageLabelsFa", {}).items():
        captions[line][1] = caption
    assert len(data["milestones"]) == len(data["milestonesFa"]) == 48
    assert len(data["questions"]) == 20
    assert len(data["labLabels"]) == 19

    soup = BeautifulSoup('<div class="membrane-lesson molecular-lesson" dir="ltr"></div>', "html.parser")
    reader = soup.div
    reader["dir"] = local("ltr", "rtl")
    reader.append(BeautifulSoup(str(page["html"]), "html.parser"))
    if fa:
        # Keep the MyST structure shared and localize the assembled Persian reading.
        guide_anchors = {}
        for heading in reader.find_all(["h2", "h3"], id=True):
            anchor = heading["id"]
            guide_anchors[anchor] = f"membrane-guide-{len(guide_anchors) + 1}"
            heading["id"] = guide_anchors[anchor]
        for link in reader.select('a[href^="#"]'):
            anchor = link["href"][1:]
            if anchor in guide_anchors:
                link["href"] = "#" + guide_anchors[anchor]
        page["outline"] = [(guide_anchors.get(anchor, anchor), label, level)
                           for anchor, label, level in page["outline"]]
        original = make_node(soup, "article", lang="en", dir="ltr")
        original.append(BeautifulSoup(str(english_article["html"]), "html.parser"))
        for duplicate in original.find_all("p", string="bioem24-reader"):
            duplicate.decompose()
        reader.find("p", string="bioem24-full-lesson").replace_with(original)
        page["outline"].extend(english_article["outline"])

    lab_index = {str(i + 1): labels[int(fa)] for i, labels in enumerate(data["labLabels"])}
    lab_ids = {f"membrane-lab-{i}": f"virtual-lab-{i}" for i in lab_index}
    for heading in reader.find_all(id=True):
        target = lab_ids.get(heading["id"])
        if target:
            heading["id"] = target
            heading["tabindex"] = "-1"
            heading["data-lab-label"] = lab_index[target.rsplit("-", 1)[1]]
    for anchor in reader.select('a[href^="#membrane-lab-"]'):
        fragment = anchor["href"].removeprefix("#")
        if fragment in lab_ids:
            anchor["href"] = "#" + lab_ids[fragment]
    page["outline"] = [(lab_ids.get(anchor, anchor), label, level) for anchor, label, level in page["outline"]]

    hero = make_node(soup, "header", **{"class": "hero membrane-intro"})
    tools = make_node(soup, "div", **{"class": "hero-tools"})
    tools.append(make_node(soup, "a", local("Virtual laboratories", "آزمایشگاه‌های مجازی"), href="#virtual-lab-1"))
    tools.append(make_node(soup, "a", local("Study progress", "پیشرفت یادگیری"), href="#membrane-progress"))
    tools.append(make_node(soup, "a", local("Download HTML", "دریافت HTML"),
                           href=prefix + f"{NAME}-{lang}.html", id="download-lesson",
                           download=f"{NAME}-{lang}.html"))
    hero.append(tools)
    reader.find("p", string="bioem24-reader").replace_with(hero)

    found = []
    answers = 0
    figures = []
    widgets = []
    for node in list(reader.find_all("p")):
        key = node.get_text(strip=True)
        if key.startswith("bioem24-preview-"):
            line = key.removeprefix("bioem24-preview-")
            attribute = previews[line]
            title = captions[line][int(fa)]
            figure = make_node(soup, "figure", **{"data-image-line": line, "class": "linked-figure",
                                                 "id": f"picture-{line}"})
            opener = make_node(soup, "a", href=attribute["source"], target="_blank", rel="noopener noreferrer",
                               **{"class": "preview-button", "data-image-trigger": ""})
            image = make_node(soup, "img", src=attribute["source"], alt=title, decoding="async",
                              loading="lazy" if found else "eager", referrerpolicy="no-referrer")
            if not found:
                image["fetchpriority"] = "high"
            opener.append(image)
            credit = make_node(soup, "details", **{"class": "source-reference"})
            credit.append(make_node(soup, "summary", local("Source", "منبع")))
            credit.append(make_node(soup, "strong", attribute["title"]))
            credit.append(make_node(soup, "a", local("Original image", "تصویر اصلی"),
                                    href=attribute["source"], target="_blank", rel="noopener noreferrer"))
            caption = make_node(soup, "figcaption")
            caption.extend([make_node(soup, "span", title, **{"class": "preview-title"}), credit])
            figure.extend([opener, caption])
            node.replace_with(figure)
            if fa and len(found) < 3:
                # Surface the original cover previews before the Persian guide.
                previous = reader.select_one(f'[data-image-line="{found[-1]}"]') if found else hero
                previous.insert_after(figure.extract())
            found.append(line)
        elif key.startswith("bioem24-widget-"):
            slot = key.removeprefix("bioem24-widget-")
            content = make_node(soup, "div", **{"class": "membrane-activity", "data-membrane-lab": slot,
                                               "dir": local("ltr", "rtl"), "lang": lang})
            limit = {
                "2": ("Ideal dilute solution at 310 K. ΔG gives direction for an open pathway, not rate.",
                      "محلول رقیق ایده‌آل در ۳۱۰ کلوین. ΔG جهت حرکت را برای مسیر باز می‌دهد."),
                "8": ("Relative permeabilities are dimensionless. Temperature is fixed at 310 K.",
                      "تراوایی نسبی بی‌بعد و دما ۳۱۰ کلوین است."),
                "16": ("Synthetic two-state Markov trace sampled every 1 ms. Noise and filtering are omitted.",
                       "ردّ ساختگی مارکوف دوحالته با فاصلهٔ نمونه‌برداری ۱ میلی‌ثانیه. نویز و پالایش لحاظ نشده‌اند."),
                "exam": ("The export contained the first question. Questions 2–20 were rebuilt from the lesson.",
                         "نسخهٔ اولیه فقط پرسش نخست را داشت. پرسش‌های ۲ تا ۲۰ از محتوای درس بازسازی شده‌اند."),
            }.get(slot)
            if limit:
                content.append(make_node(soup, "p", local(*limit), **{"class": "membrane-note"}))
            snapshot = make_node(soup, "details", **{"class": "source-reference membrane-snapshot", "dir": "ltr", "lang": "en"})
            snapshot.append(make_node(soup, "summary", local("Visible state in the supplied export", "وضعیت نمایان در متن منبع")))
            snapshot.append(make_node(soup, "pre", states[slot]))
            node.replace_with(snapshot)
            if slot != "old-status":
                snapshot.insert_before(content)
                widgets.append(slot)
            if slot == "18":
                script_url = WAVE_ASSET_TOKEN + "passive_membrane.py"
                download = make_node(soup, "p", **{"class": "membrane-actions"})
                download.append(make_node(soup, "a", local("Download tested Python program", "دریافت برنامهٔ آزمودهٔ پایتون"),
                                          href=script_url, download="passive_membrane.py"))
                content.append(download)
        elif key.startswith("bioem24-figure-"):
            i = int(key.removeprefix("bioem24-figure-"))
            caption = node.find_next_sibling("p")
            if caption is None or not caption.get_text(strip=True).startswith(f"Figure 2.4.{i} "):
                raise ValueError(f"Missing caption for Figure 2.4.{i}")
            caption["id"] = f"membrane-figure-{i}"
            if i in {1, 3, 6, 7, 8, 9, 11, 12}:
                figure = make_node(soup, "figure", **{"class": "membrane-original", "id": caption["id"]})
                del caption["id"]
                drawing = make_node(soup, "div", **{"data-membrane-figure": str(i),
                                                   "aria-label": f"Figure 2.4.{i}"})
                caption.name = "figcaption"
                figure.extend([drawing, caption.extract()])
                node.replace_with(figure)
                if i == 11:
                    figure.append(make_node(soup, "p", local(
                        "The caption describes the supplied export. The restored Python program was execution-tested.",
                        "عنوان شکل از متن اولیه است. اجرای برنامهٔ بازسازی‌شدهٔ پایتون آزموده شد."),
                        **{"class": "membrane-note"}))
            else:
                caption["class"] = ["membrane-caption"]
                node.decompose()
            figures.append(i)
        elif key == "bioem24-answer":
            answer = make_node(soup, "details", **{"class": "membrane-guidance"})
            answer.append(make_node(soup, "summary", local("Show solution or research guidance", "نمایش راهنمای پاسخ")))
            answer.append(make_node(soup, "p", guidance[answers], lang="en", dir="ltr"))
            node.replace_with(answer)
            if answers >= 6:
                mounted = make_node(soup, "div", **{"data-homework": str(answers - 5), "lang": lang, "dir": local("ltr", "rtl")})
                answer.insert_after(mounted)
            answers += 1
    assert found == list(previews) and figures == list(range(1, 13)) and answers == 16
    assert {str(i) for i in range(1, 20)} <= set(widgets)
    assert len(lab_ids) == len(reader.select('[id^="virtual-lab-"]'))

    embed_structures(soup, reader, data["structures"], lang)
    embed_simulations(soup, reader, lang)
    for favicon in reader.select('p > a[href^="https://www.google.com/s2/favicons?"]'):
        paragraph = favicon.parent
        if paragraph.get_text(strip=True) == favicon.get_text(strip=True):
            marker = paragraph.find_next_sibling()
            if marker and marker.name == "p" and re.fullmatch(
                    r"(?:OpenStax|[a-z0-9.-]+\.[a-z]{2,})(?:\+\d+)?", marker.get_text(strip=True)):
                marker.decompose()
            paragraph.decompose()

    for anchor in reader.select("a[href]"):
        if anchor["href"].startswith("https://"):
            anchor.attrs.update(target="_blank", rel="noopener noreferrer")
    for row in reader.select("tr"):
        first = row.find("td")
        if first and (match := re.fullmatch(r"2\.4\.(\d+)", first.get_text(strip=True))):
            label = first.get_text(strip=True)
            first.clear()
            first.append(make_node(soup, "a", label, href="#membrane-s" + match[1]))
    if fa:
        localize_reader(soup, reader, page, catalog)
        data["ui"] = json.loads(read("ui-fa.json"))
    payload = make_node(soup, "script", type="application/json", id="membrane-data")
    payload.string = json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")
    reader.append(payload)
    css_paths = [static / name for name in ("katex/katex.min.css", "site.css", "molecular-lesson.css", "membranes-lesson.css")]
    styles = "\n".join(_inline_styles(path) for path in css_paths)
    module = read("lesson.mjs")
    models = re.sub(r"\nexport \{[^}]+\};\s*$", "", read("models.mjs"))
    script = gallery_script(static, captions)
    if not (dest / "lesson.mjs").exists():
        for name in ("models.mjs", "passive_membrane.py", "image-inventory.csv"):
            shutil.copyfile(source / name, dest / name)
        shutil.copyfile(static / "mark.svg", dest / "citation.svg")
        (dest / "lesson.mjs").write_text(module + script, encoding="utf-8")
    runtime = models + "\n" + re.sub(r"^import \{[^}]+\} from \"./models\.mjs\";", "", module) + script
    search = " ".join(reader.stripped_strings)
    offline = _offline_wave(str(reader), lang, page["title"], dest, styles,
                            runtime.replace("</script", r"<\/script"), include_title=True)
    (dest / f"{NAME}-{lang}.html").write_text(offline, encoding="utf-8")
    page.update(html=Markup(str(reader).replace(WAVE_ASSET_TOKEN, prefix)),
                asset_credit=prefix + "image-inventory.csv",
                scripts=[(prefix + "lesson.mjs", True)])
    return [url("_bioem/" + name) for name in ("katex/katex.min.css", "molecular-lesson.css", "membranes-lesson.css")], search


def gallery_script(static, captions):
    code = (static / "molecular-gallery.js").read_text(encoding="utf-8")
    return ("\n;(" + code + ")(" + json.dumps(captions, ensure_ascii=False).replace("<", r"\u003c")
            + ", document.querySelector('.membrane-lesson'));\n")
