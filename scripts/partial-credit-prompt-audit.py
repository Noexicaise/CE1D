#!/usr/bin/env python3
"""Audit statique des garde-fous de correction partielle et des méthodes alternatives."""
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parents[1]
src=(ROOT/"supabase/functions/correct-writing/index.ts").read_text(encoding="utf-8")
checks={
 "crédit partiel explicite": "Crédit partiel" in src and "éléments réellement corrects" in src,
 "méthodes alternatives valides": "Méthodes et formulations alternatives" in src and "méthode modèle" in src,
 "équivalences mathématiques": "Équivalence" in src and "fractions simplifiées" in src,
 "erreur en cascade sans double pénalité": "Erreur en cascade" in src and "ne pénalise pas automatiquement une seconde fois" in src,
 "distinction résultat/démarche": "Résultat et démarche" in src,
 "gestion conditionnelle des unités": "Unités et précision" in src and "si le critère ou la consigne l'exige" in src,
 "raisonnement scientifique et synonymes": "Sciences" in src and "relation scientifique" in src,
 "preuve textuelle pour les points": "Preuves" in src and "élément exact de la réponse" in src,
 "plafond serveur par critère": "Math.min(source.points, Number(c.suggested_points) || 0)" in src,
 "score global recalculé depuis les critères": "feedback.criteria.reduce((sum: number, c: any) => sum + c.suggested_points, 0)" in src,
 "consigne linguistique préservée": "${languageInstruction}" in src,
}
print("AUDIT STATIQUE — ROBUSTESSE DU BARÈME IA")
for label,ok in checks.items(): print(("OK   " if ok else "ÉCHEC ")+label)
print(f"Contrôles réussis : {sum(checks.values())}/{len(checks)}")
if not all(checks.values()): sys.exit(1)
