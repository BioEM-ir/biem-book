"""Build the Lesson 2.4 backbone viewer data from the deposited PDB coordinates."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parents[1]
DEPOSITS = {
    "1BL8": ("KcsA potassium channel", "کانال پتاسیمی KcsA", "Streptomyces lividans", "Identify the pore and four subunits.", "منفذ و چهار زیرواحد را پیدا کنید."),
    "2R9R": ("Voltage-gated potassium channel chimera", "کانال پتاسیمی وابسته به ولتاژ", "Rattus norvegicus", "Locate peripheral voltage sensors and the central pore.", "حسگرهای ولتاژ پیرامونی و منفذ مرکزی را پیدا کنید."),
    "6AGF": ("Human Naᵥ1.4 with β1", "کانال سدیمی Naᵥ1.4 با β1", "Homo sapiens", "Compare the four domains with those of a tetrameric K⁺ channel.", "چهار دامنه را با کانال پتاسیمی چهارزیرواحدی مقایسه کنید."),
    "6B3R": ("Piezo1 mechanosensitive channel", "کانال مکانیکی Piezo1", "Mus musculus", "Observe the curved arrangement.", "آرایش خمیدهٔ پروتئین را بررسی کنید."),
    "3B8E": ("Occluded Na⁺/K⁺-ATPase", "پمپ سدیم–پتاسیم در حالت مسدود", "Sus scrofa", "Distinguish membrane-spanning and cytoplasmic regions.", "بخش‌های سیتوپلاسمی و درون غشا را از هم تشخیص دهید."),
}


def fetch(row):
    accession, details = row
    url = f"https://files.rcsb.org/download/{accession}.pdb"
    for attempt in range(3):
        try:
            with urlopen(url, timeout=24) as response:
                lines = response.read().decode("ascii").splitlines()
            break
        except OSError:
            if attempt == 2:
                raise
    method = " ".join(line[10:].strip() for line in lines if line.startswith("EXPDTA"))
    resolution = next((line.split("RESOLUTION.", 1)[1].strip().rstrip(".")
                       for line in lines if line.startswith("REMARK   2 RESOLUTION.")), "")
    chains = {}
    seen = set()
    for line in lines:
        if line.startswith("ENDMDL"):
            break
        if not (line.startswith("ATOM  ") and line[12:16].strip() == "CA" and line[16] in " A"):
            continue
        key = line[21:27]
        if key in seen:
            continue
        seen.add(key)
        coords = [round(float(line[i:i+8]), 2) for i in (30, 38, 46)]
        chains.setdefault(line[21], []).append(coords)
    assert method and sum(map(len, chains.values())) > 200, accession
    print(accession, method, resolution, sum(map(len, chains.values())), flush=True)
    return dict(zip(("label", "fa", "organism", "task", "taskFa"), details, strict=True),
                id=accession, method=method, resolution=resolution, source=url, chains=chains)


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=5) as pool:
        data = list(pool.map(fetch, DEPOSITS.items()))
    target = ROOT / "imports" / "lesson-2-4" / "structures.json"
    target.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
