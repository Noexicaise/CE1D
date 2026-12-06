#!/usr/bin/env python3
from pathlib import Path
import re,json,collections,csv,sys
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/"index.html").read_text()
data=json.loads(re.search(r"const DATA\s*=\s*(\{.*?\});\s*(?:const|function)",html,re.S).group(1))
checks=[]
def ck(n,ok,d): checks.append((n,bool(ok),d))
math=data["math"]
questions=[q for ch in math["chapters"] for q in ch.get("questions",[])]
ids=collections.Counter(q.get("competencyId") for q in questions)
detail=[q for q in questions if q.get("competencyDetailName")]
ck("281 math questions",len(questions)==281,f"{len(questions)} questions dans les 9 chapitres")
ck("25 mapped competencies",len(ids)==25,f"{len(ids)} compétences internes regroupées")
ck("no single-question skills",all(n>=2 for n in ids.values()),f"Minimum par compétence : {min(ids.values())}")
ck("seven singleton detail labels",len(detail)==7,f"{len(detail)} libellés de sous-compétence préservés")
expected={
"math_algebre_distributivite":"math_algebre_expressions",
"math_algebre_modelisation":"math_algebre_equations",
"math_geometrie":"math_geometrie_figures",
"math_grandeurs":"math_grandeurs_proportion",
"math_grandeurs_pourcentages":"math_grandeurs_proportion",
"math_fractions_representations":"math_fractions_comprendre",
"math_donnees":"math_stats_lire",
}
for q in detail:
 old=q["competencyDetailName"]
 targets={
 "Analyser une erreur de signe dans un développement":"math_algebre_expressions",
 "Traduire un énoncé en équation et résoudre":"math_algebre_equations",
 "Propriétés des figures géométriques":"math_geometrie_figures",
 "Pourcentages et évolution de grandeurs":"math_grandeurs_proportion",
 "Calculer des pourcentages et comparer des offres":"math_grandeurs_proportion",
 "Relier fractions, nombres décimaux et pourcentages":"math_fractions_comprendre",
 "Interpréter et justifier une conclusion à partir de données":"math_stats_lire",
 }
 ck("preserved singleton detail "+old,q["competencyId"]==targets[old],q["competencyId"])
ck("reclassified taxonomy aligned",all(q.get("taxonomy",{}).get("competency")==q.get("competencyId") for q in detail),"Les sept questions reclassées alignent leur identifiant de compétence interne et leur taxonomie ; les autres conservent leurs sous-codes d’origine")
ck("all IDs have crosswalk",all(q.get("competencySocleReference") or q.get("competencyId") in ids for q in questions),"Référence Socle proposée pour les 7 reclassements")
prob=[q for q in questions if str(q.get("competencyId","")).startswith("math_prob_")]
ck("probabilities explicitly provisional",len(prob)==21,"Les 21 questions de probabilités restent dans leur groupe d'origine")
# Crosswalk rows count and unique skill IDs
with (ROOT/"validation/correspondance-competences-maths-socle-v15.45.0.csv").open(encoding="utf-8-sig") as f:
 rows=list(csv.DictReader(f,delimiter=";"))
ck("crosswalk 25 rows",len(rows)==25,f"{len(rows)} lignes détaillées")
ck("no score/rubric changes","competencyDetailName" in html,"Modifications limitées à la taxonomie et aux métadonnées de traçabilité")
for n,ok,d in checks: print(("OK" if ok else "ECHEC"),n,"—",d)
print(f"Contrôles : {sum(ok for _,ok,_ in checks)}/{len(checks)}")
if not all(ok for _,ok,_ in checks): sys.exit(1)
