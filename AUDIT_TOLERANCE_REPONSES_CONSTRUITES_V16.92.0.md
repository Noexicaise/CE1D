# Audit ciblé — Tolérance des réponses construites V16.92.0

## Problème observé
Une réponse mathématiquement correcte pouvait être refusée à cause d'une différence de blancs autour des opérateurs. Exemple remonté : `8xy +12y` contre la réponse attendue `8xy + 12y`. L'ancien comparateur réduisait les espaces multiples, mais conservait un espace simple avant/après l'opérateur ; les deux chaînes restaient donc différentes.

## Correctifs
- Réponses textuelles : comparaison insensible à la casse, aux accents, à la ponctuation périphérique et aux espaces superflus.
- Singulier/pluriel : tolérance terminale simple (`s`/`x`) pour les mots, sans toucher aux nombres.
- Fautes de frappe : distance d'édition limitée à 1 caractère (2 pour les mots d'au moins 7 caractères), mot à mot, même nombre de mots et nombres strictement identiques.
- Expressions littérales mathématiques : suppression des espaces, harmonisation des signes de multiplication (`×`, `·`, `•`, `*`) et des exposants ²/³.
- Les QCM, réponses numériques avec tolérance, tableaux, associations, ordonnancements et constructions ne sont pas modifiés. Les réponses longues à barème/IA conservent leur circuit d'évaluation.

## Tests ciblés
- `8xy +12y` / `8xy + 12y` : accepté.
- `8xy+12y` / `8xy + 12y` : accepté.
- `BEDANKT` / `Bedankt` : accepté.
- variation singulier/pluriel simple : acceptée.
- nombre différent : refusé.
- réponse de contenu différent : refusée.

## Limites
Cette tolérance n'est pas une compréhension sémantique générale. Pour les réponses ouvertes, les variantes de fond doivent être ajoutées à `accepted` ou évaluées avec un barème approprié. Les réponses construites avec plusieurs étapes ou critères ne doivent pas être réduites à une simple comparaison de chaîne.

## Périmètre de non-régression
Aucun changement du corpus de questions, des IDs, des données de progression, des badges, du login ou de Supabase. Validation statique et tests unitaires ciblés uniquement ; pas de test navigateur/Supabase réel revendiqué.
