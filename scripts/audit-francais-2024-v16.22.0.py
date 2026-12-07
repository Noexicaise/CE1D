from pathlib import Path
import re,json
p=Path(__file__).resolve().parents[1]
s=(p/"index.html").read_text()
assert 'fr-redaction-q045' in s
assert "'fr-redaction-q045'" in s or '"fr-redaction-q045"' in s
assert 'Version <strong>16.22.0</strong>' in s
assert (p/"AUDIT_CONFRONTATION_DETAILLEE_FRANCAIS_2024_V16.22.0.md").exists()
assert (p/"MATRICE_CONFRONTATION_FRANCAIS_2024_V16.22.0.csv").exists()
print("PASS — tâche q045, générateur et livrables 2024 présents")
