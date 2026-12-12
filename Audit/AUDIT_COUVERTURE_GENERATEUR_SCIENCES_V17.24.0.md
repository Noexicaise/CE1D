# Audit de couverture et correction du générateur Sciences — V17.24.0

## 1. Correction d’un défaut découvert après V17.23.0

La relecture du contenu réel de `DATA.sci` montre que cinq exercices ajoutés en V17.22.0 étaient présents dans la banque, mais ne portaient pas le préfixe `sci-mission-`. Le filtre introduit en V17.23.0 ne les reconnaissait donc pas. Le rapport V17.23.0 annonçait dix missions garanties ; le code ne pouvait en sélectionner que dix et ignorait les cinq missions V17.22.0. Cette divergence est corrigée ici, et le rapport précédent doit être lu avec cette réserve.

Les cinq missions corrigées sont : séparation sable/sel/eau, réseau alimentaire et sécheresse, consommation électrique, analyse de croissance des plants et réduction des déchets. Un marqueur explicite `taxonomy.missionDocumentary` les rend désormais détectables.

## 2. Couverture des domaines officiels 2022–2026

La matrice issue des guides officiels comporte 65 questions. Les occurrences par domaine sont non exclusives lorsque le guide rattache des sous-items à plusieurs domaines. Le poids de récence utilisé ici est celui de la matrice antérieure (2022=1, 2023=2, 2024=3, 2025=4, 2026=5) : il s’agit d’un choix de priorisation de préparation, pas d’une pondération officielle.

| Domaine officiel | Questions porteuses | Occurrences pondérées | Part des occurrences pondérées |
|---|---:|---:|---:|
| Êtres vivants | 25 | 76 | 37.8 % |
| Énergie | 23 | 70 | 34.8 % |
| Matière | 10 | 30 | 14.9 % |
| Air, eau et sol | 8 | 25 | 12.4 % |

## 3. Comparaison avec les quotas des simulations longues

Le générateur conserve 30 questions par examen : vivant 6, corps humain 5, énergie 9, matière 4, air-eau-sol 3, environnement 1, démarche 1, histoire 1. Pour comparer avec les quatre domaines principaux des guides, vivant et corps sont rapprochés à titre analytique du domaine « Êtres vivants » ; les trois autres chapitres complémentaires restent séparés.

| Domaine de comparaison | Quota | Part parmi les 27 questions des quatre domaines principaux | Part pondérée dans les guides officiels |
|---|---:|---:|---:|
| Êtres vivants + corps | 11 | 40.7 % | 37.8 % |
| Énergie | 9 | 33.3 % | 34.8 % |
| Matière | 4 | 14.8 % | 14.9 % |
| Air, eau et sol | 3 | 11.1 % | 12.4 % |

Lecture : la répartition des quatre domaines est proche des tendances de la matrice officielle pondérée. Ce rapprochement n’est pas une équivalence parfaite : le chapitre « corps » et les chapitres complémentaires sont des choix de structuration pédagogique de l’application, tandis que le guide classe les items dans ses propres domaines.

## 4. Couverture des savoir-faire C1–C17 dans les guides

Les codes présents dans la matrice officielle sont concentrés sur C11, C17, C9 et C13. C1, C3, C4, C5, C6, C10, C12, C14 et C15 apparaissent moins souvent ; C7, C8 et C16 ne sont pas relevés dans le tableau de correspondance des guides exploités. Cette absence signifie uniquement « non codé dans cette matrice des guides », et non « compétence absente du référentiel ».

| Code | Questions porteuses dans les guides 2022–2026 | Occurrences pondérées |
|---|---:|---:|
| C1 | 1 | 2 |
| C2 | 5 | 15 |
| C3 | 2 | 7 |
| C4 | 2 | 6 |
| C5 | 5 | 12 |
| C6 | 4 | 10 |
| C7 | 0 | 0 |
| C8 | 0 | 0 |
| C9 | 21 | 75 |
| C10 | 5 | 16 |
| C11 | 46 | 145 |
| C12 | 4 | 14 |
| C13 | 6 | 13 |
| C14 | 2 | 6 |
| C15 | 1 | 3 |
| C16 | 0 | 0 |
| C17 | 26 | 73 |

