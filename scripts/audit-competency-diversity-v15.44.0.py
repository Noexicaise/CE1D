#!/usr/bin/env python3
from pathlib import Path
import re,json,csv,sys,collections
ROOT=Path(__file__).resolve().parents[1]
CURRENT_VERSION=(ROOT/"VERSION.txt").read_text().strip()
if CURRENT_VERSION != "15.44.0":
    print(f"SKIP — audit historique V15.44.0 non applicable à la version {CURRENT_VERSION}; voir audit-math-competency-crosswalk-v15.45.0.py.")
    raise SystemExit(0)
html=(ROOT/"index.html").read_text()
m=re.search(r"const DATA\s*=\s*(\{.*?\});\s*(?:const|function)",html,re.S)
if not m: raise SystemExit("DATA introuvable")
data=json.loads(m.group(1))
checks=[]
def check(name,ok,detail): checks.append((name,bool(ok),detail))
fn=html[html.index("function trackedSkillCompetencies"):html.index("\nconst SUBJECT_KEYS",html.index("function trackedSkillCompetencies"))]
check("two distinct question guard","distinctQuestionCount>=2" in fn and "diversityEnough&&average>=criteria.threshold" in fn,"La réussite exige deux questions distinctes")
check("attempt minimum","recentRows.length>=criteria.minAttempts" in fn,"Le nombre minimal de tentatives reste exigé")
check("recent weighted score","recentRows.length?Math.round(recentRows.reduce" in fn,"Moyenne pondérée des trois tentatives les plus récentes")
check("exam exclusion",'&&!a.exam' in fn,"Les examens blancs ne certifient pas les compétences de pratique")
check("question identity stored twice",html.count("questionId:String(q.taxonomy?.id||q.id||`${currentChapter.id}:${item.index}`)")>=2,"Identifiant enregistré dans les réponses QCM et écrites")
check("legacy question identity fallback","source?.taxonomy?.id||source?.id" in fn,"Les anciennes réponses avec questionIndex peuvent retrouver l'identifiant de la banque")
check("chapter requires all skills","skills.every(x=>x.mastered)" in html,"Un chapitre suivi par compétences n'est confirmé que si toutes le sont")
check("UI explains diversity","au moins deux questions distinctes" in html and "Diversité insuffisante" in html,"La règle et les blocages sont visibles dans l'espace parent")
rows=[]
totals=collections.defaultdict(lambda:{"chapters":0,"questions":0,"skills":0,"single":0,"missing":0})
for subject in ["fr","math","sci","nl"]:
 for ch in data[subject].get("chapters",[]):
  totals[subject]["chapters"]+=1
  skillmap=collections.defaultdict(list)
  for qi,q in enumerate(ch.get("questions",[])):
   totals[subject]["questions"]+=1
   cid=q.get("competencyId")
   if not cid: totals[subject]["missing"]+=1; cid="__MISSING__"
   qid=str(q.get("taxonomy",{}).get("id") or q.get("id") or f"{ch.get('id')}:{qi}")
   skillmap[cid].append((qid,q.get("competencyName") or "Compétence"))
  for cid,items in skillmap.items():
   unique=len({x[0] for x in items})
   name=items[0][1]
   totals[subject]["skills"]+=1
   if unique<2: totals[subject]["single"]+=1
   rows.append([subject,ch.get("id"),ch.get("title"),cid,name,len(items),unique,"NON CERTIFIABLE AUTOMATIQUEMENT" if unique<2 else "Diversité minimale disponible", "2 questions distinctes + 2/3 tentatives + seuil 75/85 %"])
check("four CE1D subjects",set(totals)=={"fr","math","sci","nl"},"Français, mathématiques, sciences et néerlandais couverts")
check("competency IDs complete",sum(x["missing"] for x in totals.values())==0,"Chaque question possède un competencyId")
check("seven one-question math skills",totals["math"]["single"]==7,"Les sept compétences mathématiques à question unique sont signalées")
check("no single-question skills in other subjects",sum(totals[x]["single"] for x in ["fr","sci","nl"])==0,"Aucune compétence à question unique dans les trois autres matières")
(ROOT/"validation").mkdir(exist_ok=True)
with (ROOT/"validation/audit-diversite-competences-v15.44.0.csv").open("w",newline="",encoding="utf-8-sig") as f:
 w=csv.writer(f,delimiter=";");w.writerow(["Matière","ID chapitre","Chapitre","ID compétence","Libellé compétence","Questions associées","Questions distinctes","Diagnostic","Condition de confirmation"]);w.writerows(rows)
