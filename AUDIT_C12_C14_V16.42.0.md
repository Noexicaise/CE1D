# Audit C12-C14 — Cap-CE1D V16.42.0

Date : 8 décembre 2026

## Références officielles consultées

Le document *Socles de compétences – Éveil scientifique* précise :
- C12 : comparer et trier pour classer ; au niveau III, classer six à huit éléments selon deux ou trois critères scientifiques et leurs caractéristiques.
- C13 : mettre en évidence des relations entre deux variables ; au niveau III, identifier les variables et leurs valeurs, exprimer quantitativement une relation et la caractériser (cause-effet, conséquence, proportionnalité directe).
- C14 : rassembler des informations en tableau et les communiquer graphiquement ; au niveau III, choisir et construire la forme graphique adaptée au message (répartitif ou évolutif).

Les questionnaires sciences 2022-2026 montrent des tâches de lecture, complétion de tableaux, choix de graphiques et construction graphique. Repères repérés dans le corpus : 2022 titre d’un graphique ; 2023 variables et choix de graphique après tableau de mesures ; 2024 lecture de graphiques de changements d’état ; 2025 critères de classification et mesures/graphique ; 2026 classification à plusieurs critères et tracé d’une courbe à partir d’un tableau.

## Modifications V16.42.0

| Compétence | Leçon ajoutée | Activité ajoutée |
|---|---|---|
| C12 | Classification selon plusieurs critères | Association de six animaux à six groupes, classification hiérarchique en deux critères |
| C13 | Variables, relation, proportionnalité et prudence causale | Réponse construite sur distance/temps à vitesse constante |
| C14 | Choisir et construire un graphique | Construction interactive de cinq points à partir d’un tableau de température/temps |

## Limites pédagogiques

- L’activité C12 est une activité de transfert et ne prétend pas couvrir toute la diversité des critères de classification du programme.
- L’activité C13 illustre une proportionnalité directe dans une situation explicitement à vitesse constante ; elle ne permet pas de généraliser cette relation à d’autres situations.
- L’activité C14 utilise une échelle verticale simplifiée (température divisée par 10) afin de rendre la construction accessible sur le repère interactif de l’application. Le libellé l’explicite.
- Les épreuves officielles sont utilisées comme repères de compétences et de formats ; les trois activités sont originales.

## Vérifications techniques

- Extraction et parsing du bloc JSON de données : réussi.
- Unicité des trois identifiants de questions : réussi.
- Comptage : 174 questions sciences au total ; 28 questions démarche ; 25 questions vivant.
- Vérification ZIP : effectuée à la création.
- Non effectués : test complet navigateur, tests sur appareils mobiles réels, validation enseignante, test de correction IA en direct et test Supabase en direct.
- Aucun changement de données utilisateurs, de configuration Supabase/RLS ou déploiement.
