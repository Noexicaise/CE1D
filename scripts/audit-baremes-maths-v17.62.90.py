#!/usr/bin/env python3
"""Audit structurel des barèmes détaillés de mathématiques Cap CE1D."""
import csv,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'validation/audit-detaille-baremes-mathematiques-v15.39.0.csv'
OUT=ROOT/'Audit/RESULTATS_AUDIT_BAREMES_MATHS_V17.62.90.csv'
rows=list(csv.DictReader(SRC.open(encoding='utf-8-sig'),delimiter=';'))
fields=['id','points_question','points_barème','nb_criteres','somme_points_criteres','nombre_criteres_detectes','coherence_points','coherence_nombre','eligibilite_examen','revue_humaine_requise']
with OUT.open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
 for r in rows:
  scores=[int(x) for x in re.findall(r'(\d+)\s*pt\s*:',r['barème'],re.I)]
  q=int(r['points_question']); bp=int(r['points_barème']); nc=int(r['nb_criteres'])
  w.writerow({'id':r['id'],'points_question':q,'points_barème':bp,'nb_criteres':nc,'somme_points_criteres':sum(scores),'nombre_criteres_detectes':len(scores),'coherence_points':'OK' if q==bp==sum(scores) else 'À_REVOIR','coherence_nombre':'OK' if nc==len(scores) else 'À_REVOIR','eligibilite_examen':r['eligibilite_examen'],'revue_humaine_requise':'OUI'})
print(f'{len(rows)} barèmes audités; anomalies structurelles: {sum(1 for r in rows if int(r["points_question"])!=int(r["points_barème"]) or sum(int(x) for x in re.findall(r'(\d+)\s*pt\s*:',r['barème'],re.I))!=int(r["points_question"]))}')
