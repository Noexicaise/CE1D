from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
h=(R/"atelier-statistiques-donnees.html").read_text()
checks={
"four situations": all(x in h for x in ["Comment les élèves viennent-ils","Les temps d'un parcours","Livres empruntés","Une enquête sur les déplacements"]),
"four adult keys": h.count('<details class="key">')==4,
"non graded": "Atelier non noté" in h,
"table totals": "40" in h and "30 %" in h and "37,5 %" in h,
"median average range": "moyenne = 105" in h and "Médiane" in h and "9 min" in h,
"graph data": "12,5 livres par jour" in h and "Diagramme en bâtons" in h,
"survey angle and limits": "144°" in h and "échantillon représentatif" in h,
"chapter link": "atelier-statistiques-donnees.html" in (R/"index.html").read_text(),
"version": (R/"VERSION.txt").read_text().strip()=="15.64.0" and json.loads((R/"manifest.webmanifest").read_text())["version"]=="15.64.0",
"changelog/readme": "V15.64.0" in (R/"CHANGELOG.md").read_text() and "V15.64.0" in (R/"README.md").read_text(),
"service worker": "v15-64-0" in (R/"service-worker.js").read_text() and '"./atelier-statistiques-donnees.html"' in (R/"service-worker.js").read_text()
}
for k,v in checks.items(): print(("PASS" if v else "FAIL"),k)
assert all(checks.values())
