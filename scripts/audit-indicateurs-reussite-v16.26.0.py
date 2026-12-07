#!/usr/bin/env python3
"""Contrôles reproductibles des indicateurs de réussite Cap-CE1D V16.26.0."""
from pathlib import Path
import csv, json, re, sys
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text(encoding='utf-8')
def extract_data(src):
    marker='const DATA='
    pos=src.index(marker)+len(marker); start=pos; depth=0; in_str=False; esc=False
    for i,ch in enumerate(src[pos:],pos):
        if in_str:
            if esc: esc=False
            elif ch=='\\': esc=True
            elif ch=='"': in_str=False
        else:
            if ch=='"': in_str=True
            elif ch in '[{': depth+=1
            elif ch in ']}':
                depth-=1
                if depth==0: return json.loads(src[start:i+1])
    raise ValueError('DATA JSON incomplet')
D=extract_data(html)
subjects=('fr','math','sci','nl')
labels={'fr':'Français','math':'Mathématiques','sci':'Sciences','nl':'Néerlandais'}
rows=[]; total_q=0; total_ch=0; total_skills=0; singleton=[]; duplicate_ids=[]; ids=[]
for sub in subjects:
    for ch in D[sub]['chapters']:
        total_ch+=1; counts={}; names={}
        for q in ch.get('questions',[]):
            total_q+=1
            qid=q.get('taxonomy',{}).get('id') or q.get('id')
            if qid: ids.append(qid)
            cid=q.get('competencyId') or ch.get('competencyId') or ch['id']
            counts[cid]=counts.get(cid,0)+1
            names[cid]=q.get('competencyName') or cid
        for cid,n in counts.items():
            total_skills+=1
            if n<2: singleton.append((sub,ch['id'],cid,n))
            rows.append({'matiere':labels[sub],'chapitre':ch['id'],'competence_id':cid,'competence':names[cid],'questions_distinctes':n,'minimum_requis':2,'statut':'À enrichir' if n<2 else ('Fragile (2 questions)' if n==2 else 'Couverture disponible')})
if len(ids)!=len(set(ids)): duplicate_ids=sorted({x for x in ids if ids.count(x)>1})
with (ROOT/'MATRICE_INDICATEURS_REUSSITE_V16.26.0.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
checks={
 'Version':(Path(ROOT/'VERSION.txt').read_text().strip()=='16.26.0'),
 'Pied de page synchronisé':('Version <strong>16.26.0</strong>' in html),
 'Compteurs étudiant libellés en questions':('questions traitées' in html),
 'Compteur parent libellé en questions':('réussite moyenne par réponse' in html),
 'Badge volume libellé en questions':('Traiter 300 questions.' in html),
 'Badges sans confusion exercice/question':('5 questions sur une même journée' in html and '10 dernières réponses' in html and '5 exercices' not in html),
 'Badges de couverture chapitres libellés comme pratique':('Travailler dans 20 chapitres différents.' in html and 'Travailler dans 30 chapitres différents.' in html),
 'Badge résultats récents libellé en réponses':('10 dernières réponses' in html),
 'Narratif q043 reclassé':('"id":"fr-redaction-q043"' in html and html.count('"competencyId":"fr_redaction_narrer"')>=3),
 'Narratif q044 reclassé':('"id":"fr-redaction-q044"' in html),
 'Narratif q047 conservé':('"id":"fr-redaction-q047"' in html),
 'Fenêtre récente de maîtrise conservée':('const recentRows=rows.slice(-3)' in html),
 'Deux questions distinctes exigées':('distinctQuestionCount>=2' in html),
 'Tentatives minimales configurables':('minAttempts:2' in html and '[2,3].includes(Number(x.minAttempts))' in html),
 'Seuils 75/85 conservés':('[75,85].includes(Number(x.threshold))' in html),
 'Examens exclus du suivi de maîtrise':('&&!a.exam' in html),
 'Validation humaine liée à la dernière tentative':('validationDate>=latestAttemptDate' in html),
 'Pas de singleton de compétence':(len(singleton)==0),
 'Identifiants de question uniques':(len(duplicate_ids)==0),
 'README historique enrichi':('Version 16.26.0' in (ROOT/'README.md').read_text()),
 'CHANGELOG enrichi':('16.26.0' in (ROOT/'CHANGELOG.md').read_text()),
 'Manifeste synchronisé':('"version":"16.26.0"' in (ROOT/'manifest.webmanifest').read_text()),
 'Service worker synchronisé':('cap-ce1d-2027-v16-26-0' in (ROOT/'service-worker.js').read_text()),
}
print(f'Questions={total_q}; chapitres={total_ch}; compétences suivies={total_skills}; singleton={len(singleton)}; IDs dupliqués={len(duplicate_ids)}')
for k,v in checks.items(): print(('PASS' if v else 'FAIL')+' | '+k)
if singleton: print('SINGLETONS:',singleton)
if duplicate_ids: print('DUPLICATES:',duplicate_ids)
if not all(checks.values()): sys.exit(1)
