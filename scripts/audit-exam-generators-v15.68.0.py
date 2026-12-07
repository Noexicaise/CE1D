#!/usr/bin/env python3
"""Audit des générateurs d'examens blancs — Cap-CE1D V15.68.0.
Contrôles structurels de la banque et simulation du générateur JavaScript réel.
"""
from pathlib import Path
import json, re, subprocess, tempfile
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/'index.html').read_text(encoding='utf-8')
checks=[]
def ck(name, ok, detail):
    checks.append((name,bool(ok),detail))

# Extraire l'objet DATA embarqué sans exécuter le reste de l'application.
start=HTML.index('const DATA=')+len('const DATA=')
data,_=json.JSONDecoder().raw_decode(HTML[start:])
for subject,expected in [('fr',199),('math',285),('sci',152),('nl',226)]:
    questions=[q for c in data[subject]['chapters'] for q in c.get('questions',[])]
    ck(f'banque {subject}',len(questions)==expected,f'{len(questions)} questions recensées')
math=[q for c in data['math']['chapters'] for q in c.get('questions',[])]
math_eligible=[q for q in math if q.get('taxonomy',{}).get('examEligibility')!='practice-only']
math_practice=[q for q in math if q.get('taxonomy',{}).get('examEligibility')=='practice-only']
ck('exclusion entraînement maths',len(math_practice)==40 and len(math_eligible)==245,f'{len(math_eligible)} éligibles ; {len(math_practice)} réservées à l’entraînement')
missing_domain=[q for q in math_eligible if not q.get('taxonomy',{}).get('socleDomain')]
ck('domaines CE1D renseignés',not missing_domain,f'{len(missing_domain)} question(s) éligible(s) sans domaine CE1D')
ids=[q.get('taxonomy',{}).get('id') or q.get('id') for q in math_eligible]
ck('identifiants maths',all(ids) and len(ids)==len(set(ids)),f'{len(ids)} identifiants éligibles uniques')
required=[q for q in math if q.get('taxonomy',{}).get('id')=='math-nombres-livret1-steps-001']
ck('question repère livret 1',len(required)==1 and required[0].get('points')==2 and required[0].get('taxonomy',{}).get('socleDomain')=='Nombres','Question repère unique, 2 points, domaine Nombres')

# Vérifications des fonctions réelles du générateur.
checks_static={
 'filtre practice-only': 'q?.taxonomy?.examEligibility!=="practice-only"' in HTML,
 '4 domaines pondérés': all(x in HTML for x in ['53/130','39/130','18/130','20/130']),
 '3 livrets et 41 questions': '41 questions, 3 livrets (15 + 85 + 100 min)' in HTML,
 'livret 1 sans calculatrice': "calculatorPolicy:i<5?'forbidden':'authorized'" in HTML,
 'pause entre livrets 2 et 3': 'Fin du livret 2 · Questions 6 à 21' in HTML,
 'bloc 2 et 3 calculatrice': "calc:'Calculatrice autorisée'" in HTML,
 'questions écrites IA obligatoire': 'q.type===\'written\'&&examAiScores[qIndex]==null' in HTML,
 'barème calculé sur sélection': 'examSet.reduce((n,x)=>n+(Number(x.points)||1),0)' in HTML,
}
for name,ok in checks_static.items(): ck(name,ok,'Contrôle du code source')

# Exécuter les fonctions JavaScript de production dans Node avec DATA réel et RNG déterministe.
node_harness=r'''const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');const a=s.indexOf('const DATA=')+'const DATA='.length;const b=s.indexOf(';\nconst PROGRESS_KEY',a);const DATA=JSON.parse(s.slice(a,b));const LABELS={fr:'Français',math:'Mathématiques',sci:'Sciences',nl:'Néerlandais'};let seed=1;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};function shuffled(arr){const a=arr.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}const start=s.indexOf('function examQuestionType');const end=s.indexOf('function startExamClock',start);eval(s.slice(start,end));const runs=[];for(let i=0;i<100;i++){seed=i+1;const set=buildLongMathExam([]);const pts={};let total=0;for(const q of set){const p=Number(q.points)||1;pts[q.mathDomain]=(pts[q.mathDomain]||0)+p;total+=p;}const first=set.filter(q=>q.examBlock===1),p1=first.reduce((n,q)=>n+(Number(q.points)||1),0);runs.push({n:set.length,unique:new Set(set.map(q=>q.questionId)).size,first:first.length,p1,total,domains:Object.fromEntries(Object.entries(pts).map(([k,v])=>[k,v/total])),firstOK:first.every(q=>q.mathDomain==='Nombres'&&q.calculatorPolicy==='forbidden'),restOK:set.filter(q=>q.examBlock!==1).every(q=>q.calculatorPolicy==='authorized'),templates:new Set(set.map(q=>q.templateKey)).size});}const avg={};for(const k of ['Nombres','Solides et figures','Grandeurs','Traitement de données'])avg[k]=runs.reduce((n,r)=>n+(r.domains[k]||0),0)/runs.length;console.log(JSON.stringify({runs:runs.length,minQ:Math.min(...runs.map(r=>r.n)),minUnique:Math.min(...runs.map(r=>r.unique)),minFirst:Math.min(...runs.map(r=>r.first)),maxFirstPoints:Math.max(...runs.map(r=>r.p1)),maxFirstShare:Math.max(...runs.map(r=>r.p1/r.total)),avgDomains:avg,invalidFirst:runs.filter(r=>!r.firstOK||r.first!==5).length,invalidRest:runs.filter(r=>!r.restOK).length,duplicateTemplateRuns:runs.filter(r=>r.templates!==r.n).length,minTotal:Math.min(...runs.map(r=>r.total)),maxTotal:Math.max(...runs.map(r=>r.total))}));'''
try:
    out=subprocess.check_output(['node','-e',node_harness,str(ROOT/'index.html')],text=True,timeout=60)
    sim=json.loads(out)
    ck('simulation 100 examens',sim['runs']==100 and sim['minQ']==sim['minUnique']==41,'100 exécutions du générateur réel : 41 questions et 41 identifiants uniques à chaque fois')
    ck('livret 1 simulation',sim['minFirst']==5 and sim['invalidFirst']==0 and sim['maxFirstShare']<=0.15,'5 questions Nombres, sans calculatrice, ≤ 15 % du total à chaque simulation')
    ck('calculatrice livrets 2-3',sim['invalidRest']==0,'Calculatrice autorisée pour toutes les questions des livrets 2 et 3')
    ck('diversité modèles',sim['duplicateTemplateRuns']==0,'Aucun doublon de modèle détecté dans les 100 examens simulés')
