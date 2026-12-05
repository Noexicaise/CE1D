# Audit de stabilisation des examens blancs — Mathématiques

## Base contrôlée

Audit réalisé sur l'archive Cap CE1D 2027 V10.10.0, puis correctifs intégrés dans V10.11.0. La banque mathématique contient 255 questions réparties dans neuf chapitres.

| Chapitre | Questions |
|---|---:|
| Nombres, numération et divisibilité | 23 |
| Calcul numérique et priorités opératoires | 24 |
| Calcul littéral et équations | 23 |
| Géométrie plane et transformations | 46 |
| Solides, vues, patrons et volumes | 34 |
| Grandeurs, mesures et proportionnalité | 26 |
| Fractions et nombres rationnels | 22 |
| Statistiques et traitement de données | 37 |
| Probabilités et expériences aléatoires | 20 |
| **Total** | **255** |

## 1. Diversité des formats

Répartition des formats principaux déclarés dans la taxonomie :

| Format | Questions | Part |
|---|---:|---:|
| QCM | 120 | 47,1 % |
| Réponse numérique | 45 | 17,6 % |
| Réponse rédigée / construite | 26 | 10,2 % |
| Réponse textuelle courte | 24 | 9,4 % |
| Tableau à compléter | 15 | 5,9 % |
| Choix multiples | 10 | 3,9 % |
| Construction géométrique | 10 | 3,9 % |
| Justification | 5 | 2,0 % |
| **Total** | **255** | **100 %** |

La banque est donc variée, mais les QCM restent majoritaires. Le générateur d'examen ne doit pas reproduire mécaniquement la proportion de la banque : il doit volontairement augmenter la présence des formats construits pour mieux préparer aux exigences de raisonnement du CE1D.

## 2. Couverture des neuf chapitres

Les examens mathématiques de 18 questions sélectionnent au moins une question dans chacun des neuf chapitres lorsque les données disponibles le permettent. Les questions restantes sont réparties en tenant compte du nombre déjà retenu dans chaque chapitre.

Une simulation de 1 000 examens de 18 questions avec l'algorithme équilibré donne les moyennes suivantes (elles varient légèrement d'un examen à l'autre) :

| Chapitre | Questions moyennes / examen |
|---|---:|
| Nombres | 2,0 |
| Calcul | 1,9 |
| Algèbre | 1,8 |
| Géométrie plane | 2,7 |
| Solides | 1,9 |
| Grandeurs et mesures | 2,0 |
| Fractions | 1,9 |
| Statistiques | 2,1 |
| Probabilités | 1,8 |

La géométrie plane est un peu plus représentée parce que son réservoir contient davantage de questions (46). Aucun chapitre n'est absent d'un examen de 18 questions.

## 3. Formats observés dans les examens

La sélection cherche à diversifier les types plutôt qu'à reproduire le poids des QCM dans la banque. Sur 1 000 simulations d'examens de 18 questions, la moyenne est proche de :

- 4,6 QCM ;
- 2,8 réponses numériques ;
- 2,5 réponses textuelles courtes ou justifications ;
- 2,2 réponses rédigées ;
- 2,1 choix multiples ;
- 2,0 tableaux ;
- 1,9 constructions géométriques.

Cela correspond à environ un quart de QCM et trois quarts de formats non-QCM. C'est un choix de préparation volontaire, et non une prétention à reproduire exactement la structure officielle de chaque session.

## 4. Difficulté

La banque contient 66 questions de niveau 1 (25,9 %), 142 de niveau 2 (55,7 %) et 47 de niveau 3 (18,4 %).

Le générateur V10.11.0 tient compte de cette disponibilité pour éviter que le niveau 2 domine presque entièrement les examens. Une simulation de 1 000 examens de 18 questions donne en moyenne environ 4,1 questions de niveau 1, 10 de niveau 2 et 3,9 de niveau 3. Cette répartition reste indicative : elle dépend du réservoir de questions encore disponibles après exclusion des questions récemment utilisées.

## 5. Problèmes multi-étapes et notation partielle

