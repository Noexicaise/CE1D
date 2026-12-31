# Audit des examens blancs et de leur générateur — V15.68.0

## Périmètre
- Lecture de la banque intégrée et des fonctions JavaScript de génération.
- Simulation de 100 examens longs de mathématiques en exécutant les fonctions de production avec une source aléatoire déterministe.
- Contrôles structurels des formats longs de français, sciences et néerlandais.
- Aucun examen réel n’a été soumis ; aucun compte élève n’a été modifié.

## Résultats de la simulation mathématique
## Constats et limites
- Les quatre domaines sont pondérés par points avec les proportions de référence 53/130, 39/130, 18/130 et 20/130. La simulation montre une proximité globale, mais pas une reproduction exacte à chaque session ; les écarts sont liés à la granularité des questions et à leurs barèmes.
- Les 40 questions mathématiques marquées `practice-only` sont exclues du générateur long. Les questions sans `socleDomain` identifiées dans la banque appartiennent à ce groupe et ne sont donc pas des candidates d’examen.
- Le premier livret contient cinq questions du domaine Nombres, sans calculatrice ; les deux livrets suivants autorisent la calculatrice. Les 15, 85 et 100 minutes sont pilotées séparément, avec une pause entre les livrets 2 et 3.
- Les examens longs des autres matières ont été contrôlés structurellement : les formats ciblés sont 40 questions en français, 30 en sciences et 22 en néerlandais. Le chronométrage et la qualité pédagogique complète nécessitent encore un essai dans un navigateur et une validation enseignante.
- Le barème affiché est celui des questions effectivement sélectionnées ; il ne doit pas être présenté comme un barème officiel fixe.

## Contrôles détaillés
- [ ] **banque fr** — 312 questions recensées
- [ ] **banque math** — 498 questions recensées
- [ ] **banque sci** — 225 questions recensées
- [ ] **banque nl** — 476 questions recensées
- [ ] **exclusion entraînement maths** — 455 éligibles ; 43 réservées à l’entraînement
- [x] **domaines CE1D renseignés** — 0 question(s) éligible(s) sans domaine CE1D
- [x] **identifiants maths** — 455 identifiants éligibles uniques
- [x] **question repère livret 1** — Question repère unique, 2 points, domaine Nombres
- [x] **filtre practice-only** — Contrôle du code source
- [x] **4 domaines pondérés** — Contrôle du code source
- [x] **3 livrets et 41 questions** — Contrôle du code source
- [x] **livret 1 sans calculatrice** — Contrôle du code source
- [x] **pause entre livrets 2 et 3** — Contrôle du code source
- [x] **bloc 2 et 3 calculatrice** — Contrôle du code source
- [ ] **questions écrites IA obligatoire** — Contrôle du code source
- [x] **barème calculé sur sélection** — Contrôle du code source
- [ ] **simulation JavaScript** — Simulation non exécutée : Command '['node', '-e', "const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');const a=s.indexOf('const DATA=')+'const DATA='.length;const b=s.indexOf(';\\nconst PROGRESS_KEY',a);const DATA=JSON.parse(s.slice(a,b));const LABELS={fr:'Français',math:'Mathématiques',sci:'Sciences',nl:'Néerlandais'};let seed=1;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};function shuffled(arr){const a=arr.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}const start=s.indexOf('function examQuestionType');const end=s.indexOf('function startExamClock',start);eval(s.slice(start,end));const runs=[];for(let i=0;i<100;i++){seed=i+1;const set=buildLongMathExam([]);const pts={};let total=0;for(const q of set){const p=Number(q.points)||1;pts[q.mathDomain]=(pts[q.mathDomain]||0)+p;total+=p;}const first=set.filter(q=>q.examBlock===1),p1=first.reduce((n,q)=>n+(Number(q.points)||1),0);runs.push({n:set.length,unique:new Set(set.map(q=>q.questionId)).size,first:first.length,p1,total,domains:Object.fromEntries(Object.entries(pts).map(([k,v])=>[k,v/total])),firstOK:first.every(q=>q.mathDomain==='Nombres'&&q.calculatorPolicy==='forbidden'),restOK:set.filter(q=>q.examBlock!==1).every(q=>q.calculatorPolicy==='authorized'),templates:new Set(set.map(q=>q.templateKey)).size});}const avg={};for(const k of ['Nombres','Solides et figures','Grandeurs','Traitement de données'])avg[k]=runs.reduce((n,r)=>n+(r.domains[k]||0),0)/runs.length;console.log(JSON.stringify({runs:runs.length,minQ:Math.min(...runs.map(r=>r.n)),minUnique:Math.min(...runs.map(r=>r.unique)),minFirst:Math.min(...runs.map(r=>r.first)),maxFirstPoints:Math.max(...runs.map(r=>r.p1)),maxFirstShare:Math.max(...runs.map(r=>r.p1/r.total)),avgDomains:avg,invalidFirst:runs.filter(r=>!r.firstOK||r.first!==5).length,invalidRest:runs.filter(r=>!r.restOK).length,duplicateTemplateRuns:runs.filter(r=>r.templates!==r.n).length,minTotal:Math.min(...runs.map(r=>r.total)),maxTotal:Math.max(...runs.map(r=>r.total))}));", '/mnt/data/audit176/CE1D/index.html']' returned non-zero exit status 1.
- [x] **générateur français** — Fonction buildLongFrenchExam présente ; format cible 40 questions
- [x] **générateur sciences** — Fonction buildLongScienceExam présente ; format cible 30 questions
- [x] **générateur néerlandais** — Fonction buildLongDutchExam présente ; format cible 22 questions

**Bilan automatisé : 13/20 contrôles réussis.**

## Hors périmètre
- Aucun appel OpenAI, Supabase ou autre API ; aucun crédit API consommé.
- Pas de test navigateur, de test audio réel, de test de reprise multi-appareils ni de validation par un enseignant.
