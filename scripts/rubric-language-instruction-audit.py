#!/usr/bin/env python3
"""Vérifie que les consignes linguistiques s'appliquent aussi au mode rubric."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
src=(ROOT/"supabase/functions/correct-writing/index.ts").read_text(encoding="utf-8")
errors=[]
if "const languageInstruction = language === \"nl\"" not in src:
    errors.append("Instruction linguistique NL absente")
if "const system = mode === \"rubric\"" not in src:
    errors.append("Sélection du prompt rubric absente")
rubric=src.split('const system = mode === "rubric"',1)[1].split('const rubricModeInstruction',1)[0]
if "${languageInstruction}" not in rubric:
    errors.append("Le prompt rubric n'intègre pas languageInstruction")
if "niveau CE1D A2-" not in src:
    errors.append("Référence de niveau A2- absente")
if "N'exige pas un niveau supérieur à A2-" not in src:
    errors.append("Garde-fou de niveau A2- absent")
if errors:
    print("ANOMALIES:",len(errors))
    for e in errors: print("-",e)
    sys.exit(1)
print("Mode rubric : consignes linguistiques intégrées")
print("Néerlandais : niveau CE1D A2-, retour en français, exemples en néerlandais")
print("Garde-fou : ne pas exiger un niveau supérieur à A2-")
print("ANOMALIES : 0")