Neuf problèmes multi-étapes dédiés sont présents, un par chapitre. Ils sont rédigés avec une réponse attendue, une explication et un barème critérié. Les 22 questions dont le type technique est `written` disposent d'une grille de critères et de points permettant une auto-évaluation avec points partiels.

Important : cette notation partielle est une auto-évaluation guidée, pas une correction automatique de la qualité d'un raisonnement libre. L'élève doit comparer sa démarche aux critères et cocher ceux qu'il a réellement respectés. Les réponses numériques, tableaux, constructions et choix multiples sont corrigés selon leurs règles dédiées.

Les cinq questions taxonomisées « justification » sont traitées comme des réponses textuelles courtes dans les examens, et non comme des QCM.

## 6. Répétitions entre examens

V10.11.0 mémorise les identifiants taxonomiques des questions des cinq derniers examens terminés dans la progression de l'élève. Le générateur évite les questions des deux examens précédents lorsqu'un réservoir alternatif suffisant existe. Si l'exclusion devait empêcher de compléter l'examen demandé, les questions disponibles sont réintroduites pour conserver le nombre de questions prévu.

Le mélange aléatoire demeure actif. Cette règle réduit les répétitions immédiates sans promettre qu'une question ne réapparaîtra jamais.

## 7. Correctifs techniques V10.11.0

- Le générateur lisait `q.type` alors que les QCM ne portent pas toujours ce champ : leur type réel était disponible dans `q.taxonomy.exerciseType`. Une fonction de normalisation exploite désormais la taxonomie.
- Les questions « justification » n'étaient pas correctement rendues par le moteur d'examen ; elles sont maintenant présentées comme des réponses textuelles et corrigées à partir des réponses acceptées.
- Les examens enregistrent maintenant les identifiants et types réels des questions dans l'historique.
- Les deux examens précédents sont pris en compte pour limiter les répétitions.
- La sélection équilibre aussi les niveaux de difficulté selon la distribution réelle du chapitre/matière.
- Les réponses rédigées avec barème utilisent bien la grille critériée ; les réponses rédigées sans grille éventuelle retombent sur la règle de correction de la réponse attendue au lieu d'être automatiquement notées zéro.

## Conclusion et limites

Les examens blancs mathématiques sont suffisamment diversifiés pour passer à une phase de validation fonctionnelle et pédagogique : vérifier dans le navigateur les interfaces de construction/tableau, relire les énoncés et les barèmes, et contrôler le rendu des corrections.

Cet audit mesure la banque intégrée et le comportement du générateur. Il ne garantit pas une prédiction des sujets du CE1D et ne remplace pas une relecture humaine exhaustive des 255 énoncés. Les priorités pédagogiques restent fondées sur les sessions 2022–2026, avec pondération dégressive de 2026 à 2022. Aucune session antérieure à 2022 n'est utilisée.

## 8. Référence à l'épreuve officielle 2026 et format long V10.12.0

La lecture des trois livrets de mathématiques 2026 fournis confirme les indications suivantes :

| Livret | Calculatrice | Barème |
|---|---|---:|
| Livret 1 | Interdite | 14 points |
| Livret 2 | Autorisée | 54 points |
| Livret 3 | Autorisée | 62 points |
| **Total** | Règle variable selon le livret | **130 points** |

Le livret 2026 comporte 41 questions numérotées. Le format long V10.12.0 permet désormais de sélectionner 41 questions de la banque, en conservant l'équilibrage des chapitres, des formats et des difficultés.

**Limite importante :** les 255 entrées de la banque actuelle sont des activités autonomes, et non une reproduction structurée des 41 questions officielles et de toutes leurs sous-questions. Les points attachés à ces activités ne sont donc pas interchangeables avec le barème officiel de 130 points. L'application affiche le total réel des points des 41 activités sélectionnées ; elle ne gonfle pas artificiellement les points pour afficher 130. Pour une simulation strictement comparable au livret 2026, il faudra construire des exercices avec leurs sous-questions et barèmes alignés sur les livrets.

L'exercice de pourcentages successifs signalé par l'utilisateur porte maintenant une étiquette « Calculatrice autorisée ». Les consignes des livrets officiels restent distinctes : une règle unique ne peut pas être appliquée à l'ensemble d'une épreuve composée de plusieurs livrets.
