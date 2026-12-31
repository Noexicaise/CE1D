#!/usr/bin/env python3
"""Contrôles statiques de la priorité de correction IA en examen."""
from pathlib import Path
s=(Path(__file__).resolve().parents[1]/'index.html').read_text(encoding='utf-8')
checks={
 'score écrit attribué uniquement depuis une correction IA valide': "if(Number.isFinite(ai)&&ai>=0&&ai<=max){earned=ai;provisional=ai;source='ai';}else{source='pending';}" in s,
 'auto-évaluation conservée comme information': "Auto-évaluation personnelle (informative)" in s,
 'score provisoire exclut les réponses écrites non corrigées': "else{source='pending';}" in s,
 'statut de correction en attente explicite': "correctionStatus:scoringByQuestion[i]==='ai'?'corrected':'pending'" in s,
 'bilan IA en attente explicite': 'réponse(s) écrite(s) sans correction IA valide' in s,
}
for name,ok in checks.items(): print(('OK ' if ok else 'FAIL ')+name)
if not all(checks.values()): raise SystemExit(1)
print(f'Contrôles réussis : {sum(checks.values())}/{len(checks)}')
