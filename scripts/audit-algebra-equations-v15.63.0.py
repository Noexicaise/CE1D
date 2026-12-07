from pathlib import Path
import re, json
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/"atelier-algebre-mise-en-equation.html").read_text(encoding="utf-8")
checks={
"four situations": all(x in html for x in ["Un abonnement à la piscine","Des places pour un spectacle","Deux nombres consécutifs","Une formule de location"]),
"adult keys": html.count("<details class=\"key\">")==4,
"non graded": "Atelier d’entraînement non noté" in html,
"calculator note": "Calculatrice" in html,
"correct subscription": "53 €" in html,
"correct ticket equation": "x = 6" in html and "8 places jeunes" in html and "6 × 9 + 8 × 6 = 54 + 48 = 102" in html,
"correct consecutive integers": "28 et 29" in html,
"correct tariff threshold": "6 heures" in html and "44 €" in html and "46 €" in html,
"index link": "atelier-algebre-mise-en-equation.html" in (ROOT/"index.html").read_text(encoding="utf-8"),
"version metadata": (ROOT/"VERSION.txt").read_text().strip()=="15.63.0" and json.loads((ROOT/"manifest.webmanifest").read_text())["version"]=="15.63.0",
"changelog/readme": "V15.63.0" in (ROOT/"CHANGELOG.md").read_text() and "V15.63.0" in (ROOT/"README.md").read_text(),
"service worker": "v15-63-0" in (ROOT/"service-worker.js").read_text() and "atelier-algebre-mise-en-equation.html" in (ROOT/"service-worker.js").read_text()
}
for k,v in checks.items(): print(("PASS" if v else "FAIL"),k)
assert all(checks.values())
