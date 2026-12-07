#!/usr/bin/env python3
from pathlib import Path
import re, sys
html=Path(__file__).resolve().parents[1]/"index.html"
s=html.read_text()
checks={
 "10 questions d’écoute conservées": "choose(['ecoute'],10)" in s,
 "sélection de six questions du récit": "slice(0,6)" in s and "fictionQuestions" in s,
 "récit complet transmis comme support": "supportHtml:fiction.supportHtml" in s,
 "quatre questions de lecture générale": "choose(['lecture'],4)" in s,
 "sélection séparée du dossier informatif": "d.id.startsWith('fr-dossier-')" in s,
 "40 questions annoncées": "Français : 40 questions originales" in s,
 "correction IA obligatoire maintenue": "L’analyse IA est obligatoire" in s,
 "version footer": "Version <strong>15.89.0</strong>" in s,
}
for name,ok in checks.items(): print(('OK' if ok else 'ERREUR')+' - '+name)
if not all(checks.values()): sys.exit(1)
print("\n%d/%d contrôles réussis" % (sum(checks.values()), len(checks)))
