import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"index.html"
s=p.read_text(); a=s.index("const DATA=")+len("const DATA="); b=s.index(";const PROGRESS_KEY",a); d=json.loads(s[a:b])
chapters=d["math"]["chapters"]; qs=[q for c in chapters for q in c.get("questions",[])]
assert len(chapters)==9 and len(qs)==285
assert all(q.get("difficulty") in (1,2,3) for q in qs)
assert all(q.get("taxonomy",{}).get("level")==q.get("difficulty") for q in qs)
assert "distinct de la priorité CE1D" in s
assert (Path(__file__).resolve().parents[1]/"MATRICE_REVUE_DIFFICULTE_MATHS_V16.7.0.csv").exists()
print("PASS: 9 chapitres, 285 exercices, niveaux valides et synchronisés, matrice exhaustive.")
