from pathlib import Path
import re, json
r=Path(__file__).resolve().parents[1]
s=(r/"index.html").read_text(encoding="utf-8")
checks={
"atelier_linked_to_fraction_chapter":"currentChapter.id==='fractions'" in s and "atelier-fractions-nombres-rationnels.html" in s,
"four_situations":len(re.findall(r'<section class="task">', (r/"atelier-fractions-nombres-rationnels.html").read_text(encoding="utf-8")))==4,
"four_adult_solutions":(r/"atelier-fractions-nombres-rationnels.html").read_text(encoding="utf-8").count('<details class="key">')==4,
"non_scored_notice":"non noté" in (r/"atelier-fractions-nombres-rationnels.html").read_text(encoding="utf-8"),
"fraction_compare":"5/12" in (r/"atelier-fractions-nombres-rationnels.html").read_text(encoding="utf-8") and "3/8" in (r/"atelier-fractions-nombres-rationnels.html").read_text(encoding="utf-8"),
"successive_remaining":"quantité restante" in (r/"atelier-fractions-nombres-rationnels.html").read_text(encoding="utf-8"),
"percentage_link":"7/20" in (r/"atelier-fractions-nombres-rationnels.html").read_text(encoding="utf-8"),
"service_worker_asset":"atelier-fractions-nombres-rationnels.html" in (r/"service-worker.js").read_text(encoding="utf-8"),
"version_file":(r/"VERSION.txt").read_text().strip()=="15.61.0",
"manifest_version":json.loads((r/"manifest.webmanifest").read_text()).get("version")=="15.61.0",
"historical_readme":"## V15.60.0" in (r/"README.md").read_text(encoding="utf-8"),
"changelog_entry":"# V15.61.0" in (r/"CHANGELOG.md").read_text(encoding="utf-8"),
}
for k,v in checks.items(): print(("PASS" if v else "FAIL"),k)
assert all(checks.values())
print(f"{sum(checks.values())}/{len(checks)}")
