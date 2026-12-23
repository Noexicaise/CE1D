#!/usr/bin/env python3
"""Audit des références d'images locales et de l'intégrité des fichiers raster."""
from pathlib import Path
import re, sys
try:
    from PIL import Image
except ImportError:
    raise SystemExit("Pillow est requis : python -m pip install Pillow")
ROOT = Path(__file__).resolve().parents[1]
EXTS = {".png", ".jpg", ".jpeg", ".webp"}
refs = set()
for ext in ("*.html", "*.js", "*.json"):
    for file in ROOT.rglob(ext):
        if any(part.startswith(".") for part in file.parts):
            continue
        text = file.read_text(encoding="utf-8", errors="ignore")
        refs.update(re.findall(r"(?:assets/|official_2023/|references/)[^\\\"'<> )`]+?\.(?:png|jpe?g|webp|svg)", text, re.I))
missing = sorted(ref for ref in refs if not (ROOT / ref).is_file())
empty = sorted(ref for ref in refs if (ROOT / ref).is_file() and (ROOT / ref).stat().st_size == 0)
invalid = []
for file in ROOT.rglob("*"):
    if file.suffix.lower() not in EXTS or not file.is_file() or file.stat().st_size == 0:
        continue
    try:
        with Image.open(file) as im: im.verify()
    except Exception as exc:
        invalid.append((str(file.relative_to(ROOT)), str(exc)))
print(f"Références locales uniques : {len(refs)}")
print(f"Références manquantes : {len(missing)}")
print(f"Références vides : {len(empty)}")
print(f"Images raster illisibles : {len(invalid)}")
for x in missing: print("MISSING", x)
for x in empty: print("EMPTY", x)
for x in invalid: print("INVALID", *x)
sys.exit(1 if missing or empty or invalid else 0)
