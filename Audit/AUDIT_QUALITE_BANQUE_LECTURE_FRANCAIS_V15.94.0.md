# Audit de qualité — banque de compréhension de lecture en français

**Version : 15.94.0**  
**Périmètre :** les 35 questions du chapitre `lecture` de la banque d'entraînement.

## Méthode
Chaque question a été relue sur les dimensions suivantes : consigne, support éventuel, choix de réponse, réponse attendue, explication, compétence, difficulté et cohérence entre le niveau affiché et le niveau taxonomique. Les questions ont aussi été comparées entre elles afin de repérer les répétitions de compétence ou de formulation. L'audit porte sur la qualité interne de la banque ; il ne constitue pas une validation psychométrique ni une passation auprès d'élèves.

## Corrections appliquées

| Question | Constat | Correction |
|---|---|---|
| `lecture-q002` | La question demandait ce qui montrait que les passants « veulent probablement éviter la pluie », alors que le texte ne donne accès qu'à leur comportement. L'explication présentait l'indice comme directement présent sans distinguer observation et intention. | La consigne demande désormais quel comportement *peut suggérer* cette intention. L'explication précise que l'intention reste une inférence et n'est pas confirmée explicitement. |
| `lecture-q004` | La question vérifie une consigne élémentaire (« Justifie ta réponse »), mais était classée en Approfondissement (niveau 3). | Difficulté et niveau taxonomique ramenés à Découverte (niveau 1). |
| `lecture-q013` | Elle répétait presque exactement la notion déjà évaluée par q004, avec les mêmes distracteurs principaux. | Remplacée par une mise en situation où l'élève doit sélectionner les indices concordants qui justifient une inférence. Difficulté Application (niveau 2). |

## Observations sur les autres questions
- Les questions de prélèvement explicite, de vocabulaire, de connecteurs, de cohérence temporelle et d'identification des informations implicites couvrent des opérations distinctes ; elles ont été conservées.
- Les distracteurs très éloignés de la bonne réponse dans certaines questions de Découverte (par exemple q005, q006, q010 ou q028) sont simples, mais cohérents avec une entrée progressive dans la compétence. Ils ne sont pas automatiquement considérés comme défectueux.
- Les questions plus complexes (comparaison de documents, fiabilité des sources, interprétation prudente, point de vue et retournement final) sont conservées lorsque les données de l'énoncé permettent de défendre une réponse unique.
- Les questions q001 et q002 partagent volontairement le même court extrait : la première porte sur l'inférence de la météo, la seconde sur l'interprétation prudente d'un comportement. La reformulation de q002 rend leur différence plus nette.

## Bilan
35 questions examinées ; 3 corrections ciblées. Les 32 autres questions ont été conservées, faute d'anomalie suffisamment établie pour justifier une modification. Les réponses ouvertes, y compris les réponses de type `text`, restent compatibles avec les zones de saisie multilignes introduites en V15.93.0.

## Limites
- Pas de test auprès d'un échantillon d'élèves : la difficulté réelle et le pouvoir discriminant des distracteurs ne sont pas mesurés.
- Pas de validation psychométrique ni de comparaison statistique de taux de réussite.
- Les questions qui reposent sur une inférence devront encore être confrontées à des réponses réelles d'élèves et à une relecture pédagogique externe.
- Aucun appel au modèle IA, aucune session navigateur, aucun appel Supabase et aucune modification de données/profils/RLS n'ont été effectués.
