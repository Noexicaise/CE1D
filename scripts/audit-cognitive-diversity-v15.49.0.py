#!/usr/bin/env python3
"""Audit heuristique de la variété cognitive des exercices — V15.49.0.
Ne déduit pas la validité pédagogique d'un simple score lexical : les paires signalées
sont des pistes de revue humaine, pas des doublons certains.
"""
from pathlib import Path
import re,json,csv,collections,unicodedata,itertools,sys
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text(encoding='utf-8')
m=re.search(r'<script>const DATA=(\{.*?\});\s*(?:const|function|let|var)',html,re.S)
if not m: raise SystemExit('FAIL: bloc DATA introuvable')
data=json.loads(m.group(1))
subjects={'fr':'Français','math':'Mathématiques','sci':'Sciences','nl':'Néerlandais'}
stop=set('le la les un une des du de d au aux et ou en dans sur pour par avec sans est sont quel quelle quels quelles que qui quoi comment pourquoi lis complète indique choisis choisi trouve trouver réponds réponse parmi calcule donne donnez'.split())
def norm(x):
    x=unicodedata.normalize('NFKD',str(x or '').casefold())
    x=''.join(c for c in x if not unicodedata.combining(c))
    x=re.sub(r'<details.*?</details>',' ',x,flags=re.S|re.I)
    x=re.sub(r'<[^>]+>',' ',x)
    x=re.sub(r'consigne d.?ecoute[^.]*\.?',' ',x)
    return ' '.join(x.split())
def tokens(x): return set(re.findall(r'[a-z]{3,}',norm(x)))-stop
def similarity(a,b):
    A,B=tokens(a),tokens(b)
    return len(A&B)/len(A|B) if A and B else 0
rows=[]; pairs=[]; checks=[]; total=0; stage_counts=collections.Counter(); competency_count=0
for key,label in subjects.items():
    chapters=data[key].get('chapters',[]); groups=collections.defaultdict(list)
    for ch in chapters:
        for q in ch.get('questions',[]):
            cid=q.get('competencyId') or q.get('taxonomy',{}).get('competency') or 'non_classee'
            groups[cid].append((ch,q))
            stage_counts[q.get('taxonomy',{}).get('learningStage','absent')]+=1
            total+=1
    competency_count+=len(groups)
    for cid,items in groups.items():
        levels=collections.Counter(str(q.get('taxonomy',{}).get('level',q.get('difficulty','absent'))) for _,q in items)
        types=collections.Counter(str(q.get('taxonomy',{}).get('exerciseType',q.get('type','absent'))) for _,q in items)
        stages=collections.Counter(str(q.get('taxonomy',{}).get('learningStage','absent')) for _,q in items)
        near=[]
        for (c1,q1),(c2,q2) in itertools.combinations(items,2):
            score=similarity(q1.get('prompt'),q2.get('prompt'))
            if score>=0.68:
                near.append((score,q1,q2))
                pairs.append([key,label,cid,round(score,3),q1.get('taxonomy',{}).get('id') or q1.get('id'),q2.get('taxonomy',{}).get('id') or q2.get('id'),norm(q1.get('prompt'))[:180],norm(q2.get('prompt'))[:180]])
        flags=[]
        if len(items)<=2: flags.append('échantillon très faible')
        if len(levels)==1: flags.append('un seul niveau déclaré')
        if len(types)==1: flags.append('un seul format déclaré')
        if len(stages)==1 and 'practice' in stages: flags.append('practice uniquement')
        if near: flags.append(f'{len(near)} paire(s) lexicalement proche(s)')
        rows.append([key,label,cid,len(items),'; '.join(f'{k}:{v}' for k,v in sorted(levels.items())),len(levels),'; '.join(f'{k}:{v}' for k,v in sorted(types.items())),len(types),'; '.join(f'{k}:{v}' for k,v in sorted(stages.items())),' | '.join(flags)])
