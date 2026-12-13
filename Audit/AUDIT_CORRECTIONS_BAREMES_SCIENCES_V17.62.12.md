# Audit transversal des corrections et barèmes – Sciences – V17.62.12

## Objet

Vérifier la cohérence structurelle des réponses construites de la banque Sciences et renforcer les consignes données au correcteur IA afin qu’il évalue les raisonnements scientifiques avec prudence, sans ajouter d’attendus implicites.

## Résultats de l’audit de la banque

| Chapitre | Questions | Réponses construites | Grilles de critères | Critères individuels |
|---|---:|---:|---:|---:|
| La démarche scientifique | 36 | 15 | 15 | 75 |
| Le vivant et les besoins des êtres vivants | 29 | 7 | 7 | 27 |
| Matière, mélanges et transformations | 26 | 9 | 9 | 46 |
| Énergie, chaleur et électricité | 34 | 12 | 12 | 62 |
| Corps humain et santé | 27 | 6 | 6 | 26 |
| L’air, l’eau et le sol | 15 | 6 | 6 | 23 |
| Les êtres humains et l’environnement | 17 | 13 | 13 | 62 |
| Histoire de la vie et des sciences | 21 | 12 | 12 | 44 |

- 205 questions Sciences examinées.
- 80 réponses de type `written`, toutes munies d’une grille de correction.
- 365 critères de notation examinés.
- Tous les totaux de critères correspondent exactement au maximum de points de leur question.
- Aucun barème ne dépasse la limite de 12 critères prise en charge par la fonction de correction.
- Les maxima de critères sont exprimés par pas de 0,5 point au plus fin ; les crédits partiels sont donc représentables dans le barème.
- Aucune collision d’identifiants n’a été détectée dans la banque Sciences examinée.

## Renforcement de la correction IA

Le service `correct-writing` reçoit désormais des consignes supplémentaires lorsque la matière est Sciences :

1. Distinguer observation, interprétation et conclusion.
2. Ne pas transformer une corrélation ou une comparaison non contrôlée en preuve de causalité.
3. Vérifier les valeurs, unités, comparaisons et calculs réellement demandés.
4. Accepter les formulations scientifiques équivalentes adaptées au niveau CE1D.
5. Ne pas exiger de notions ou de vocabulaire absents de la consigne et du critère.
6. Préserver les points de méthode en cas d’erreur en cascade.
7. Accepter les hypothèses alternatives cohérentes et justifiées lorsque la consigne l’autorise.
8. Exiger une preuve textuelle précise pour chaque attribution de points.

Ces consignes complètent le barème existant ; elles ne modifient ni les critères ni les maxima de points des questions.

## Contrôles effectués

- Extraction et analyse JSON de la base `DATA`.
- Contrôle des 205 questions Sciences et des 80 grilles de réponses construites.
- Vérification de la somme des points pour chaque grille.
- Vérification de la présence d’une grille pour chaque question `written`.
- Vérification de l’unicité des identifiants de questions Sciences.
- Synchronisation de `VERSION.txt`, `README.md`, `CHANGELOG.md`, des pieds de page, du manifeste et du cache du service worker.
- Vérification syntaxique du JavaScript principal et du service worker ; validation de la structure JSON du manifeste.

## Limites

Cette passe vérifie les barèmes et améliore les instructions de correction, mais ne peut pas mesurer la justesse réelle des notes IA sans appels contrôlés à l’API et réponses d’élèves représentatives. Aucun test live Supabase/OpenAI, navigateur réel, test mobile, validation enseignante ni déploiement GitHub n’a été effectué. La correction IA reste indicative.
