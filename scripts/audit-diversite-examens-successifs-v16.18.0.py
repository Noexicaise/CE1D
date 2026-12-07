#!/usr/bin/env python3
from pathlib import Path
import re, json, zipfile, sys
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/"index.html").read_text(encoding="utf-8")
checks={
 "legacy history arrays are classified": 'if(Array.isArray(entry))ids=entry.filter(id=>idSubjects.get(id)===subject)' in s,
 "structured history filtered by subject": 'entry.idsBySubject[subject]' in s,
 "new history records store idsBySubject": 'subject:currentSubject,idsBySubject' in s,
 "mixed exam gets subject-specific recent ids": 'recentExamIdsForSubject(subject,2)' in s,
 "single-subject exam gets subject-specific recent ids": 'recentExamIdsForSubject(subject,2)' in s,
 "science long gets subject-specific history": 'recentExamHistoryForSubject(subject,2)' in s,
 "French dossier IDs included in legacy mapping": 'FRENCH_INFO_DOSSIERS' in s,
 "version metadata aligned": (ROOT/"VERSION.txt").read_text().strip()=="16.18.0" and json.loads((ROOT/"manifest.webmanifest").read_text())["version"]=="16.18.0",
}
for name,ok in checks.items(): print(("PASS" if ok else "FAIL")+" - "+name)
if not all(checks.values()): sys.exit(1)
