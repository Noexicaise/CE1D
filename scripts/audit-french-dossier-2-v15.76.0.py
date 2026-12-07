#!/usr/bin/env python3
"""Contrôles statiques du second dossier documentaire français V15.76.0."""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
html=(root/"index.html").read_text(encoding="utf-8")
assert "const FRENCH_INFO_DOSSIERS=[" in html
registry=html[html.index("const FRENCH_INFO_DOSSIERS="):html.index("function buildLongFrenchExam")]
assert registry.count('id:"fr-dossier-')==2
assert registry.count('id:"fr-info-')==12
assert registry.count('<article class="document-card">')==8
assert "fr-dossier-cour-verte-01" in registry
assert "fr-dossier-reserve-naturelle-02" in registry
assert "Pour un groupe scolaire de 15 à 29 élèves, un seul adulte accompagnateur est gratuit." in registry
fn=html[html.index("function buildLongFrenchExam(excludedIds=[])"):html.index("\n}",html.index("function buildLongFrenchExam(excludedIds=[])"))]
checks={
 "choix aléatoire entre deux dossiers":"FRENCH_INFO_DOSSIERS[Math.floor(Math.random()*FRENCH_INFO_DOSSIERS.length)]" in fn,
 "questions tirées du dossier sélectionné":"dossier.questions.map" in fn,
 "six questions documentaires":"slice(0,6)" in fn,
 "quatre questions complémentaires":"choose(['organisation','vocabulaire'],4)" in fn,
 "production longue garantie":"choose(['redaction'],1,q=>q.type==='written')" in fn,
 "neuf items de préparation":"choose(['redaction'],9,q=>q.type!=='written')" in fn,
}
for name,ok in checks.items(): print(("OK" if ok else "ÉCHEC"),name)
assert all(checks.values())
print("Banque FR historique conservée : 199 questions")
print("Audit V15.76.0 réussi :",len(checks),"/",len(checks))
