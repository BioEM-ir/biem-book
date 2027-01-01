"""Convert the supplied Lesson 2.6 export into MyST and retain its image and widget records."""
import argparse
import csv
from html import unescape
import json
from pathlib import Path
import re

from import_membranes import PREVIEW


ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "imports" / "lesson-2-6"
TITLE = "Biological interactions with magnetic fields"
STATES = {
    "1": (167, 181), "2": (278, 308), "3": (372, 382), "4": (489, 505),
    "5": (762, 782), "6": (846, 866), "7": (924, 952), "8": (1056, 1070),
    "9": (1214, 1224), "10": (1250, 1270), "11": (1391, 1415), "12": (1503, 1511),
    "13": (1595, 1615), "14": (1845, 1855), "15": (1922, 1936),
    "17-python": (2009, 2011), "17": (2019, 2033), "18": (2051, 2057),
    "exam": (2099, 2115), "homework": (2161, 2163), "progress": (2589, 2711),
    "export-note": (2753, 2757),
}
CAPTIONS = {
    9: "Hemoglobin and its oxygen-binding heme · Chemistry LibreTexts",
    15: "Magnetotactic bacterium and magnetic crystals · Planet-Vie",
    21: "Spin-dependent chemistry in cryptochrome · research illustration",
    386: "Heme iron coordination in hemoglobin · Chemistry LibreTexts",
    591: "HAADF-STEM microscopy of human hepatic ferritin mineral cores",
    674: "Transmission electron micrographs · magnetotactic bacterium and crystals · scales 0.5 µm and 0.2 µm",
    690: "Experimental magnetosome microscopy and schematic · Nanoscale Advances",
    1944: "Transmission electron micrographs of intracellular magnetosome chains",
}
DOI_URLS = {
    "10.1073/pnas.22.4.210": "https://www.pnas.org/doi/10.1073/pnas.22.4.210",
    "10.1002/mrm.23282": "https://onlinelibrary.wiley.com/doi/10.1002/mrm.23282",
    "10.1038/s41598-017-03756-z": "https://www.nature.com/articles/s41598-017-03756-z",
    "10.1146/annurev-biophys-032116-094545": "https://www.annualreviews.org/content/journals/10.1146/annurev-biophys-032116-094545",
    "10.1038/s41586-021-03618-9": "https://www.nature.com/articles/s41586-021-03618-9",
    "10.7554/eLife.17210": "https://elifesciences.org/articles/17210",
    "10.1152/physrev.00032.2025": "https://journals.physiology.org/doi/10.1152/physrev.00032.2025",
}


def convert(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    assert len(lines) == 2807 and TITLE in lines[4]
    article = ['---', f'title: "{TITLE}"', 'tags: [published]', '---', '',
               'bioem26-reader', '', '*برهم‌کنش‌های زیستی با میدان‌های مغناطیسی*', '']
    states = {}
    pictures = []
    milestones = [line for line in lines[2592:2709] if line and not re.fullmatch(r"\d+/\d+", line)]
    assert sum(not line.startswith("####") for line in milestones) == 45
    starts = {start: (key, end) for key, (start, end) in STATES.items()}
    equations = 0
    answers = 0
    line_no = 9
    while line_no <= len(lines):
        line = unescape(lines[line_no - 1]).strip()
        line = re.sub(r"\\\\(?=[()\[\]])", r"\\", line)
        if line_no in starts:
            key, end = starts[line_no]
            states[key] = "\n".join(lines[line_no - 1:end])
            article.extend(["", f"bioem26-widget-{key}", ""])
            line_no = end + 1
            continue
        if line_no == 1964:
            article.extend(["", "bioem26-widget-16", ""])
        if match := PREVIEW.fullmatch(line):
            title, url = match.groups()
            title = title.replace(r"\[", "[").replace(r"\]", "]").strip("\u202a\u202c ")
            pictures.append(dict(line=line_no, title=title, caption=CAPTIONS.get(line_no, title), source=url,
                                 display="reference" if "reCAPTCHA" in title else "inline"))
            line = f"bioem26-preview-{line_no}"
        elif line.startswith(r"\[") and line.endswith(r"\]"):
            equations += 1
            tex = line[2:-2].strip().replace(r"\_", "_").replace(r"\\%", r"\%")
            article.extend(["", "\x60\x60\x60{math}", f":label: magnetic-equation-{equations}", "",
                            tex, "\x60\x60\x60", ""])
            line_no += 1
            continue
        elif heading := re.match(r"^(#+) \*\*(.+)\*\*$", line):
            level, title = heading.groups()
            if section := re.match(r"2\.6\.(\d+) ", title):
                article.append(f"(magnetic-section-{section[1]})=")
            if lab := re.search(r"[Ll]aboratory (\d+) —", title):
                article.append(f"(magnetic-lab-{lab[1]})=")
            if title.endswith("Learning progress checklist"):
                article.append("(magnetic-progress)=")
            if title.startswith("Academic references"):
                article.append("(magnetic-references)=")
            line = "#" * min(6, len(level) + 1) + " " + title
        elif line.startswith("[image](https://www.google.com/s2/favicons?"):
            states[f"citation-marker-{line_no}"] = "\n".join(lines[line_no - 1:line_no + 2])
            line_no += 3
            continue
        elif re.fullmatch(r"\d+", line):
            states[f"gallery-count-{line_no}"] = line
            line_no += 1
            continue
        for doi, url in DOI_URLS.items():
            line = line.replace("https://doi.org/" + doi + "?utm_source=chatgpt.com", url)
        line = re.sub(r"\\\((.+?)\\\)", lambda m: "$" + m[1].replace(r"\_", "_") + "$", line)
        if figure := re.match(r"Figure 2\.6\.(\d+) — ", line):
            article.extend(["", f"bioem26-figure-{figure[1]}", ""])
        if line.endswith(("Reveal solution and marking guidance", "Show solution or research guidance")):
            answers += 1
            line = re.sub(r"(Reveal solution and marking guidance|Show solution or research guidance)$", "", line).rstrip()
            article.extend([line, "", f"bioem26-answer-{answers}", ""])
        else:
            article.append(line)
        line_no += 1
    assert len(pictures) >= 55 and equations >= 20 and answers == 16, (len(pictures), equations, answers)
    MEDIA.mkdir(parents=True, exist_ok=True)
    with (MEDIA / "image-inventory.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=("line", "title", "caption", "source", "display"))
        writer.writeheader()
        writer.writerows(pictures)
    states["milestones"] = milestones
    (MEDIA / "source-states.json").write_text(json.dumps(states, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / "chapters/02-biology/magnetic-field-effects.md").write_text("\n".join(article) + "\n", encoding="utf-8")
    print(f"Imported {len(pictures)} preview positions, {equations} display equations and 45 milestones.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    convert(parser.parse_args().source)
