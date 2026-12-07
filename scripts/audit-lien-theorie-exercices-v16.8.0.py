#!/usr/bin/env python3
"""Audit structurel théorie/exercices Cap-CE1D V16.8.0."""
import re,json,csv,sys
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html'); s=p.read_text(encoding='utf-8')
m=re.search(r'const DATA=(\{.*?\});const PROGRESS_KEY=',s,re.S); assert m, 'DATA introuvable'
d=json.loads(m.group(1)); ch=d['math']['chapters']; assert len(ch)==9
q=sum(len(c.get('questions',[])) for c in ch); assert q==285
for c in ch:
 assert c.get('lessonSections') and c.get('lessonExample') and c.get('lessonMistake') and c.get('lessonMethod') and c.get('lessonCheck'), c['id']
print(f'PASS: {len(ch)} chapitres, {q} exercices; chaque chapitre dispose de sections, exemple, erreur fréquente, méthode et vérification.')
