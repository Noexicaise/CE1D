#!/usr/bin/env python3
"""Vérifie les profils de nature de tâche CE1D des questions mathématiques."""
from pathlib import Path
import json, collections
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/'index.html').read_text(encoding='utf-8')
start=HTML.index('const DATA=')+len('const DATA=')
depth=0; instr=False; escaped=False
for i in range(start,len(HTML)):
    c=HTML[i]
    if instr:
        if escaped: escaped=False
        elif c=='\\': escaped=True
        elif c=='"': instr=False
    else:
        if c=='"': instr=True
        elif c in '{[': depth+=1
        elif c in '}]':
            depth-=1
            if depth==0:
                data=json.loads(HTML[start:i+1]); break
else: raise SystemExit('DATA introuvable')
keys=('resources','simple','complex','justification')
totals=collections.Counter(); n=0; errors=[]
for chapter in data['math']['chapters']:
    for q in chapter.get('questions',[]):
        n+=1; qid=q.get('taxonomy',{}).get('id') or q.get('id')
        p=q.get('taxonomy',{}).get('ce1dTaskProfile')
        if not isinstance(p,dict) or set(p)!=set(keys): errors.append(f'{qid}: profil absent/incomplet'); continue
        vals=[p[k] for k in keys]
        if any(not isinstance(v,(int,float)) or v<0 for v in vals): errors.append(f'{qid}: valeur négative/invalide'); continue
        if abs(sum(vals)-(q.get('points') or 1))>0.001: errors.append(f'{qid}: somme différente du barème')
        totals.update(p)
print(f'{n} questions mathématiques; {sum(totals.values())} points profilés')
for k in keys: print(f'{k}: {totals[k]} pts ({totals[k]/max(1,sum(totals.values()))*100:.1f} %)')
for e in errors: print('ERREUR:',e)
if errors: raise SystemExit(1)
print('Profils de tâches: OK')
