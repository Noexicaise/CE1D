#!/usr/bin/env python3
"""Contrôles statiques de la refonte du dossier informatif français V15.75.0."""
from pathlib import Path
import re, json

root=Path(__file__).resolve().parents[1]
html=(root/"index.html").read_text(encoding="utf-8")
start=html.index("const DATA=")+len("const DATA=")
data,_=json.JSONDecoder().raw_decode(html[start:])
fr=data["fr"]
assert len(fr["chapters"])==8
assert sum(len(c.get("questions",[])) for c in fr["chapters"])==199
assert "const FRENCH_INFO_DOSSIERS=[" in html
assert html.count('id:"fr-info-00')==6
assert html.count('<article class="document-card">')==4
assert "q.supportHtml||''" in html
start_fn=html.index("function buildLongFrenchExam(excludedIds=[])")
end_fn=html.index("\n}",start_fn)
body=html[start_fn:end_fn]
checks={
 "6 questions du dossier": "slice(0,6)" in body,
 "4 questions complémentaires": "choose(['organisation','vocabulaire'],4)" in body,
 "une production écrite longue": "choose(['redaction'],1,q=>q.type==='written')" in body,
 "neuf items de préparation": "choose(['redaction'],9,q=>q.type!=='written')" in body,
 "bloc 2 construit depuis ces lots": "block2Reading" in body and "block2Writing" in body,
 "supports documentaires rendus": "q.supportHtml||''" in html,
}
for name,ok in checks.items():
 print(("OK" if ok else "ÉCHEC"),name)
assert all(checks.values())
print("Banque FR inchangée :",sum(len(c.get("questions",[])) for c in fr["chapters"]))
print("Audit V15.75.0 réussi :",len(checks),"/",len(checks))
