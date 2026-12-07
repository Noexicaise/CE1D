from pathlib import Path
import re, json, zipfile
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/"index.html").read_text()
assert 'fr-info-013' in s and 'fr-info-014' in s
assert "const selectedDossier=[verificationTask" in s
assert "const dossier=FRENCH_INFO_DOSSIERS.filter(d=>d.id.startsWith('fr-dossier-'))" in s
assert 'Version <strong>15.81.0</strong>' in s
assert (ROOT/"VERSION.txt").read_text().strip()=="15.81.0"
m=json.loads((ROOT/"manifest.webmanifest").read_text()); assert m['version']=='15.81.0'
assert 'cap-ce1d-2027-v15-81-0' in (ROOT/"service-worker.js").read_text()
for qid in ('fr-info-013','fr-info-014'):
    assert s.count(qid)>=1
assert 'L’analyse IA est obligatoire' in s
print('PASS: conformity task ids, generator selection, AI correction path, version metadata')
