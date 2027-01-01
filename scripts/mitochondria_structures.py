"""Prepare carbon-alpha backbone traces from RCSB's public coordinate files."""
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
from pathlib import Path
from urllib.request import urlopen


ENTRIES = {
    "5XTD": ("Human mitochondrial Complex I", "مجموعهٔ تنفسی I", "Homo sapiens"),
    "5XTH": ("Human respiratory supercomplex", "ابرمجموعهٔ تنفسی", "Homo sapiens"),
    "6CP6": ("Yeast mitochondrial ATP synthase", "سنتاز ATP مخمر", "Saccharomyces cerevisiae"),
}
FIELDS = ("label_atom_id", "label_asym_id", "label_seq_id", "Cartn_x", "Cartn_y", "Cartn_z", "pdbx_PDB_model_num")


def fetch(entry):
    accession, details = entry
    url = f"https://files.rcsb.org/download/{accession}.cif.gz"
    for attempt in range(3):
        try:
            with urlopen(url, timeout=30) as response:
                lines = gzip.decompress(response.read()).decode("utf-8").splitlines()
            break
        except OSError:
            if attempt == 2:
                raise
    columns = [line.strip().split(".", 1)[1] for line in lines if line.startswith("_atom_site.")]
    indices = [columns.index(field) for field in FIELDS]
    chains = {}
    seen = set()
    for line in lines:
        if not line.startswith("ATOM "):
            continue
        row = line.split()
        atom, chain, seq, x, y, z, model = (row[i] for i in indices)
        key = (chain, seq)
        if atom == "CA" and model == "1" and key not in seen:
            seen.add(key)
            chains.setdefault(chain, []).append([round(float(coord), 2) for coord in (x, y, z)])
    resolution = next(line.split()[1] for line in lines if line.startswith("_em_3d_reconstruction.resolution "))
    if len(seen) < 2500:
        raise ValueError(f"{accession}: incomplete protein traces")
    print(accession, len(seen), len(chains), resolution, flush=True)
    label, fa, organism = details
    return dict(id=accession, label=label, fa=fa, organism=organism, resolution=f"{float(resolution):g} Å",
                method="Cryo-electron microscopy", source=url, chains=chains)


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=3) as pool:
        data = list(pool.map(fetch, ENTRIES.items()))
    target = Path(__file__).resolve().parents[1] / "imports/lesson-2-3/structures.json"
    target.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
