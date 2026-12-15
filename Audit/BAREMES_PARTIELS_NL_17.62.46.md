# Audit – barèmes et crédit partiel NL 17.62.46

## Périmètre
Questions d'audition `luisteren-q039` à `luisteren-q046`, utilisées par l'épreuve intégrée NL V17.62.45.

## Changements
- Les critères composites sont décomposés en sous-critères pondérés.
- Chaque sous-critère possède un libellé et un nombre de points explicites.
- Des exemples de réponses équivalentes sont associés aux sous-critères : heures, dates, lieux, matériel, consignes et expressions courantes en français/néerlandais.
- La liste d'exemples est non exhaustive : la correction IA doit accepter les synonymes et paraphrases qui conservent le sens.
- La correction IA doit examiner chaque sous-critère séparément et éviter de pénaliser l'orthographe/grammaire lorsque ces dimensions ne sont pas évaluées et que le sens reste clair.
- La fonction Supabase transmet les sous-critères et les formulations acceptées, valide les sommes des sous-critères et conserve le total des critères.
- Le barème conserve 3 points par question et 24 points pour la partie audition.

## Vérifications structurelles
- Q039–Q046 : huit rubriques présentes.
- Chaque critère parent conserve son nombre de points.
- Somme des sous-critères égale au maximum du critère parent.
- Somme des critères égale au total de chaque question.
- Le total de la partie audition demeure 24 points.
- La fonction Supabase contient les nouveaux champs et les règles de validation.
- Métadonnées VERSION, README, CHANGELOG, manifest et cache service worker synchronisés.

## Limites
Aucun appel réel à Supabase/OpenAI n'a été exécuté. Pas de test navigateur ni de déploiement. La qualité des synonymes générés par l'IA doit être validée sur des réponses élèves réelles avant une utilisation évaluative.
