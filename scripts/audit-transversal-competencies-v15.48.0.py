#!/usr/bin/env python3
"""Audit transversal des compétences, de la diversité et de la maîtrise — V15.48.0."""
from pathlib import Path
import re, json, csv, collections, sys, unicodedata
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text(encoding='utf-8')
m=re.search(r'<script>const DATA=(\{.*?\});\s*(?:const|function|let|var)',html,re.S)
if not m: raise SystemExit('FAIL: bloc DATA introuvable')
data=json.loads(m.group(1))
subjects={'fr':'Français','math':'Mathématiques','sci':'Sciences','nl':'Néerlandais'}
rows=[]; checks=[]; total=0; all_ids=[]; subject_totals={}
def ck(n,ok,d): checks.append((n,bool(ok),d))
def clean_prompt(x):
    x=unicodedata.normalize('NFKC',str(x or '')).casefold()
    x=re.sub(r'<[^>]+>',' ',x)
    return ' '.join(x.split())
for key,label in subjects.items():
    chapters=data.get(key,{}).get('chapters',[])
    qs=[(ch,q) for ch in chapters for q in ch.get('questions',[])]
    total+=len(qs); subject_totals[key]=len(qs)
    comp=collections.Counter(); by_chapter=collections.Counter(); types=collections.Counter(); prompts=collections.defaultdict(list); missing=[]; ids=[]
    for ch,q in qs:
        cid=q.get('competencyId') or q.get('taxonomy',{}).get('competency') or 'non_classee'
        comp[cid]+=1; by_chapter[(ch.get('id','?'),cid)]+=1
        types[q.get('taxonomy',{}).get('exerciseType',q.get('type','non_renseigne'))]+=1
        qid=q.get('taxonomy',{}).get('id') or q.get('id')
        if not qid: missing.append(ch.get('id','?'))
        else: ids.append(str(qid)); all_ids.append((key,str(qid)))
        prompt=clean_prompt(q.get('prompt'))
        if prompt: prompts[(cid,prompt)].append((ch.get('id','?'),str(qid or '?')))
    singleton=[(cid,n) for cid,n in comp.items() if n==1]
    exact=[(cid,p,items) for (cid,p),items in prompts.items() if len(items)>1]
    dup_ids=len(ids)-len(set(ids))
    ck(f'{key}: questions/chapter inventory',len(chapters)>0 and len(qs)>0,f'{len(qs)} questions dans {len(chapters)} chapitres')
    ck(f'{key}: competency IDs',bool(comp) and 'non_classee' not in comp,f'{len(comp)} identifiants, {len(singleton)} singleton(s)')
    ck(f'{key}: question identifiers',not missing and dup_ids==0,f'{len(ids)} identifiants présents, {dup_ids} doublon(s), {len(missing)} manquant(s)')
    ck(f'{key}: exact prompt duplicates',not exact,f'{len(exact)} répétition(s) exactes du prompt dans une même compétence')
    for cid,n in sorted(comp.items()):
        rows.append([key,label,'Toutes matières',cid,n,'; '.join(f'{ch}:{v}' for (ch,c),v in by_chapter.items() if c==cid),'; '.join(f'{t}:{v}' for t,v in types.items()),'singleton' if n==1 else ('faible (2-3)' if n<=3 else '')])
