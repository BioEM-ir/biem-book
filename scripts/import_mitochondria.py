"""Convert the supplied Lesson 2.3 export to MyST and retain its media and widget state."""
import argparse
import csv
import json
from html import unescape
from pathlib import Path
import re

from import_membranes import PREVIEW


ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "imports" / "lesson-2-3"
TITLE = "Mitochondria and cellular energy"
STATES = {
    "check": (260, 268), "1": (319, 337), "2": (435, 453), "3": (511, 513),
    "4": (631, 641), "5": (685, 701), "6": (754, 758), "7": (826, 850),
    "8": (948, 962), "9": (1083, 1093), "10": (1109, 1151), "11": (1321, 1355),
    "12": (1461, 1473), "13": (1485, 1497), "14": (1602, 1648), "15": (1766, 1792),
    "16": (1924, 1928), "17": (2079, 2095), "18": (2149, 2159), "19": (2202, 2244),
    "20": (2306, 2322), "21": (2352, 2354), "plot": (2358, 2360),
    "exam": (2445, 2461), "homework": (2511, 2513), "progress": (3001, 3125),
    "original-publication-note": (3182, 3186),
}
PHOTO_LABELS = {
    9: "Energy use in the brain · Queensland Brain Institute",
    11: "Molecular biomedicine · cellular energy",
    13: "ATP synthase · National Institute of General Medical Sciences",
    603: "Transmission electron micrograph of mitochondrial profiles · Yale School of Medicine",
    609: "Anti-TOMM20 fluorescence micrograph · mitochondria green, actin red, nuclei blue",
    2047: "Fixed-cell TOM20 fluorescence micrograph · Proteintech",
    2055: "Live-cell microscopy resources · Allen Cell Explorer",
}
NON_PHOTOS = {707, 903, 2282}  # browser challenges or product sign-up screens
DOIS = ("386299a0", "s41594-024-01219-4")


def import_lesson(source):
    lines = source.read_text(encoding="utf-8-sig").splitlines()
    assert len(lines) == 3198 and f"Lesson 2.3 — {TITLE}" in lines[4]
    article = ['---', f'title: "{TITLE}"', 'tags: [published]', '---', '',
               'bioem23-reader', '', '*میتوکندری و انرژی سلولی*', '']
    states = {}
    pictures = []
    milestones = [line for line in lines[3004:3123] if line and not re.fullmatch(r"\d+/\d+", line)]
    assert sum(not line.startswith("####") for line in milestones) == 46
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
            if key != "plot":
                article.extend(["", f"bioem23-widget-{key}", ""])
            line_no = end + 1
            continue
        if match := PREVIEW.fullmatch(line):
            title, url = match.groups()
            title = title.replace(r"\[", "[").replace(r"\]", "]").strip("\u202a\u202c ")
            pictures.append(dict(line=line_no, title=title, caption=PHOTO_LABELS.get(line_no, title),
                                 source=url, display="reference" if line_no in NON_PHOTOS else "inline"))
            line = f"bioem23-preview-{line_no}"
        elif line.startswith(r"\[") and line.endswith(r"\]"):
            equations += 1
            tex = line[2:-2].strip().replace(r"\_", "_").replace(r"\\%", r"\%")
            article.extend(["", "\x60\x60\x60{math}", f":label: mito-equation-{equations}", "",
                            tex, "\x60\x60\x60", ""])
            line_no += 1
            continue
        elif heading := re.match(r"^(#+) \*\*(.+)\*\*$", line):
            level, title = heading.groups()
            if section := re.match(r"2\.3\.(\d+) ", title):
                article.append(f"(mitochondria-section-{section[1]})=")
            if lab := re.search(r"(?:[Ll]aboratory) (\d+) —", title):
                article.append(f"(virtual-lab-{lab[1]})=")
            if title.endswith("Learning progress checklist"):
                article.append("(mitochondria-progress)=")
            if title.startswith("Academic references"):
                article.append("(mitochondria-references)=")
            line = "#" * min(6, len(level) + 1) + " " + title
        elif line.startswith("[image](https://www.google.com/s2/favicons?"):
            # These are chat citation decorations. Preserve the source label for audit.
            states[f"citation-marker-{line_no}"] = "\n".join(lines[line_no - 1:line_no + 2])
            line_no += 3
            continue
        elif re.fullmatch(r"\d+", line):
            states[f"gallery-count-{line_no}"] = line
            line_no += 1
            continue
        for doi in DOIS:
            line = line.replace("https://doi.org/10.1038/" + doi + "?utm_source=chatgpt.com",
                                "https://www.nature.com/articles/" + doi)
        line = re.sub(r"\\\((.+?)\\\)", lambda m: "$" + m[1].replace(r"\_", "_") + "$", line)
        if figure := re.match(r"Figure 2\.3\.(\d+) — ", line):
            article.extend(["", f"bioem23-figure-{figure[1]}", ""])
        if line.endswith(("Reveal solution and marking guidance", "Show solution or research guidance")):
            answers += 1
            line = re.sub(r"(Reveal solution and marking guidance|Show solution or research guidance)$", "", line).rstrip()
            article.extend([line, "", f"bioem23-answer-{answers}", ""])
        else:
            article.append(line)
        line_no += 1

    assert len(pictures) >= 70 and equations >= 20 and answers == 18, (len(pictures), equations, answers)
    MEDIA.mkdir(parents=True, exist_ok=True)
    with (MEDIA / "image-inventory.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=("line", "title", "caption", "source", "display"))
        writer.writeheader()
        writer.writerows(pictures)
    states["milestones"] = milestones
    (MEDIA / "source-states.json").write_text(json.dumps(states, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / "chapters/02-biology/mitochondria.md").write_text("\n".join(article) + "\n", encoding="utf-8")
    print(f"Imported {len(pictures)} preview positions, {equations} display equations and 46 milestones.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    import_lesson(parser.parse_args().source)
