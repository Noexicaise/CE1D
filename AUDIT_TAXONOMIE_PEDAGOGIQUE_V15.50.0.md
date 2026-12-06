# Audit de la taxonomie pédagogique — V15.50.0

## Objet

Donner un statut exploitable à l'étape de transfert sans confondre celle-ci avec le niveau de difficulté, le format technique ou la réussite à un exercice. Cet audit fait suite au constat V15.49.0 : les 858 questions étaient toutes marquées `practice`.

## Évolution réalisée

- Taxonomie globale portée de 1.0 à 1.1.
- Ajout de `transfer` — « Transférer » — à la dimension `learningStage`.
- Les 35 chapitres des quatre matières déclarent maintenant les cinq étapes possibles : découvrir, comprendre, s'entraîner, vérifier et transférer.
- Trois chapitres français qui ne possédaient pas encore de liste `learningStages` au niveau de leur taxonomie ont été complétés : écoute, organisation et vocabulaire.
- Ajout du contrat détaillé `CONTRAT_CLASSIFICATION_ETAPES_PEDAGOGIQUES_V15.50.0.md`.

## Résultat quantitatif

| Indicateur | Résultat |
|---|---:|
| Matières | 4/4 |
| Chapitres | 35/35 |
| Questions | 858 |
| Étapes autorisées | 5 |
| Questions encore marquées `practice` | 858/858 |
| Questions explicitement marquées `transfer` | 0 |
| Contrôles automatisés | 9/9 |

## Pourquoi aucune question n'a été reclassée

Le changement de valeurs disponibles ne prouve pas qu'un exercice existant relève du transfert. Une difficulté élevée, un énoncé plus long, un autre format de réponse ou des nombres différents ne suffisent pas. L'attribution de `transfer` doit être fondée sur une situation réellement nouvelle et sur la nécessité de sélectionner ou d'adapter une stratégie. Pour éviter une fausse progression, aucune des 858 questions n'a été classée automatiquement.

## Critères d'arbitrage

Le contrat distingue :
- `discover` : faire émerger une notion avec guidage ;
- `understand` : expliquer, reconnaître ou représenter ;
- `practice` : stabiliser une procédure dans des situations proches ;
- `assess` : vérifier de façon relativement autonome ;
- `transfer` : mobiliser une compétence dans une situation nouvelle, en adaptant ou sélectionnant une stratégie.

## Contrôles et limites

Le script `scripts/audit-learning-stage-taxonomy-v15.50.0.py` confirme la cohérence structurelle des valeurs, la présence des cinq étapes dans les 35 chapitres, l'absence de valeur inconnue et l'absence de reclassement automatique. Il ne valide pas la qualité pédagogique de chaque question : celle-ci exige une revue individuelle des consignes, supports, réponses attendues, aides, distracteurs et corrigés.

Aucun appel OpenAI/Supabase, aucun test navigateur et aucune correction IA en direct n'ont été réalisés.
