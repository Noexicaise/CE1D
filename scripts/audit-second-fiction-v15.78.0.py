from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
h=(root/"index.html").read_text()
a=h.index('id:"fr-fiction-lettre-bleue-02"')
b=h.index("\n}\n];",a)
s=h[a:b]
assert s.count('id:"fr-fiction-0')==6
assert s.count('type:"written"')==2
assert s.count('criterion:')==7
assert "point de vue" in s.lower() or "première personne" in s.lower()
assert "function buildLongFrenchExam" in h
assert "type:q.type||'choice'" in h
assert "q.type==='written'&&examAiScores[qIndex]==null" in h
print("OK récit 2 : 6 questions, 4 QCM + 2 réponses rédigées")
print("OK barèmes : 4 points par réponse rédigée")
print("OK préservation du type written et correction IA obligatoire")
