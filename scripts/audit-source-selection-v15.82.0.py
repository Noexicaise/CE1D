#!/usr/bin/env python3
from pathlib import Path
import re, zipfile
r=Path(__file__).resolve().parent.parent
s=(r/'index.html').read_text()
checks={
 'ids 015 et 016 uniques': all(s.count(f'id:"fr-info-{i:03d}"')==1 for i in (15,16)),
 'deux compétences de sélection de source': s.count('competencyId:"fr_lecture_selectionner_source"')==2,
 'deux tâches obligatoires dans le générateur': "const sourceSelectionTask=dossierQuestions.find(q=>q.type==='written'&&q.competencyId==='fr_lecture_selectionner_source')" in s and 'const selectedDossier=[verificationTask,sourceSelectionTask' in s,
 'six questions documentaires': '.slice(0,4)' in s and 'selectedDossier' in s,
 'correction IA written existante': "q.type==='written'" in s and 'requestWritingFeedback' in s,
 'version pied de page': 'Version <strong>15.82.0</strong>' in s,
 'version manifeste': '15.82.0' in (r/'manifest.webmanifest').read_text(),
 'version service worker': 'v15-82-0' in (r/'service-worker.js').read_text(),
}
for k,v in checks.items(): print(('OK' if v else 'FAIL')+' '+k)
if not all(checks.values()): raise SystemExit(1)
