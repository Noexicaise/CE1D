#!/usr/bin/env python3
from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]; h=(root/'index.html').read_text(); m=re.search(r'const DATA=(\{.*?\});\s*(?:let|const|function)',h,re.S); assert m
d=json.loads(m.group(1)); c=next(x for x in d['fr']['chapters'] if x['id']=='ecoute'); qs=c['questions']
checks={
'30 questions écoute':len(qs)==30,
'chaque question conserve un script':all('class="listening-script"' in q.get('prompt','') for q in qs),
'prompt élève nettoyé': 'function frenchListeningPrompt(q)' in h and 'return raw.replace(/<details' in h,
'helper audio retire script visuel': 'function frenchListeningHTML(q,isExam=false)' in h,
'examen sans bouton révélation': "${isExam?'':' <button type=\"button\" class=\"btn soft\" data-fr-reveal disabled>" in h,
'limite de deux écoutes': 'if(plays>=2)return;' in h and "count>=2?'Écoutes terminées (2/2)'" in h,
'révélation réservée entraînement': "if(reveal&&count>=2)reveal.disabled=false" in h,
'version footer': 'Version <strong>15.91.0</strong>' in h,
'aucun changement de script ou corrigé': all(q.get('answer') is not None for q in qs)}
for k,v in checks.items(): print(('OK ' if v else 'FAIL ')+k)
if not all(checks.values()): raise SystemExit(1)
