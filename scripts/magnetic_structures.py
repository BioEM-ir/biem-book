"""Build the Lesson 2.6 models from deposited biological assembly coordinates."""
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
from pathlib import Path
from urllib.request import urlopen


ENTRIES = {
    "2HHB": ("Deoxyhemoglobin", "دئوکسی‌هموگلوبین", "X-ray diffraction", "1.74 Å"),
    "1HHO": ("Oxyhemoglobin", "اکسی‌هموگلوبین", "X-ray diffraction", "2.1 Å"),
    "9BPJ": ("Ferritin with a mineral nanoparticle", "فریتین با هستهٔ معدنی", "Cryo-electron microscopy", "2.85 Å"),
    "6PU0": ("Pigeon cryptochrome 4", "کریپتوکروم ۴ کبوتر", "X-ray diffraction", "1.90 Å"),
    "2FFX": ("Human light-chain ferritin", "زنجیرهٔ سبک فریتین انسان", "X-ray diffraction", "1.9 Å"),
}
COLUMNS = ("group_PDB", "label_atom_id", "label_comp_id", "label_asym_id", "label_seq_id",
           "Cartn_x", "Cartn_y", "Cartn_z", "pdbx_PDB_model_num")


def fetch(pair):
    accession, details = pair
    url = f"https://files.rcsb.org/download/{accession}-assembly1.cif.gz"
    for attempt in range(3):
        try:
            with urlopen(url, timeout=30) as response:
                lines = gzip.decompress(response.read()).decode("utf-8").splitlines()
            break
        except OSError:
            if attempt == 2:
                raise
    fields = [line.strip().split(".", 1)[1] for line in lines if line.startswith("_atom_site.")]
    indices = [fields.index(field) for field in COLUMNS]
    chains = {}
    ligands = {}
    seen = set()
    for line in lines:
        if not line.startswith(("ATOM ", "HETATM ")):
            continue
        row = line.split()
        record, atom, residue, chain, seq, x, y, z, model = (row[i] for i in indices)
        key = (chain, seq)
        coords = [round(float(value), 2) for value in (x, y, z)]
        if model != "1":
            continue
        if record == "ATOM" and atom == "CA" and key not in seen:
            seen.add(key)
            chains.setdefault(chain, []).append(coords)
        elif record == "HETATM" and residue in {"HEM", "OXY", "FAD", "FE", "FE2", "FE3"}:
            group = "Iron" if atom == "FE" else residue
            ligands.setdefault(group, []).append(coords)
    assert len(seen) > 400, (accession, len(seen))
    print(accession, len(seen), len(chains), {key: len(atoms) for key, atoms in ligands.items()}, flush=True)
    label, fa, method, resolution = details
    return dict(id=accession, label=label, fa=fa, method=method, resolution=resolution,
                source=url, chains=chains, ligands=ligands)


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=5) as pool:
        data = list(pool.map(fetch, ENTRIES.items()))
    target = Path(__file__).resolve().parents[1] / "imports" / "lesson-2-6" / "structures.json"
    target.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
