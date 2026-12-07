#!/usr/bin/env python3
"""Audit statique des indicateurs de réussite Cap-CE1D V16.12.0."""
from pathlib import Path
import json, csv, re, sys
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text(encoding='utf-8')
marker='const DATA='
i=html.index(marker)+len(marker); start=html.index('{',i); depth=0; quoted=False; escaped=False; end=None
for pos,ch in enumerate(html[start:],start):
    if quoted:
        if escaped: escaped=False
        elif ch=='\\': escaped=True
        elif ch=='"': quoted=False
    else:
        if ch=='"': quoted=True
        elif ch=='{': depth+=1
        elif ch=='}':
            depth-=1
            if depth==0: end=pos+1; break
if end is None: raise SystemExit('DATA JSON non fermé')
data=json.loads(html[start:end])
subjects={'fr':'Français','math':'Mathématiques','sci':'Sciences','nl':'Néerlandais'}
rows=[]; total_questions=0; singleton=[]
for key,label in subjects.items():
    for chapter in data[key]['chapters']:
        counts={}
        for q in chapter.get('questions',[]):
            cid=q.get('competencyId') or 'math_skill_general'
            counts[cid]=counts.get(cid,0)+1
        total_questions+=len(chapter.get('questions',[]))
        small=[(cid,n) for cid,n in counts.items() if n<2]
        for cid,n in small: singleton.append((label,chapter['title'],cid,n))
        rows.append({'matiere':label,'chapitre':chapter['title'],'id_chapitre':chapter['id'],'questions':len(chapter.get('questions',[])),'competences_suivies':len(counts),'competences_avec_moins_de_2_questions':len(small),'detail_competences_limitees':'; '.join(f'{cid} ({n})' for cid,n in small) or '—','validation_humaine_requise':bool(chapter.get('requiresHumanReview'))})
with (ROOT/'MATRICE_AUDIT_REUSSITES_V16.12.0.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter=';');w.writeheader();w.writerows(rows)
# Structural assertions for the current mastery rule and known UI labels.
checks={
 'window_recent_three':'const recentRows=rows.slice(-3)' in html,
 'weighted_recent_average':'(i+1)' in html,
 'two_distinct_questions':'distinctQuestionCount>=2' in html,
 'date_sorted_skill_attempts':'.sort((a,b)=>(Date.parse(a.date||"")||0)-(Date.parse(b.date||"")||0))' in html,
 'date_sorted_exams':'getExamAttempts(p).slice().sort' in html,
 'single_exam_label_not_certification':'Bon résultat à un examen blanc' in html and 'ne suffit pas à certifier' in html,
 'mastery_badge_uses_confirmed_chapters':'masteredChapters>=10' in html,
 'human_validation_gate':'requiresHumanReview&&!humanValidated' in html,
}
if not all(checks.values()):
    print('ECHEC',checks);sys.exit(1)
print(json.dumps({'chapters':len(rows),'questions':total_questions,'singleton_skill_groups':len(singleton),'singletons':singleton,'checks':checks},ensure_ascii=False,indent=2))