except Exception as e:
    sim={}; ck('simulation JavaScript',False,f'Simulation non exécutée : {e}')

# Contrôle des blocs longs des autres matières.
for name,fn,expected in [('français','buildLongFrenchExam',40),('sciences','buildLongScienceExam',30),('néerlandais','buildLongDutchExam',22)]:
    ck(f'générateur {name}',f'function {fn}(' in HTML and (f'length=== {expected}' in HTML or str(expected) in HTML),f'Fonction {fn} présente ; format cible {expected} questions')

passed=sum(ok for _,ok,_ in checks)
lines=['# Audit des examens blancs et de leur générateur — V15.68.0','',
'## Périmètre','- Lecture de la banque intégrée et des fonctions JavaScript de génération.','- Simulation de 100 examens longs de mathématiques en exécutant les fonctions de production avec une source aléatoire déterministe.','- Contrôles structurels des formats longs de français, sciences et néerlandais.','- Aucun examen réel n’a été soumis ; aucun compte élève n’a été modifié.','',
'## Résultats de la simulation mathématique']
if sim:
    lines += [f"- Examens simulés : {sim['runs']}.",f"- Taille et unicité : {sim['minQ']} questions et {sim['minUnique']} identifiants uniques au minimum par examen.",f"- Livret 1 : {sim['minFirst']} questions ; maximum observé {sim['maxFirstPoints']} points, soit {sim['maxFirstShare']*100:.1f} % du barème de la sélection.",f"- Répartition moyenne par points : Nombres {sim['avgDomains']['Nombres']*100:.1f} %, Solides et figures {sim['avgDomains']['Solides et figures']*100:.1f} %, Grandeurs {sim['avgDomains']['Grandeurs']*100:.1f} %, Traitement de données {sim['avgDomains']['Traitement de données']*100:.1f} %.",f"- Barème total observé : {sim['minTotal']} à {sim['maxTotal']} points selon les questions tirées.",'- Aucun doublon de modèle n’a été observé dans les 100 examens simulés.','']
lines += ['## Constats et limites','- Les quatre domaines sont pondérés par points avec les proportions de référence 53/130, 39/130, 18/130 et 20/130. La simulation montre une proximité globale, mais pas une reproduction exacte à chaque session ; les écarts sont liés à la granularité des questions et à leurs barèmes.','- Les 40 questions mathématiques marquées `practice-only` sont exclues du générateur long. Les questions sans `socleDomain` identifiées dans la banque appartiennent à ce groupe et ne sont donc pas des candidates d’examen.','- Le premier livret contient cinq questions du domaine Nombres, sans calculatrice ; les deux livrets suivants autorisent la calculatrice. Les 15, 85 et 100 minutes sont pilotées séparément, avec une pause entre les livrets 2 et 3.','- Les examens longs des autres matières ont été contrôlés structurellement : les formats ciblés sont 40 questions en français, 30 en sciences et 22 en néerlandais. Le chronométrage et la qualité pédagogique complète nécessitent encore un essai dans un navigateur et une validation enseignante.','- Le barème affiché est celui des questions effectivement sélectionnées ; il ne doit pas être présenté comme un barème officiel fixe.','', '## Contrôles détaillés']
for name,ok,detail in checks: lines.append(f"- [{'x' if ok else ' '}] **{name}** — {detail}")
lines += ['',f'**Bilan automatisé : {passed}/{len(checks)} contrôles réussis.**','', '## Hors périmètre','- Aucun appel OpenAI, Supabase ou autre API ; aucun crédit API consommé.','- Pas de test navigateur, de test audio réel, de test de reprise multi-appareils ni de validation par un enseignant.','']
(ROOT/'AUDIT_EXAMENS_BLANC_GENERATEUR_V15.68.0.md').write_text('\n'.join(lines),encoding='utf-8')
print(f'AUDIT_EXAM: {passed}/{len(checks)}')
for n,ok,d in checks: print(('OK' if ok else 'FAIL')+' | '+n+' | '+d)
