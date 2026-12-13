# Audit – correction IA facultative et estimation provisoire locale – V17.62.19

## Constat sur V17.62.18

Les réponses construites étaient bloquées tant que `correct-writing` n’avait pas renvoyé un résultat valide. Dans les examens chronométrés, `examAiScores[i]` conditionnait l’activation du bouton Suivante. Dans les exercices, l’enregistrement de la réponse et l’affichage du bouton Suivante dépendaient également de la réponse IA. Une erreur réseau, une session Supabase absente, un refus de transmission ou une réponse IA invalide pouvait donc interrompre la progression.

## Correctif V17.62.19

- Ajout d’un calcul local `estimateRubricSelfScore` fondé sur la somme des critères cochés par l’élève.
- Le calcul est autorisé uniquement si chaque critère a un nombre de points positif et si la somme du barème correspond exactement au maximum de la question.
- Dans les examens, la validation locale renseigne le score provisoire et déverrouille la navigation. Si l’élève modifie ensuite sa réponse, la validation est réinitialisée et il doit confirmer une nouvelle estimation.
- Dans les exercices, la validation locale enregistre la réponse, le score provisoire et la source `rubric-self`, puis déverrouille la suite.
- L’analyse IA est proposée séparément comme commentaire pédagogique facultatif ; elle ne remplace pas et ne modifie pas l’estimation locale.
- Les libellés de résultats distinguent l’auto-évaluation provisoire du commentaire IA.

## Cas de grilles historiques non exploitables

L’audit de la banque intégrée a recensé 337 questions rédigées. Treize questions de mathématiques ont une grille absente, au format ancien (critères textuels sans points structurés) ou dont la somme ne correspond pas au maximum de la question. Pour ces cas, l’application ne tente pas de reconstruire artificiellement les points : elle propose une saisie manuelle de l’estimation personnelle, dans la limite du barème. Le commentaire IA est masqué pour ces grilles non conformes.

## Limites pédagogiques

Les critères cochés par l’élève ne constituent pas une correction indépendante. Le score est une auto-évaluation indicative, susceptible d’être trop généreuse ou trop sévère. Il ne doit pas être présenté comme une note officielle ni comme une évaluation enseignante. Le commentaire IA peut apporter un retour qualitatif, mais reste facultatif et peut être erroné.

## Contrôles effectués

Contrôles effectués : syntaxe des six scripts intégrés et du service worker ; simulation de calcul sur une grille valide, une grille historique non structurée et un barème incohérent ; analyse des 337 questions rédigées ; comparaison des banques intégrées avec la V17.62.17 (données identiques : FR 280, maths 489, sciences 209, NL 231). Aucun test navigateur réel, appel Supabase/OpenAI en production ni déploiement GitHub n’est revendiqué.
