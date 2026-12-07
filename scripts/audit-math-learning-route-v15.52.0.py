from pathlib import Path
import re, json, sys
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/'index.html').read_text()
m=re.search(r'<script>const DATA=(\{.*?\});',s,re.S)
assert m, 'DATA introuvable'
data=json.loads(m.group(1)); chapters=data['math']['chapters']; checks=[]
def check(name,ok,detail=''): checks.append((name,bool(ok),detail))
check('Neuf chapitres mathématiques',len(chapters)==9,str(len(chapters)))
check('Parcours cinq étapes présent','function mathLearningRouteHTML()' in s and 'PARCOURS EN 5 ÉTAPES' in s,'fonction et titre')
for stage in ['discover','understand','practice','assess','transfer']:
 check(f'Action {stage} câblée',f"if(stage==='{stage}')" in s,stage)
check('Défis de transfert dédiés',all(k in s[s.find('const MATH_TRANSFER_ACTIVITIES='):s.find('function mathLearningRouteHTML')] for k in ['nombres','calcul','algebre','geometrie','solides','proportion','fractions','donnees','probabilites']),'9 scénarios présents')
check('Réponse libre et correction indicative','mathTransferAnswer' in s and 'Afficher une correction indicative' in s,'auto-vérification')
check('Pas de notation automatique','addPoints' not in s[s.find('function mathTransferPanelHTML'):s.find('function bindMathLearningRoute')],'hors système de points')
check('Vérification courte de cinq questions',"startQuiz(false,false,Math.min(5,currentChapter.questions.length))" in s,'tirage de cinq questions')
check('Sélecteur de pratique conservé',"if(stage==='practice'){mode='exercise';startQuiz();}" in s,'session habituelle')
check('Questions mathématiques inchangées en volume',sum(len(c.get('questions',[])) for c in chapters)==285,str(sum(len(c.get('questions',[])) for c in chapters)))
check('Toutes les questions restent practice',all(q.get('taxonomy',{}).get('learningStage')=='practice' for c in chapters for q in c.get('questions',[])),'aucun reclassement')
check('Rapport V15.55 présent',(ROOT/'AUDIT_COUVERTURE_COMPETENCES_MATHS_V15.55.0.md').exists(),'rapport de couverture')
check('Version 15.58.0',(ROOT/'VERSION.txt').read_text().strip()=='15.58.0','VERSION.txt')
for n,ok,d in checks: print(('PASS' if ok else 'FAIL')+' | '+n+' | '+d)
print(f'RESULTAT: {sum(x[1] for x in checks)}/{len(checks)} PASS')
sys.exit(0 if all(x[1] for x in checks) else 1)
