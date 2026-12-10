# Simulation statistique du générateur d'examens blancs de mathématiques — V17.7.0

Date : 10 décembre 2026  
Base : V17.6.0

## Problème constaté

Une simulation initiale de 500 examens avec le générateur V17.6.0 a montré une sélection trop concentrée sur les années les plus récentes :
- 2026 : 9 questions en moyenne (les 9 disponibles) ;
- 2025 : 18 questions en moyenne sur 19 disponibles ;
- 2024 : environ 1,1 ;
- 2023 : aucune ;
- 2022 : 1.

Le classement par priorité annuelle était bien appliqué, mais le score multicritère et la pénalité de répétition des modèles ne garantissaient pas une représentation progressive des cinq sessions. Le rang de priorité seul ne suffisait donc pas.

## Correctif V17.7.0

Le générateur intègre désormais une cible de composition par provenance sur les 41 questions :
- contenus originaux / sans session officielle datée : 21 ;
- session 2022 : 1 ;
- session 2023 : 3 ;
- session 2024 : 4 ;
- session 2025 : 5 ;
- session 2026 : 7.

Ces valeurs matérialisent la pondération dégressive demandée (2026 ×5, 2025 ×4, 2024 ×3, 2023 ×2, 2022 ×1) tout en préservant une part importante de questions originales. Il s'agit de cibles de sélection et non d'une garantie rigide : les contraintes de domaine, de points, de diversité et la disponibilité des questions continuent de s'appliquer.

Le générateur calcule maintenant un déficit de représentation par provenance au fil du tirage et le combine avec les objectifs de domaines, les profils de tâches, la diversité des chapitres et la limitation des répétitions de modèles.

## Simulation

100 examens longs de 41 questions ont été générés localement avec le moteur JavaScript réel et sans historique d'examens antérieurs. Les tirages sont aléatoires : les valeurs ci-dessous sont des moyennes observées.

| Provenance | Cible | Moyenne simulée |
|---|---:|---:|
| Original / non daté | 21 | 20,29 |
| 2022 | 1 | 1,00 |
| 2023 | 3 | 3,00 |
| 2024 | 4 | 4,00 |
| 2025 | 5 | 5,00 |
| 2026 | 7 | 7,71 |

La moyenne de 2026 dépasse légèrement la cible car le premier livret, limité aux nombres et sans calculatrice, sélectionne en priorité des questions officielles récentes lorsque les autres contraintes le permettent.

## Équilibre par domaines

Moyenne des points sélectionnés sur les 100 simulations :
- Nombres : 29,2 points ;
- Solides et figures : 19,7 points ;
- Grandeurs : 10,9 points ;
- Traitement de données : 10,7 points.

Ces moyennes restent proches des objectifs pondérés du générateur, compte tenu des contraintes du livret 1 (nombres uniquement, plafond de 15 %), des valeurs de points indivisibles et des disponibilités réelles de la banque.

## Contrôles

- 100 simulations du générateur long de mathématiques exécutées localement.
- 41 questions produites par simulation.
- 489 identifiants de questions uniques dans la banque.
- 204 enregistrements officiels identifiés dans l'inventaire (9 en 2026, 19 en 2025, 72 en 2024, 78 en 2023, 26 en 2022).
- Vérification syntaxique JavaScript et intégrité ZIP à la clôture de l'archive.

## Limites

- Simulation du moteur local uniquement ; aucun test navigateur réel.
- Aucun appel Supabase ni OpenAI.
- La distribution exacte d'un examen individuel varie aléatoirement.
- Les moyennes ne remplacent pas une validation pédagogique question par question ni un contrôle complet des supports officiels.

## Protection des données et fonctions existantes

Aucun changement au login, à Supabase, aux comptes parents/élèves, aux badges ou aux données de progression.
