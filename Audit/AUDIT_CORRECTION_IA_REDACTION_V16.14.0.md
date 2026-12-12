# Audit de la correction IA des productions écrites — V16.14.0

## Périmètre

Relecture statique des questions rédigées du chapitre français « Construire un texte efficace », du contrat d’appel côté interface et de la fonction `supabase/functions/correct-writing/index.ts`. La fonction serveur n’a pas été modifiée.

## Résultats

- Questions à réponse rédigée recensées dans le chapitre : **19**.
- Questions rédigées de rédaction avec barème : **19**.
- Barèmes dont la somme correspond au maximum de la question : **19**.
- Corrigés de référence présents : **19**.
- Questions q039 et q040 : mode réponse rédigée, critères explicites, réponse indicative et barème cohérent.

## Contrat IA confirmé statiquement

1. L’interface transmet la consigne, la réponse, le barème, le maximum, le corrigé indicatif, l’explication, la matière et la langue.
2. Le serveur exige une session authentifiée et une origine autorisée avant l’appel OpenAI.
3. Le total des critères doit correspondre au maximum annoncé.
4. Les identifiants de critères dupliqués sont refusés à l’entrée ; les critères inconnus et doublons de sortie sont ignorés.
5. Chaque critère omis par le modèle est réintroduit à zéro.
6. Les points sont bornés par maximum de critère et le score global est recalculé depuis les critères.
7. L’interface distingue l’auto-évaluation indicative de l’estimation IA prise en compte dans le résultat.

## Correction ciblée

Dans `fr-redaction-q040`, le corrigé précédent utilisait « Elle la présentera aux familles vendredi ». Les deux pronoms féminins pouvaient demander à l’élève de résoudre une reprise dont le référent n’était pas immédiatement transparent. La nouvelle formulation est :

> « Une classe prépare une exposition en choisissant des photos anciennes qui racontent l’histoire du quartier. L’exposition sera présentée aux familles vendredi. »

Les quatre informations sont conservées : préparation d’une exposition, choix de photos anciennes, rôle documentaire des photos et présentation aux familles vendredi. La reprise « L’exposition » est explicite. Aucun critère ni point n’est changé.

## Limites

Audit statique uniquement. Aucun appel au modèle OpenAI, aucun test de correction sémantique réelle, aucune requête Supabase, aucun test navigateur ou E2E et aucune validation par un enseignant. Les garde-fous techniques ne garantissent pas à eux seuls la justesse pédagogique de chaque note générée. Les scénarios de référence historiques demeurent des cas proposés, non annotés/validés par un enseignant dans cette passe.
