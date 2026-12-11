# Analyse transversale des CE1D Sciences 2022–2026 — V17.18.0

## Périmètre et méthode

- Corpus : **65 questions** sur cinq sessions, totalisant **420 points** dans les barèmes des sujets.
- Sources de départ : matrice consolidée des questions officielles 2022–2026 et matrices d’intégration annuelles; référentiel *Socles de compétences — Éveil / initiation scientifique* transmis dans la conversation.
- Le domaine principal est une **classification analytique** à partir du titre, du résumé et du thème de chaque question. Elle ne constitue pas une attribution officielle d’un code C1–C17. Les questions peuvent mobiliser plusieurs notions; la matrice retient un domaine principal pour faciliter les tendances.
- Le marqueur « démarche scientifique » signale les questions dont la tâche paraît explicitement mobiliser une expérience, un rapport, une mesure, un graphique ou une représentation. Ce repérage est indicatif et doit être affiné par sous-item avant d’être utilisé pour une décision individuelle.
- Pondération temporelle conservée dans la matrice consolidée : 2022=1, 2023=2, 2024=3, 2025=4, 2026=5. Les points pondérés servent à orienter la génération, pas à prétendre que le programme officiel donne davantage de valeur aux sujets récents.

## Synthèse par session

| Année | Questions | Points officiels | Points pondérés | Part pondérée |
|---:|---:|---:|---:|---:|
| 2022 | 14 | 100 | 100 | 7.9 % |
| 2023 | 11 | 70 | 140 | 11.1 % |
| 2024 | 11 | 70 | 210 | 16.7 % |
| 2025 | 14 | 92 | 368 | 29.3 % |
| 2026 | 15 | 88 | 440 | 35.0 % |

La pondération produit **1 258 points pondérés** : 2022 représente 7,9 %, 2023 11,1 %, 2024 16,7 %, 2025 29,3 % et 2026 35,0 %. Il s’agit d’un choix de priorité de préparation, non d’une fréquence officielle ni d’une prédiction de l’examen 2027.

## Répartition par domaine principal des Socles

| Domaine principal | Questions | Points cumulés | Points pondérés | Part des points pondérés |
|---|---:|---:|---:|---:|
| Êtres vivants | 17 | 135 | 391 | 31.1 % |
| Énergie | 19 | 109 | 317 | 25.2 % |
| Matière | 12 | 73 | 208 | 16.5 % |
| Hommes et environnement | 10 | 62 | 194 | 15.4 % |
| Air, eau et sol | 6 | 36 | 128 | 10.2 % |
| Histoire de la vie et des sciences | 1 | 5 | 20 | 1.6 % |

**Démarche scientifique explicitement repérée : 20 questions sur 65** (149 points bruts; 428 points pondérés). Ce décompte est conservateur : des tâches de raisonnement peuvent être présentes dans des questions non marquées.

## Tendances et constats prudents

- **Êtres vivants et environnement** occupent une place importante dans les cinq sessions : reproduction, fonctions vitales, classification, relations alimentaires, adaptations, biodiversité et impacts humains. Il faut conserver une distinction entre savoirs biologiques et analyse des interactions avec le milieu.
- **Énergie** est transversale aux conversions, production, circuits, chaleur, forces et pression. Ces notions ne sont pas interchangeables : le générateur doit équilibrer les sous-thèmes plutôt que traiter « énergie » comme une compétence unique.
- **Matière** est régulièrement évaluée via mélanges, séparation, changements d’état et transformations. Les questions de séparation et de mélanges reviennent sur plusieurs sessions.
- **Air, eau et sol** apparaît souvent intégré à une situation environnementale ou physique (pression atmosphérique, eau, oxygène dissous, sol). Une classification à domaine principal unique sous-estime donc les croisements.
- **Histoire de la vie et des sciences** est peu représentée dans les intitulés recensés, mais la question 2025 sur les empreintes fossiles et les expériences historiques doivent être contrôlées dans le détail des tâches avant d’en tirer une conclusion de couverture.
- Les expériences filmées et les rapports de laboratoire sont des formats récurrents dans plusieurs sessions. Les vidéos manquantes de 2022 et 2023 restent des limites documentaires déjà signalées dans les audits d’intégration.

## Recommandations pour le générateur d’examens blancs

1. Garder les six domaines des Socles comme première dimension de couverture, mais autoriser des tags secondaires pour les questions interdisciplinaires.
2. Ajouter une deuxième dimension obligatoire : savoirs/notions (ex. respiration, réseaux trophiques, changements d’état, pression) et savoir-faire (observer, formuler une hypothèse, lire un graphique, interpréter, conclure, représenter, communiquer).
3. Utiliser les poids 1–5 comme facteur de priorité de sélection, sans exclure les années anciennes : chaque examen doit conserver un échantillon de notions fondamentales et de formats historiques.
4. Éviter de suréchantillonner une notion parce qu’elle apparaît dans plusieurs questions d’une même session; dédupliquer au niveau de la compétence/sous-compétence.
5. Pour chaque question générée, enregistrer l’année source, la question source, le domaine principal, les tags secondaires, les points, le type de tâche et la justification du rapprochement avec les Socles.
6. Avant toute pondération automatique définitive, compléter le codage sous-item par sous-item des tâches C des Socles. Les titres et résumés seuls ne suffisent pas à attribuer un code officiel.

## Limites

- Les cinq sujets ne constituent pas un échantillon statistique permettant de prédire le CE1D 2027.
- Les répartitions par domaine sont issues d’un classement principal; elles ne mesurent pas la totalité des notions secondaires mobilisées.
- La matrice consolidée n’inclut pas les sous-items détaillés de toutes les années de façon homogène. Les matrices annuelles ont des formats différents.
- Aucun exercice de la banque n’a été modifié dans cette analyse; aucun changement d’application ou de données Supabase n’est effectué.

## Fichiers produits

- `MATRICE_TRANSVERSALE_SCIENCES_2022_2026_V17.18.0.csv` : 65 lignes, avec domaine principal, notion/compétence, marqueur transversal et poids temporel.
- `AUDIT_ANALYSE_TRANSVERSALE_SCIENCES_2022_2026_V17.18.0.md` : ce rapport.

## Décision

**Ne pas encore appliquer automatiquement les proportions par domaine à tous les examens blancs.** La prochaine étape doit être la validation du classement sur les sous-items et les guides de correction, puis la construction d’une matrice de couverture à double entrée (domaines × savoir-faire).
