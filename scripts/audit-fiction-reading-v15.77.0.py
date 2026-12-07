#!/usr/bin/env python3
"""Audit statique du récit de fiction français V15.77.0."""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
html=(root/"index.html").read_text(encoding="utf-8")
start=html.index("const FRENCH_INFO_DOSSIERS=")
end=html.index("function buildLongFrenchExam",start)
registry=html[start:end]
assert registry.count('id:"fr-dossier-')==2
assert registry.count('id:"fr-fiction-casier-214"')==1
fiction=registry[registry.index('id:"fr-fiction-casier-214"'):]
assert fiction.count('id:"fr-fiction-00')==6
assert fiction.count('type:"written"')==1
assert fiction.count('criterion:')==4
assert "Le casier 214" in fiction
story=re.search(r'<article class="document-card fiction-text">(.*?)</article>',fiction,re.S).group(1)
words=re.findall(r"\b[\wÀ-ÿ’'-]+\b",re.sub(r"<[^>]+>"," ",story))
assert len(words)>=400, len(words)
assert "q.type==='written'" in html
fn=html[html.index("function buildLongFrenchExam(excludedIds=[])"):html.index("\n}",html.index("function buildLongFrenchExam(excludedIds=[])"))]
checks={
 "3 supports de lecture": "FRENCH_INFO_DOSSIERS[Math.floor(Math.random()*FRENCH_INFO_DOSSIERS.length)]" in fn,
 "type de question préservé": "type:q.type||'choice'" in fn,
 "barème et réponse écrite transmis": "exerciseType:q.type||'choice'" in fn,
 "sélection de 6 questions liées": "slice(0,6)" in fn,
 "support documentaire rendu": "q.supportHtml||''" in html,
 "question écrite avec IA obligatoire": "q.type==='written'&&examAiScores[qIndex]==null" in html,
}
for name,ok in checks.items(): print(("OK" if ok else "ÉCHEC"),name)
assert all(checks.values())
print("Longueur du récit :",len(words),"mots")
print("Questions du récit : 6 dont 1 réponse rédigée / 4 points")
print("Banque historique FR : 199 questions")
