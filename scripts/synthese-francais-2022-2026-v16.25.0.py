#!/usr/bin/env python3
"""Contrôles structurels de la synthèse pondérée français 2022–2026."""
from pathlib import Path
import csv, re
ROOT=Path(__file__).resolve().parents[1]
version='16.25.0'
report=ROOT/f'SYNTHESE_PONDEREE_FRANCAIS_2022_2026_V{version}.md'
matrix=ROOT/f'MATRICE_PONDEREE_FRANCAIS_2022_2026_V{version}.csv'
weights={'2026':5,'2025':4,'2024':3,'2023':2,'2022':1}
assert sum(weights.values())==15
for year in weights:
    files=list(ROOT.glob(f'AUDIT_CONFRONTATION_DETAILLEE_FRANCAIS_{year}_*.md'))
    assert len(files)==1, (year,files)
    assert files[0].stat().st_size>1000
    assert list(ROOT.glob(f'MATRICE_CONFRONTATION_FRANCAIS_{year}_*.csv'))
text=report.read_text(encoding='utf-8')
assert all(f'{y} : {w}/5' in text for y,w in weights.items())
rows=list(csv.DictReader(matrix.open(encoding='utf-8-sig'),delimiter=';'))
assert len(rows)>=8
assert all(r['Indice pondéré /15'] for r in rows)
assert (ROOT/'VERSION.txt').read_text().strip()==version
html=(ROOT/'index.html').read_text(encoding='utf-8')
assert f'Version <strong>{version}</strong>' in html
assert f'"version":"{version}"' in (ROOT/'manifest.webmanifest').read_text()
assert f'v16-25-0' in (ROOT/'service-worker.js').read_text()
assert 'q047' in html and 'q046' in html
print(f'PASS: {len(rows)} lignes de synthèse, 5 audits annuels, version {version} synchronisée.')