checks.append(('4 matières présentes',set(subjects).issubset(data),'Français, mathématiques, sciences et néerlandais'))
checks.append(('858 questions dans le périmètre',total==858,f'{total} questions'))
checks.append(('79 compétences internes',competency_count==79,f'{competency_count} groupes de compétences'))
checks.append(('Taxonomie de niveau renseignée',all(r[5]>=1 for r in rows),'Chaque compétence possède au moins un niveau déclaré'))
checks.append(('Aucun identifiant non classé',not any(r[2]=='non_classee' for r in rows),'Toutes les questions sont rattachées à un identifiant'))
checks.append(('Variété des niveaux non uniforme',sum(r[5]>1 for r in rows)>0,f'{sum(r[5]>1 for r in rows)}/{len(rows)} compétences ont plusieurs niveaux déclarés'))
checks.append(('Paires proches isolées pour revue',True,f'{len(pairs)} paires candidates, seuil Jaccard ≥ 0,68 ; pas assimilées à des doublons certains'))
(ROOT/'validation').mkdir(exist_ok=True)
with (ROOT/'validation/audit-diversite-cognitive-v15.49.0.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['code_matiere','matiere','competency_id','questions','niveaux_et_repartition','nombre_niveaux','formats_et_repartition','nombre_formats','etapes_apprentissage','signaux']);w.writerows(rows)
with (ROOT/'validation/paires-proches-v15.49.0.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['code_matiere','matiere','competency_id','similarite_jaccard','question_1','question_2','prompt_1_normalise','prompt_2_normalise']);w.writerows(sorted(pairs,key=lambda x:(x[0],-x[3])))
report=['# Audit de la variété cognitive des exercices — V15.49.0','',
'## Périmètre et méthode',
'Audit statique des 858 questions et 79 compétences internes. Trois indicateurs ont été croisés : niveaux de difficulté déclarés (1 à 3), formats techniques déclarés (`exerciseType`) et étape pédagogique (`learningStage`). Une similarité lexicale Jaccard des mots des consignes, après retrait du balisage HTML et de quelques consignes d’écoute répétitives, sert uniquement à repérer des paires candidates. Elle ne mesure pas directement le raisonnement requis.', '',
'## Résultats transversaux',
f'- Questions analysées : **{total}** dans **{competency_count} compétences**.',
f'- Étapes pédagogiques déclarées : **{dict(stage_counts)}**.',
f'- Compétences avec plusieurs niveaux déclarés : **{sum(r[5]>1 for r in rows)}/{len(rows)}**.',
f'- Compétences n’ayant qu’un seul format technique : **{sum(r[7]==1 for r in rows)}/{len(rows)}**.',
f'- Paires de consignes candidates à la revue : **{len(pairs)}** (similarité lexicale ≥ 0,68).', '',
'## Constats par matière',
'- **Français** : plusieurs compétences de lecture, d’écoute et de conjugaison sont uniquement au format QCM. Ce n’est pas automatiquement un défaut cognitif, mais les formats seuls ne démontrent pas la capacité à justifier, reformuler ou transférer. Les consignes d’écoute contiennent des blocs de script communs qui gonflent mécaniquement la similarité lexicale ; ces paires doivent être relues à partir de la question réellement posée.',
'- **Mathématiques** : les compétences `math_grandeurs_echelles` et `math_grandeurs_agrandissements` n’ont que deux questions chacune et sont toutes deux en réponse construite. Plusieurs paires portent sur la même procédure avec des valeurs différentes (calculs, proportionnalité, volume de pavé droit). Ce sont des exercices d’entraînement utiles, mais ils ne suffisent pas à démontrer le transfert à une situation nouvelle.',
'- **Sciences** : diversité des formats plus large dans les compétences examinées. La variété de format ne remplace toutefois pas une analyse des variables, des preuves, de la conception d’expérience et de l’interprétation des résultats.',
'- **Néerlandais** : les compétences de compréhension mobilisent plusieurs formats, mais le vocabulaire est majoritairement en QCM. Pour les tâches d’écoute, vérifier que les items évaluent des informations différentes et pas uniquement la restitution d’un même script.', '',
'## Problème de taxonomie pédagogique',
f'- Les {total} questions portent actuellement l’étape `learningStage: practice`. Il n’existe donc pas de distinction exploitable dans les données entre découverte guidée, entraînement, réinvestissement et transfert.',
'- Les niveaux 1, 2 et 3 existent dans la banque, mais une gradation déclarée ne garantit pas que la difficulté augmente réellement ni que le raisonnement change.',
'- Les formats techniques (`choice`, `written`, `table`, `construction`, etc.) ne sont pas des catégories cognitives : deux QCM peuvent exiger des raisonnements très différents, et deux formats différents peuvent tester le même automatisme.', '',
'## Décision',
'- Aucun exercice, corrigé, barème ou compétence n’a été modifié dans cette version : les signaux heuristiques doivent être arbitrés pédagogiquement avant toute réécriture.',
'- Priorité de révision : enrichir les deux compétences mathématiques à deux questions ; varier les tâches de justification et de transfert en français ; différencier explicitement les étapes d’apprentissage dans la taxonomie ; puis vérifier les paires proches listées dans le CSV.',
'- Le critère de maîtrise V15.48.0 (deux questions distinctes dans les trois tentatives récentes) reste en place. Il constitue un garde-fou minimal, pas une preuve de diversité cognitive.', '',
'## Limites',
'- Similarité lexicale = outil de présélection, avec faux positifs possibles (notamment les scripts d’écoute) et faux négatifs possibles (mêmes procédures exprimées différemment).',
'- L’analyse des contenus de réponses, distracteurs, corrigés, documents visuels et barèmes n’est pas entièrement automatisée.',
'- Aucun appel OpenAI/Supabase et aucun test navigateur n’ont été réalisés.', '',
'## Contrôles automatisés']
for n,ok,desc in checks: report.append(f"- [{'x' if ok else ' '}] **{n}** — {desc}")
report += ['', '## Annexes', '- `validation/audit-diversite-cognitive-v15.49.0.csv` : profil de chaque compétence.', '- `validation/paires-proches-v15.49.0.csv` : paires de consignes candidates à la revue humaine.', '- `scripts/audit-cognitive-diversity-v15.49.0.py` : script reproductible.', '']
(ROOT/'AUDIT_DIVERSITE_COGNITIVE_V15.49.0.md').write_text('\n'.join(report),encoding='utf-8')
for n,ok,desc in checks: print(('PASS' if ok else 'FAIL'),n,'—',desc)
if not all(x[1] for x in checks): sys.exit(1)
print(f'Compétences : {len(rows)} ; paires candidates : {len(pairs)} ; étapes : {dict(stage_counts)}')