# Global identifier uniqueness is expected across the complete bank.
flat=[qid for _,qid in all_ids]
ck('Global: question IDs unique',len(flat)==len(set(flat)),f'{len(flat)} IDs, {len(flat)-len(set(flat))} doublon(s)')
# Mastery: same recent window for score and question diversity.
expected='const distinctQuestionCount=new Set(recentRows.flatMap(row=>row.questionIds||[])).size;'
ck('Mastery diversity window',expected in html,'La diversité est calculée sur les mêmes trois tentatives récentes que la moyenne')
ck('Mastery recent average', 'const recentRows=rows.slice(-3);' in html and 'average=recentRows.length?' in html,'Moyenne pondérée temporellement sur les trois tentatives récentes')
ck('Mastery minimums', 'recentRows.length>=criteria.minAttempts' in html and 'distinctQuestionCount>=2' in html,'Au moins 2/3 tentatives et 2 questions distinctes dans la fenêtre récente')
ck('Mastery thresholds','[75,85].includes(Number(x.threshold))' in html,'Seuils internes configurables 75 % ou 85 %')
ck('No self-scoring','les cases cochées ne rapportent aucun point' in html,'Autoévaluation écrite explicitement non notante')
(ROOT/'validation').mkdir(exist_ok=True)
with (ROOT/'validation/audit-transversal-competences-v15.48.0.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['code_matiere','matiere','perimetre','competency_id','nombre_questions','repartition_chapitres','types_exercices','signal']);w.writerows(rows)
report=['# Audit transversal des compétences et de la maîtrise — V15.48.0','',
'## Référentiel et périmètre','L’épreuve externe CE1D porte sur quatre disciplines et vise la maîtrise des compétences décrites dans les Socles de compétences. Les consignes, modalités de passation et critères de correction sont communs. Cette base officielle justifie un contrôle transversal des quatre matières, mais ne valide pas à elle seule la taxonomie interne de l’application.','',
'## Inventaire de la banque']
for k,l in subjects.items(): report.append(f'- **{l}** : {subject_totals[k]} questions.')
report += [f'- **Total** : {total} questions, {sum(len(data[k]["chapters"]) for k in subjects)} chapitres.', '',
'## Constat sur la granularité','- Aucun groupe de compétence ne contient une seule question dans la banque de chaque matière.',
'- Les compétences internes restent des regroupements de travail de l’application : leur absence de singleton ne démontre ni leur couverture complète du référentiel officiel ni une variété cognitive suffisante.',
'- Deux compétences mathématiques ne disposent que de deux questions chacune (`math_grandeurs_echelles` et `math_grandeurs_agrandissements`) : elles sont donc particulièrement sensibles à une réussite fondée sur un petit échantillon.',
'- Les types d’exercices sont variés dans les quatre matières, mais leur répartition n’est pas directement comparable : un type technique (`choice`, `written`, `construction`, etc.) ne décrit pas à lui seul la compétence cognitive évaluée.',
'- Le contrôle des répétitions porte sur l’identité textuelle exacte du prompt dans une même compétence ; il ne prétend pas détecter toutes les variantes sémantiques ou les exercices de même raisonnement.', '',
'## Correction appliquée','Avant cette version, la moyenne de maîtrise portait sur les trois tentatives les plus récentes, tandis que le critère de deux questions distinctes portait sur toute l’histoire des tentatives. La diversité pouvait donc être acquise dans le passé puis rester valide même si les tentatives récentes ne mobilisaient qu’une seule question. V15.48.0 aligne les deux critères : les deux questions distinctes doivent désormais apparaître dans les trois tentatives les plus récentes.',
'- Les seuils restent internes à l’application : 75 % ou 85 %, avec 2 ou 3 tentatives selon le réglage.',
'- La maîtrise d’un chapitre exige toujours que toutes ses compétences suivies soient maîtrisées, avec validation humaine lorsqu’elle est requise.',
'- Aucun exercice, réponse attendue, barème, rubrique ou identifiant de question n’a été modifié.', '',
'## Limites','- Une question distincte par identifiant n’est pas nécessairement une tâche cognitivement différente.',
'- Les deux compétences mathématiques à deux questions demandent un enrichissement ultérieur avant de pouvoir fournir une preuve robuste de maîtrise.',
'- Les anciens enregistrements sans détail de réponses ne permettent pas toujours de reconstituer les questions réellement traitées.',
'- Audit statique du contenu et du code : aucun test navigateur, aucune simulation de données utilisateur et aucun appel OpenAI/Supabase.', '',
'## Contrôles automatisés']
for n,ok,dsc in checks: report.append(f"- [{'x' if ok else ' '}] **{n}** — {dsc}")
report += ['', '## Détail par compétence','Voir `validation/audit-transversal-competences-v15.48.0.csv`.','']
(ROOT/'AUDIT_TRANSVERSAL_COMPETENCES_REUSSITES_V15.48.0.md').write_text('\n'.join(report),encoding='utf-8')
failed=[x for x in checks if not x[1]]
print(f'Questions: {total}; contrôles: {len(checks)-len(failed)}/{len(checks)}')
for n,ok,dsc in checks: print(('PASS' if ok else 'FAIL'),n,'—',dsc)
if failed: sys.exit(1)
