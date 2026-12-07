#!/usr/bin/env python3
"""Contrôles structurels reproductibles de l'audit V16.19.0."""
from pathlib import Path
import csv, json, re
ROOT=Path(__file__).resolve().parents[1]
checks=[]
def ok(name,cond):
 checks.append((name,bool(cond)))
idx=(ROOT/'index.html').read_text(encoding='utf-8')
ok('note de prudence visible dans le choix des examens', 'À propos des examens blancs' in idx and 'ne reproduisent pas à l’identique' in idx)
ok('simulation complète renommée', 'Simulation complète de préparation CE1D' in idx)
ok('footer version 16.19.0', 'Version <strong>16.19.0</strong>' in idx)
ok('40 questions françaises toujours sélectionnées', 'return [...block1,...block2Reading,...block2Writing]' in idx)
ok('format math 41 questions conservé', 'combined.slice(0,41)' in idx)
ok('aucune banque de questions supprimée', 'const DATA=' in idx)
manifest=json.loads((ROOT/'manifest.webmanifest').read_text(encoding='utf-8'))
ok('manifest version',manifest.get('version')=='16.19.0')
ok('service worker cache version',(ROOT/'service-worker.js').read_text().find('cap-ce1d-2027-v16-19-0')>=0)
with (ROOT/'MATRICE_COHERENCE_EPREUVES_OFFICIELLES_V16.19.0.csv').open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f,delimiter=';'))
ok('matrice contient les cinq sessions officielles françaises',all(any(r['périmètre']=='français' and r['année/version']==str(y) for r in rows) for y in range(2022,2027)))
ok('limites explicites sciences et néerlandais',any('aucun guide officiel sciences' in r['interprétation'] for r in rows) and any('aucun guide officiel néerlandais' in r['interprétation'] for r in rows))
for name,passed in checks: print(('OK' if passed else 'FAIL')+' — '+name)
print(f'Résultat : {sum(v for _,v in checks)}/{len(checks)}')
raise SystemExit(0 if all(v for _,v in checks) else 1)
