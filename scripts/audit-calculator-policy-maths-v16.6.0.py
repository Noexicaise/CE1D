import json,re
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"index.html"
s=p.read_text(); a=s.index("const DATA=")+len("const DATA="); b=s.index(";const PROGRESS_KEY",a); d=json.loads(s[a:b])
qs=[q for c in d["math"]["chapters"] for q in c.get("questions",[])]
allowed={"mental","written","optional","authorized","recommended","forbidden"}
assert len(qs)==285, len(qs)
assert all(q.get("calculatorPolicy") in allowed for q in qs)
assert {q["calculatorPolicy"] for q in qs} == allowed
assert any(q.get("calculatorPolicy")=="forbidden" and "sans calculatrice" in q.get("prompt","").lower() for q in qs)
assert "Calcul mental conseillé" in s and "Calculatrice facultative" in s and "Calculatrice autorisée" in s
print(f"PASS: {len(qs)} exercices, 6 politiques utilisées, consigne sans calculatrice conservée.")