## 5. Missions documentaires reconnues

La banque contient 197 questions Sciences et **15 missions documentaires originales** identifiées. Chaque simulation longue en tire exactement une. Les correspondances C ajoutées à certaines missions sont des hypothèses pédagogiques explicites, pas des codes officiels confirmés.

| Mission | Chapitre | Points | Codes indicatifs |
|---|---|---:|---|
| Concevoir une expérience en contrôlant les variables | La démarche scientifique | 6 | C2, C9, C11, C17 |
| Mesurer, comparer et communiquer des résultats | La démarche scientifique | 6 | C7, C8, C13 |
| Classer des êtres vivants à l’aide d’un organigramme | Le vivant et les besoins des êtres vivants | 6 | C12 |
| Décrire un cycle de vie avec métamorphose complète | Le vivant et les besoins des êtres vivants | 5 | C9, C12, C17 |
| Expliquer les relations dans les écosystèmes | Le vivant et les besoins des êtres vivants | 6 | C9, C11, C13, C17 |
| Interpréter un tableau de mesures et un palier de température | Matière, mélanges et transformations | 6 | C2, C9, C11, C17 |
| Caractériser et séparer les mélanges | Matière, mélanges et transformations | 5.0 | C5, C9, C17 |
| Représenter une force par un vecteur à l’échelle | Énergie, chaleur et électricité | 5 | C7, C8, C13 |
| Analyser et corriger un circuit électrique simple | Énergie, chaleur et électricité | 6 | C2, C9, C11, C17 |
| Analyser les transformations et transferts d’énergie | Énergie, chaleur et électricité | 6 | C9, C12, C17 |
| Comprendre l’électricité et les formes d’énergie | Énergie, chaleur et électricité | 6 | C7, C8, C13, C17 |
| Interpréter les échanges gazeux et leur lien avec l’effort | Corps humain et santé | 6 | C2, C9, C11, C17 |
| Interpréter des données sur l’infiltration et l’érosion | L’air, l’eau et le sol | 6 | C2, C9, C11, C17 |
| Comparer des données de biodiversité et proposer une mesure de protection | Les êtres humains et l’environnement | 6 | C2, C9, C11, C17 |
| Environnement et durabilité | Les êtres humains et l’environnement | 6 | C9, C13, C14, C17 |

## 6. Simulation de contrôle

Simulation séquentielle de 20 000 examens synthétiques avec tirage aléatoire et exclusion des missions présentes dans les deux examens précédents :

- Missions disponibles : 15.
- Une mission documentaire par examen.
- Aucun doublon avec les deux examens précédents lorsque des alternatives sont disponibles.
- Quotas par chapitre inchangés ; la mission remplace une question dans son propre chapitre.
- La fréquence de chaque mission se situe entre 6.24 % et 6.97 % dans cet essai.

Cette simulation vérifie le tirage et l’anti-répétition, pas le rendu navigateur ni la qualité pédagogique de chaque réponse générée.

## 7. Limites et prochaines améliorations

- Les 65 questions de la matrice officielle sont agrégées au niveau de la question, alors que les guides codent parfois les sous-items. Les fréquences ne sont donc pas des points de barème par compétence.
- Les correspondances C1–C17 des missions sont pédagogiques et ne doivent pas être confondues avec les codes exacts du guide de correction.
- Les chapitres Environnement, Démarche et Histoire restent des compléments utiles, mais leur quota faible ne permet pas de prétendre à une couverture exhaustive de ces thèmes.
- Étape recommandée : enrichir progressivement les métadonnées de compétences de la banque entière, puis ajouter un bilan post-simulation qui signale les compétences non rencontrées sur plusieurs examens.
- Tests navigateur, Supabase, correcteur IA et déploiement distant non réalisés dans cette version.

## Fichiers

- `MATRICE_MISSIONS_SCIENCES_V17.24.0.csv` : missions, chapitres, points, correspondances indicatives et fréquences de sélection.
- `MATRICE_DETAILLEE_SCIENCES_DOMAINES_SAVOIRFAIRE_2022_2026_V17.19.0.csv` : matrice source officielle déjà établie.
