from pathlib import Path
import re, zipfile, sys
root=Path(__file__).resolve().parents[1]
h=(root/"index.html").read_text()
assert 'id:"fr-fiction-casier-214"' in h
assert 'id:"fr-fiction-lettre-bleue-02"' in h
assert 'Version <strong>15.79.0</strong>' in h
assert 'point de vue les événements sont-ils présentés' in h
assert 'les indices du début ne suffisaient pas à l’accuser' in h
assert 'correction IA' in (root/"AUDIT_TRANSVERSAL_RECITS_FICTION_FRANCAIS_V15.79.0.md").read_text()
assert (root/"VERSION.txt").read_text().strip()=="15.79.0"
print("Audit V15.79.0 : assertions structurelles réussies")
