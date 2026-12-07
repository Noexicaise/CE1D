#!/usr/bin/env python3
from pathlib import Path
import re
r=Path(__file__).resolve().parent.parent
s=(r/'index.html').read_text()
p15=s[s.index('id:"fr-info-015"'):s.index('competencyId:"fr_lecture_selectionner_source"',s.index('id:"fr-info-015"'))]
p16=s[s.index('id:"fr-info-016"'):s.index('competencyId:"fr_lecture_selectionner_source"',s.index('id:"fr-info-016"'))]
checks={
 'IDs 001-016 uniques': all(s.count(f'id:"fr-info-{i:03d}"')==1 for i in range(1,17)),
 'barème tâche 015 : huit critères à 0,5 point': len(re.findall(r'points:0.5',p15))==8,
 'barème tâche 016 : huit critères à 0,5 point': len(re.findall(r'points:0.5',p16))==8,
 'les deux tâches restent obligatoires': "const selectedDossier=[verificationTask,sourceSelectionTask" in s,
 'sélection de quatre autres questions': 'otherDossierQuestions).slice(0,4)' in s,
 'version pied de page': 'Version <strong>15.83.0</strong>' in s,
 'version manifeste': '15.83.0' in (r/'manifest.webmanifest').read_text(),
 'version service worker': 'v15-83-0' in (r/'service-worker.js').read_text(),
 'version.txt': (r/'VERSION.txt').read_text().strip()=='15.83.0',
}
for name,ok in checks.items(): print(('OK ' if ok else 'FAIL ')+name)
if not all(checks.values()): raise SystemExit(1)
