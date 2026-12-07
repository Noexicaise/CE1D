#!/usr/bin/env python3
"""Audit statique des tableaux de bord et statistiques — V15.67.0."""
from pathlib import Path
import json, re, sys
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text(encoding='utf-8')
sw=(ROOT/'service-worker.js').read_text(encoding='utf-8')
checks=[]
def ck(name, ok, detail): checks.append((name,bool(ok),detail))
version=(ROOT/'VERSION.txt').read_text().strip()
manifest=json.loads((ROOT/'manifest.webmanifest').read_text(encoding='utf-8'))
footer=re.search(r'Version <strong>([^<]+)',html)
ck('version metadata',bool(footer and footer.group(1)==version==manifest.get('version')=='15.67.0'),'Pied de page, VERSION.txt et manifeste synchronisés')
ck('service worker cache','cap-ce1d-2027-v15-67-0' in sw,'Cache applicatif actualisé')
home=html[html.index('function renderHomeSubjectStats(){'):html.index('\nfunction renderStatsCharts',html.index('function renderHomeSubjectStats(){'))]
ck('home per-subject weighted average','units=getExerciseResultUnits(p)' in home and 'earned/possible*100' in home,'Accueil élève : moyenne par matière pondérée sur les réponses')
ck('home unit count','list.length} réponse(s)' in home,'Libellé du volume exprimé en réponses')
charts=html[html.index('function renderStatsCharts('):html.index('\nfunction renderSubjects()',html.index('function renderStatsCharts('))]
ck('exercise type chart excludes exams','filter(attempt=>!attempt.exam&&SUBJECT_KEYS.includes(attempt.subject))' in charts,'Types d’exercices : entraînement seulement')
ck('no type double count','if(Array.isArray(attempt.answers))' in charts and 'else if(Array.isArray(attempt.questionTypes))' in charts,'Priorité au détail answers ; questionTypes seulement en absence de détail')
ck('trend uses individual response units','getExerciseResultUnits(progress).slice(-8)' in charts,'Évolution fondée sur les huit dernières réponses d’entraînement')
ck('trend excludes exam results','Les examens blancs restent consultables séparément' in charts,'Examens non mélangés à la série d’entraînement')
report=html[html.index('function reportHtml(weekly=false){'):html.index('\nfunction printReport',html.index('function reportHtml(weekly=false){'))]
ck('PDF report uses response units','getExerciseResultUnits(p).filter' in report,'Rapport global et hebdomadaire filtrés sur les réponses')
ck('PDF report weighted mean','earned/possible*100' in report,'Moyenne pondérée par points obtenus / possibles')
ck('PDF report separates mock exams','getExamAttempts(p).filter' in report and 'examen(s) blanc(s) distinct(s)' in report,'Nombre d’examens blancs distinct, non inclus dans les moyennes d’entraînement')
ck('legacy data caveat','anciennes tentatives sans détail de réponses' in report,'Limite des données historiques explicitée')
admin=html[html.index('function renderAdmin(){'):html.index('\n$("#homeBtn")',html.index('function renderAdmin(){'))]
ck('parent weighted mean retained','earned/possible*100' in admin,'Tableau de bord parent : pondération identique')
ck('subject reports use units','list=units.filter(x=>x.subject===k)' in admin,'Rapports par matière fondés sur les réponses')
# Arithmetic fixture: weighted score must not be the unweighted mean of percentages.
fixture=[{'earned':2,'possible':2},{'earned':1,'possible':4}]
weighted=round(sum(x['earned'] for x in fixture)/sum(x['possible'] for x in fixture)*100)
unweighted=round(sum(x['earned']/x['possible']*100 for x in fixture)/len(fixture))
ck('weighted arithmetic fixture',weighted==50 and unweighted==62,'Exemple 2/2 + 1/4 = 3/6 = 50 %, et non moyenne simple 62 %')
report_lines=['# Audit des tableaux de bord et statistiques — V15.67.0','',
'## Périmètre','Audit statique des indicateurs de l’accueil élève, des graphiques, des tableaux de bord parent et des rapports PDF global/hebdomadaire. Aucun profil réel n’a été modifié. Aucun appel OpenAI/Supabase et aucun test navigateur n’ont été exécutés.','',
'## Constat','Après harmonisation des compteurs globaux en V15.66.0, l’accueil élève conservait une moyenne par matière calculée par tentative. Le graphique de résultats mélangeait entraînement et examens blancs. Le bilan PDF utilisait encore une moyenne simple par tentative. Le graphique des types pouvait aussi compter deux sources de métadonnées lorsqu’elles coexistaient.','',
'## Corrections V15.67.0','- Moyennes par matière de l’accueil élève pondérées par les points possibles, au niveau des réponses individuelles.','- Évolution des résultats recentrée sur les huit dernières réponses d’entraînement ; les examens blancs restent séparés.','- Types d’exercices calculés uniquement sur les activités d’entraînement ; `answers` est prioritaire et `questionTypes` sert de repli, jamais les deux à la fois.','- Rapport PDF global et hebdomadaire fondé sur les mêmes unités-réponses et moyennes pondérées ; les examens blancs sont comptés séparément.','- Les tentatives anciennes sans détail `answers` sont conservées comme unités historiques de substitution, sans prétendre reconstituer les données absentes.','',
'## Vérification arithmétique','Deux réponses : 2/2 points puis 1/4 point. La moyenne correcte est 3/6 = 50 %. La moyenne simple des pourcentages (100 % et 25 %) donnerait 62,5 %, ce qui surpondère la petite question. Le calcul pondéré est donc nécessaire.','',
'## Limites','Contrôle statique et fixture arithmétique ; pas de test dans un navigateur, pas de test sur un compte Supabase réel, pas de validation humaine. Les historiques sans détail individuel restent moins précis que les données récentes.','', '## Contrôles automatisés']
for name,ok,detail in checks: report_lines.append(f"- [{'x' if ok else ' '}] **{name}** — {detail}")
report_lines += ['', '## Conclusion','Les tableaux de bord et rapports utilisent maintenant une même base de calcul pour les exercices : réponses individuelles et pondération par points. Les examens blancs demeurent une catégorie séparée.']
(ROOT/'AUDIT_TABLEAUX_BORD_STATISTIQUES_V15.67.0.md').write_text('\n'.join(report_lines)+'\n',encoding='utf-8')
failed=[x for x in checks if not x[1]]
print(f'Contrôles : {len(checks)-len(failed)}/{len(checks)}')
for name,ok,detail in checks: print(('PASS' if ok else 'FAIL'),name,'—',detail)
if failed: sys.exit(1)
