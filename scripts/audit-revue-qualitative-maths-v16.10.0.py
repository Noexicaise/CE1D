#!/usr/bin/env python3
"""Audit structurel ciblé V16.10.0 — contenu de théorie mathématique."""
import json, re, csv, pathlib, sys
root=pathlib.Path(__file__).resolve().parents[1]
html=(root/"index.html").read_text(encoding="utf-8")
start=html.index("const DATA=")+len("const DATA=")
depth=0; quoted=False; escaped=False; end=None
for i,ch in enumerate(html[start:],start):
    if quoted:
        if escaped: escaped=False
        elif ch=="\\\\": escaped=True
        elif ch=='"': quoted=False
    else:
        if ch=='"': quoted=True
        elif ch in "{[": depth+=1
        elif ch in "}]":
            depth-=1
            if depth==0: end=i+1; break
data=json.loads(html[start:end])
expected={"solides":34,"fractions":24,"donnees":40,"probabilites":21}
assert html.count("Version <strong>16.10.0</strong>")==1
for cid,n in expected.items():
    ch=next(c for c in data["math"]["chapters"] if c["id"]==cid)
    assert len(ch["questions"])==n,(cid,len(ch["questions"]))
checks={
 "solides":["π × rayon² × hauteur","45 L = 45 000 cm³"],
 "fractions":["0,6 = 6/10 = 3/5","quantité restante"],
 "donnees":["fréquence × 360°","moyenne pondérée"],
 "probabilites":["avec remise","fréquence observée"],
}
for cid,terms in checks.items():
    ch=next(c for c in data["math"]["chapters"] if c["id"]==cid)
    text=" ".join(x["body"] for x in ch["lessonSections"])+" "+ch["lessonExample"]
    for term in terms: assert term.lower() in text.lower(),(cid,term)
with (root/"MATRICE_REVUE_QUALITATIVE_MATHS_V16.10.0.csv").open(encoding="utf-8-sig") as f:
    rows=list(csv.DictReader(f,delimiter=";"))
assert len(rows)==119,len(rows)
assert all(r["correction_inchangee"]=="oui" for r in rows)
print("PASS: 119 exercices, 4 chapitres, enrichissements théoriques, matrice.")