report=["# Audit pédagogique des réussites et compétences — V15.44.0","","## Périmètre et prudence","Audit statique des 4 matières, 35 chapitres et compétences dérivées des questions de la banque. Il contrôle l'identification des compétences, la diversité des preuves d'apprentissage et les conditions de confirmation. Il ne prétend pas certifier l'équivalence de chaque libellé interne avec une formulation officielle du Socle de compétences : cette validation doit être faite avec les référentiels disciplinaires et les consignes officielles applicables au CE1D.","","## Référentiel externe","La page officielle des Jurys CE1D présente quatre épreuves externes certificatives : français, mathématiques, sciences et langues modernes ; elle renvoie aux programmes et consignes spécifiques de chaque matière. La circulaire 9668 précise que ces épreuves portent sur la maîtrise des compétences décrites dans le référentiel Socles de compétences. L'application suit bien ces quatre domaines d'épreuves, mais son vocabulaire de compétences reste une taxonomie pédagogique interne à confronter ligne par ligne aux documents officiels.","","## Défaut corrigé","Avant V15.44.0, une compétence pouvait être confirmée avec plusieurs tentatives portant toujours sur la même question. Les tentatives successives mesuraient alors surtout la répétition et la mémorisation de cet item, pas le transfert vers une autre situation.","","## Nouvelle règle","- Au moins deux tentatives non-examen (réglage parent : 2 ou 3).","- Au moins deux questions distinctes rattachées à la compétence, quel que soit le nombre de répétitions.","- Seuil de points conservé : 75 % ou 85 %, sur les trois tentatives les plus récentes, pondérées en faveur des plus récentes.","- Toutes les compétences d'un chapitre doivent être confirmées pour confirmer le chapitre.","- Les réponses écrites continuent d'utiliser les points attribués par le correcteur IA ; l'autoévaluation ne contribue pas au score.","- Les examens blancs ne certifient pas directement la maîtrise en entraînement.","","## Constat sur la banque",""]
for subj,x in totals.items(): report.append(f"- **{subj}** : {x['chapters']} chapitres, {x['questions']} questions, {x['skills']} compétences ; {x['single']} compétence(s) avec une seule question associée.")
report += ["","Sept compétences mathématiques n'ont qu'une question associée dans la banque. Elles ne peuvent donc pas obtenir automatiquement une confirmation fondée sur deux questions distinctes. C'est volontaire : il vaut mieux signaler un manque de variété que présenter une compétence comme maîtrisée sur une seule question répétée.","","## Limites de l'audit","- Les identifiants et libellés de compétence proviennent de la taxonomie interne des questions.","- Les correspondances précises entre ces libellés et les attendus détaillés du Socle CE1D ne sont pas déclarées officiellement validées par cet audit.","- La quantité de questions distinctes ne garantit pas à elle seule une diversité cognitive suffisante : il faudra aussi examiner les tâches, contextes, niveaux de difficulté et formats de réponse.","- La validation humaine demeure nécessaire pour les productions orales/écrites ou les compétences que le chapitre signale comme nécessitant un regard adulte.","","## Contrôles automatisés",""]
for n,ok,d in checks: report.append(f"- [{'x' if ok else ' '}] **{n}** — {d}")
report += ["","## Détail par compétence","Voir `validation/audit-diversite-competences-v15.44.0.csv`.",""]
(ROOT/"AUDIT_PEDAGOGIQUE_DIVERSITE_COMPETENCES_V15.44.0.md").write_text("\n".join(report),encoding="utf-8")
for n,ok,d in checks: print(("OK" if ok else "ECHEC"),n)
print(f"Contrôles : {sum(ok for _,ok,_ in checks)}/{len(checks)}")
if not all(ok for _,ok,_ in checks): sys.exit(1)
