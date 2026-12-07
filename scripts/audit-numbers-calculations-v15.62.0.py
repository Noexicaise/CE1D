from pathlib import Path
import json
r=Path(__file__).resolve().parents[1]
a=(r/"atelier-nombres-calculs.html").read_text(encoding="utf-8")
s=(r/"index.html").read_text(encoding="utf-8")
sw=(r/"service-worker.js").read_text(encoding="utf-8")
checks={"five_tasks":a.count('<section class="task">')==5,"five_solutions":a.count('<details class="key">')==5,"non_scored":"non noté" in a,"calculator":"autorisée pour les exercices 3 et 5" in a,"priority":"36 − 4 × (7 − 2) + 18 ÷ 3" in a and "22</strong>" in a,"relative":"−1 °C" in a and "2 °C" in a,"division":"15 ÷ 2,5 = 6" in a,"estimate":"97,02" in a,"money":"4,05 €" in a,"chapter_link":"atelier-nombres-calculs.html" in s and "currentChapter.id==='nombres'" in s,"cache":"atelier-nombres-calculs.html" in sw,"version":(r/"VERSION.txt").read_text().strip()=="15.62.0" and json.loads((r/"manifest.webmanifest").read_text()).get("version")=="15.62.0" and "v15-62-0" in sw,"history":"V15.61.0" in (r/"README.md").read_text(encoding="utf-8") and "V15.62.0" in (r/"CHANGELOG.md").read_text(encoding="utf-8")}
for k,v in checks.items(): print(("PASS" if v else "FAIL"),k)
assert all(checks.values())
print(f"{sum(checks.values())}/{len(checks)}")
