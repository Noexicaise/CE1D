#!/usr/bin/env python3
from pathlib import Path
import re, json, sys
p=Path(__file__).resolve().parents[1]/"index.html"
s=p.read_text()
ids=["nombres","calcul","algebre","geometrie","solides","proportion","fractions","donnees","probabilites"]
checks=[]
checks.append(("9 chapitres couverts", all(f'"{i}":' in s[s.find('const MATH_TRANSFER_ACTIVITIES='):s.find('function mathLearningRouteHTML')] for i in ids)))
checks.append(("interface défi", 'data-math-stage="transfer"' in s and 'mathTransferPanelHTML' in s))
checks.append(("correction indicative", 'Afficher une correction indicative' in s))
checks.append(("aucune notation ajoutée", 'mathTransferFeedback' in s and 'addPoints' not in s[s.find('function mathTransferPanelHTML'):s.find('function bindMathLearningRoute')]))
for name,ok in checks: print(('PASS' if ok else 'FAIL')+' — '+name)
sys.exit(0 if all(x[1] for x in checks) else 1)
