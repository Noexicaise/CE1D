# Audit de correspondance des compétences de sciences — V15.47.0

## Périmètre et méthode

Analyse locale de la banque `sci` de Cap-CE1D 2027, issue de V15.46.0. Le périmètre comprend **152 questions**, **8 chapitres** et **18 identifiants de compétence**.

Référentiel de comparaison principal : *Socles de compétences* tel qu'il est mobilisé dans le guide officiel CE1D Sciences 2022. Ce guide organise les savoir-faire en trois familles : **Appréhender (C1 à C4)**, **Investiguer (C5 à C11)** et **Structurer (C12 à C17)** ; il répartit aussi les savoirs en six domaines : êtres vivants, énergie, matière, air/eau/sol, hommes et environnement, histoire de la vie et des sciences. Le guide de passation 2025 confirme que l'épreuve CE1D sciences porte sur ces six domaines et conserve la référence aux Socles de compétences.

Le tableau ci-dessous propose un rapprochement fonctionnel entre les catégories internes de l'application et les familles officielles. Il ne prétend pas attribuer un code C précis à chaque question : le code exact dépend de la tâche réellement demandée, et non du seul intitulé de la compétence interne.

## Résultats quantitatifs

- Questions : **152**
- Chapitres : **8**
- Identifiants de compétence : **18**
- Compétences isolées (1 question) : **0**
- Compétences à faible couverture (4 questions ou moins) : **2**
- Identifiants non cartographiés : **0**

## Répartition par chapitre

| Chapitre | Questions | Compétences | Types |
|---|---:|---:|---|
| La démarche scientifique | 23 | 3 | choice: 13, construction: 1, matching: 1, multi: 2, ordering: 1, text: 1, written: 4 |
| Le vivant et les besoins des êtres vivants | 24 | 3 | choice: 15, matching: 1, multi: 1, ordering: 1, text: 2, written: 4 |
| Matière, mélanges et transformations | 23 | 3 | choice: 14, matching: 1, ordering: 1, text: 1, written: 6 |
| Énergie, chaleur et électricité | 23 | 3 | choice: 14, matching: 2, text: 1, written: 6 |
| Corps humain et santé | 23 | 3 | choice: 13, matching: 1, multi: 1, ordering: 1, table: 1, text: 1, written: 5 |
| L’air, l’eau et le sol | 12 | 1 | matching: 2, multi: 3, ordering: 1, text: 3, written: 3 |
| Les êtres humains et l’environnement | 12 | 1 | matching: 1, multi: 1, text: 2, written: 8 |
| Histoire de la vie et des sciences | 12 | 1 | matching: 2, multi: 2, ordering: 1, table: 1, text: 3, written: 3 |

## Constats pédagogiques

1. **Démarche scientifique (23 questions)** : 9 questions portent sur la conception d'un protocole, 8 sur la mesure et 6 sur l'analyse. La progression est lisible, mais la famille « appréhender » (C1–C4) n'est pas isolée comme telle dans la taxonomie. L'identification du problème, la formulation d'une question ou la sélection d'informations pourraient être davantage visibles.
2. **Vivants et écosystèmes (24 questions)** : trois compétences distinguent organismes, relations écosystémiques et adaptation. La classification est incluse dans l'adaptation ; elle gagnerait à être contrôlée séparément car le référentiel la nomme explicitement.
3. **Matière (23 questions)** : 11 questions sur les mélanges, 8 sur les états et 4 sur les transformations. Le sous-groupe transformations est le plus faible (4), sans être singleton. Vérifier la variété des phénomènes et des contextes.
4. **Énergie (23 questions)** : l'électricité et les formes d'énergie regroupent 14 questions, contre 5 sur les forces et 4 sur la chaleur. La couverture est déséquilibrée. Les domaines officiels lumière et son sont absents des intitulés de la banque : vérifier s'ils sont réellement absents ou seulement traités dans d'autres questions.
5. **Corps humain (23 questions)** : digestion (8), respiration/circulation (8) et santé (7). La compétence « santé » est composite et pourrait mélanger savoirs physiologiques, prévention et comportements.
6. **Air, eau et sol (12 questions)** : l'identifiant unique regroupe air, eau et sol alors que le référentiel officiel distingue les sous-domaines « L'air et l'eau » et « Le sol ». Cette fusion réduit la précision du suivi.
7. **Environnement (12 questions)** : présence d'une compétence écrite de niveau plus élevé qui demande de distinguer observation, hypothèse, causalité et proposition de vérification. Elle est intéressante pour le raisonnement scientifique, mais doit être contrôlée au regard du niveau attendu et de la progressivité.
8. **Histoire de la vie et des sciences (12 questions)** : groupe unique ; vérifier que la couverture ne se limite pas aux fossiles et comprend l'histoire des sciences et la construction des connaissances.

## Correspondance officielle et limites de l'audit

Le guide CE1D 2022 présente une répartition de 100 points : 67 points de ressources (savoirs et savoir-faire) et 33 points de compétences. Il donne, pour cette session, les domaines et les items évalués. Cette pondération est une caractéristique de l'épreuve 2022 et **ne doit pas être transformée en pondération permanente de la banque 2027**.

Le guide 2025 confirme les six domaines et le déroulement en deux blocs de 100 et 50 minutes, avec une expérience présentée en vidéo deux fois. Il s'agit d'un repère de format d'épreuve, pas d'une preuve que les proportions de 2022 sont inchangées en 2025 ou 2027.

Le résultat de recherche 2025 consulté pour le guide de correction s'est révélé être un document **CEB** et non CE1D ; il n'a donc pas été utilisé pour attribuer des compétences CE1D. Cette distinction évite de mélanger les attendus du primaire et ceux du premier degré secondaire.

## Décisions de cette version

- Aucun exercice, énoncé, réponse attendue, explication, rubrique de correction, point ou difficulté n'a été modifié.
- Aucun identifiant n'a été fusionné : les regroupements composites nécessitent une analyse question par question et une migration contrôlée des résultats.
- La correspondance officielle est qualifiée de fonctionnelle ; aucun code C1–C17 n'est attribué arbitrairement à un groupe entier.
- Les domaines « lumière et son », « classification », « sol » et « histoire des sciences » sont signalés pour contrôle de couverture, pas déclarés définitivement absents du programme.

## Contrôles techniques

- Extraction locale des 152 questions depuis `index.html`.
- Vérification de couverture de la matrice : tous les identifiants rencontrés sont cartographiés.
- Aucun appel à l'API OpenAI, à Supabase ou à un service distant.
- Aucun test navigateur ou E2E réalisé dans cet audit.
