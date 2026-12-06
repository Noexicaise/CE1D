# Audit des familles pédagogiques et des répétitions — V15.28.0

**Périmètre :** banque intégrée à `DATA`, soit 858 exercices (français 199, mathématiques 281, sciences 152, néerlandais 226).

## Méthode

Les questions ont été regroupées selon quatre dimensions disponibles dans leur taxonomie : compétence (`competency`), type (`exerciseType`), niveau (`level`) et chapitre. Les formulations strictement identiques ont également été recherchées après suppression des balises HTML et normalisation des espaces et de la casse.

Cette méthode repère les répétitions formelles et les concentrations de familles ; elle ne prétend pas effectuer une comparaison sémantique complète des raisonnements attendus. Deux exercices associés à la même compétence ne sont donc pas considérés comme redondants par défaut.

## Résultats

- **858 exercices** analysés : 199 en français, 281 en mathématiques, 152 en sciences et 226 en néerlandais.
- Les concentrations les plus visibles concernent notamment les productions écrites en néerlandais, l’écoute en français et les questions écrites sur l’environnement en sciences. Elles correspondent à des entraînements de formats proches, mais les sujets et les informations à mobiliser varient.
- En mathématiques, plusieurs calculs suivent volontairement une même structure opératoire avec des nombres différents. Cette répétition sert l’automatisation et ne doit pas être confondue avec un doublon strict.
- Deux formulations néerlandaises « Kies de juiste zin. » étaient réutilisées pour des objectifs distincts.
- Deux questions de vocabulaire néerlandais portaient exactement la formulation « Wat betekent « morgen » ? », avec des modalités de réponse différentes.

## Correctifs appliqués

Quatre consignes ont été précisées, sans modifier les identifiants, les compétences, les réponses attendues ni les barèmes :

| Identifiant | Clarification |
|---|---|
| `present-q008` | La consigne précise qu’il faut choisir la forme correcte de « fietsen » avec « ik ». |
| `zinsbouw-q010` | La consigne indique que l’attention porte sur la place du verbe après « omdat ». |
| `woordenschat-q001` | La consigne demande explicitement la traduction française de « morgen ». |
| `woordenschat-q009` | La consigne demande le sens du mot « morgen » dans la phrase proposée. |

## Décision pédagogique

Aucune question n’a été supprimée sur la seule base d’une compétence commune ou d’une structure de calcul répétée. Les familles nombreuses sont utiles pour l’entraînement progressif, à condition de conserver une diversité de contextes, de supports et de niveaux. La suite de l’audit devra porter sur la diversité réelle des raisonnements et des critères de correction, en particulier dans les productions écrites et les tâches complexes.

## Limites

L’analyse repose sur les métadonnées et les formulations présentes dans la banque locale. Elle ne remplace pas une expertise pédagogique humaine question par question, ni une comparaison intégrale avec les sujets officiels 2022–2026. Aucun test navigateur ou appel réel à Supabase/OpenAI n’est revendiqué dans cet audit.

Le script reproductible `scripts/pedagogical-family-audit.py` permet de refaire le regroupement et de repérer les formulations strictement identiques.
