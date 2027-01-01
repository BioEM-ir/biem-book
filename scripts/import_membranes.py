"""Convert the shared Lesson 2.4 text export into a MyST article and source inventory."""
import argparse
import csv
import json
import re
from html import unescape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DESTINATION = ROOT / "imports" / "lesson-2-4"
PREVIEW = re.compile(r"^\[(.+)\]\((https://images\.openai\.com/[^)]+)\)$")
# These ranges contain flattened widget output. Each row becomes a live control
# followed by a disclosure holding the visible values from the teaching export.
WIDGETS = {
    "1": (158, 168), "ion-concentrations": (257, 261), "2": (356, 384),
    "3": (440, 448), "4": (652, 678), "5": (710, 734), "6": (802, 812),
    "7": (952, 970), "8": (1045, 1067), "9": (1186, 1214),
    "10": (1287, 1315), "11": (1377, 1401), "12": (1425, 1457),
    "13": (1535, 1555), "14": (1587, 1601), "15": (1657, 1677),
    "16": (1825, 1861), "17": (1898, 1902), "18": (1922, 1924),
    "19": (1948, 1960), "exam": (2135, 2151), "checklist": (2604, 2716),
    "old-status": (2762, 2766),
}
ARTICLE = ROOT / "chapters" / "02-biology" / "membranes-pumps-channels.md"
DOI_TARGETS = {
    "10.1126/science.280.5360.69": "https://www.science.org/doi/10.1126/science.280.5360.69",
    "10.1038/nature06265": "https://www.nature.com/articles/nature06265",
    "10.1038/260799a0": "https://www.nature.com/articles/260799a0",
    "10.1085/jgp.27.1.37": "https://pmc.ncbi.nlm.nih.gov/articles/PMC2142582/",
    "10.1146/annurev-biophys-052118-115451": "https://www.annualreviews.org/content/journals/10.1146/annurev-biophys-052118-115451",
}
PREVIEW_TITLES = {
    9: "Active and passive membrane transport", 11: "Voltage-gated ion channel · Keio Research Highlights",
    13: "Patch-clamp electrophysiology · Charles River", 120: "Molecular view of a biological membrane",
    126: "Freeze-fracture electron micrograph · 0.25 µm scale · JoVE",
    426: "Molecular structure of the KcsA potassium channel", 428: "KcsA pore and conductance",
    532: "KcsA potassium channel · PDB 1BL8", 542: "Voltage-gated potassium channel chimera · PDB 2R9R",
    552: "Human Nav1.4 and β1 · PDB 6AGF", 562: "Mechanosensitive Piezo1 · PDB 6B3R",
    624: "Bovine sodium–potassium pump · PDB 4XE5",
    1747: "Historical single-channel electrophysiology · Journal of Membrane Biology",
    1753: "Historical patch-clamp material · Journal of Membrane Biology",
}


def convert(path):
    raw = path.read_text(encoding="utf-8-sig")
    assert raw.startswith("# **Chapter 2") and "Lesson 2.4 — Biological membranes" in raw
    lines = raw.splitlines()
    previews = []
    snapshots = {}
    starts = {start: (key, end) for key, (start, end) in WIDGETS.items()}
    article = ['---', 'title: "Biological membranes, ion pumps and ion channels"',
               'tags: [published]', '---', '', 'bioem24-reader', '', '*غشاهای زیستی، پمپ‌های یونی و کانال‌های یونی*', '']
    index = 8
    equation = 0
    while index < len(lines):
        line_no = index + 1
        line = unescape(lines[index]).rstrip()
        line = re.sub(r"\\\\(?=[()\[\]])", r"\\", line)
        if line_no in starts:
            key, end = starts[line_no]
            snapshots[key] = "\n".join(lines[index:end])
            article.extend(["", f"bioem24-widget-{key}", ""])
            index = end
            continue
        if match := PREVIEW.fullmatch(line):
            title, url = match.groups()
            title = title.replace(r"\[", "[").replace(r"\]", "]").strip("\u202a\u202c ")
            previews.append({"line": line_no, "title": title,
                             "caption": PREVIEW_TITLES.get(line_no, title), "source": url})
            line = f"bioem24-preview-{line_no}"
        elif line.startswith(r"\[") and line.endswith(r"\]"):
            equation += 1
            tex = line[2:-2].strip().replace(r"\_", "_").replace(r"\\%", r"\%")
            label = f"membrane-equation-{equation}"
            article.extend(["", f"\x60\x60\x60{{math}}", f":label: {label}", "", tex, "\x60\x60\x60", ""])
            index += 1
            continue
        elif heading := re.match(r"^(#+) \*\*(.+)\*\*$", line):
            level, title = heading.groups()
            if section := re.match(r"2\.4\.(\d+) ", title):
                article.append(f"(membrane-s{section[1]})=")
            if lab := re.search(r"(?:Virtual laboratory|Laboratory) (\d+) —", title):
                article.append(f"(membrane-lab-{lab[1]})=")
            if title == "Learning progress checklist":
                article.append("(membrane-progress)=")
            if title == "Academic references":
                article.append("(membrane-reading)=")
            line = "#" * min(6, len(level) + 1) + " " + title
        elif re.fullmatch(r"\d+", line):
            # Preserve the source's gallery counts and teaching metadata in the inventory.
            snapshots[f"line-{line_no}"] = line
            index += 1
            continue
        line = re.sub(r"\\\((.+?)\\\)", lambda m: "$" + m[1].replace(r"\_", "_") + "$", line)
        for doi, target in DOI_TARGETS.items():
            line = line.replace("https://doi.org/" + doi + "?utm_source=chatgpt.com", target)
        if line.startswith("Figure 2.4."):
            figure = re.match(r"Figure 2\.4\.(\d+)", line)[1]
            article.extend(["", f"bioem24-figure-{figure}", ""])
        if line.endswith(("Reveal solution and marking guidance", "Show solution or research guidance")):
            line = re.sub(r"(Reveal solution and marking guidance|Show solution or research guidance)$", "", line).rstrip()
            article.extend([line, "", "bioem24-answer", ""])
        else:
            article.append(line)
        index += 1
    assert len(previews) == 64 and equation == 43, (len(previews), equation)
    milestones = [line.strip() for line in lines[2607:2714] if line.strip() and
                  not re.fullmatch(r"\d+/\d+", line.strip())]
    assert sum(not title.startswith("####") for title in milestones) == 42
    snapshots["milestones"] = milestones
    assert sum(line == "bioem24-answer" for line in article) == 16
    DESTINATION.mkdir(parents=True, exist_ok=True)
    (DESTINATION / "source-states.json").write_text(json.dumps(snapshots, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    fields = ("line", "title", "caption", "source")
    with (DESTINATION / "image-inventory.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(previews)
    ARTICLE.write_text("\n".join(article) + "\n", encoding="utf-8")
    print(f"Imported {len(previews)} image positions, {equation} display equations and 42 milestones.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    convert(parser.parse_args().source)
