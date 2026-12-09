# Rapport d'intégration — Questions officielles CE1D Mathématiques V16.83.0

## Décision de stratégie
Les questions des épreuves officielles peuvent désormais être reprises telles quelles lorsqu'elles correspondent aux contenus d'apprentissage et que leur support peut être conservé fidèlement. Elles ne sont plus systématiquement remplacées par des exercices originaux.

## Sources exploitées
- CE1D Mathématiques 2026, livret 1 et guide de correction, Fédération Wallonie-Bruxelles.
- CE1D Mathématiques 2025, livret 1 et guide de correction, Fédération Wallonie-Bruxelles.
- Répartition des modules et pondération dégressive documentées dans `AUDIT_MATH_CE1D_2022_2026.md`.

## Questions intégrées
9 questions officielles : 2026 Q1 à Q5 et 2025 Q1 à Q4. Elles ont été retranscrites à partir des PDF fournis ; les formulations mathématiques et signes ont été normalisés typographiquement lorsque l'extraction PDF produisait des glyphes parasites, sans changer le contenu. Les consignes, valeurs et sous-questions sont conservées.

| Année | Question | Module | Points | Type d'interaction | Calculatrice |
|---:|---:|---|---:|---|---|
| 2026 | Q1 | nombres | 2 | table | Interdite (livret 1) |
| 2026 | Q2 | calcul | 4 | table | Interdite (livret 1) |
| 2026 | Q3 | algebre | 2 | table | Interdite (livret 1) |
| 2026 | Q4 | nombres | 2 | multi | Interdite (livret 1) |
| 2026 | Q5 | algebre | 4 | table | Interdite (livret 1) |
| 2025 | Q1 | nombres | 2 | table | Interdite (livret 1) |
| 2025 | Q2 | nombres | 3 | text | Interdite (livret 1) |
| 2025 | Q3 | calcul | 4 | table | Interdite (livret 1) |
| 2025 | Q4 | fractions | 4 | text | Interdite (livret 1) |

## Pondération
La fonction de priorité des sources de l'examen long utilise désormais les rangs 2026=5, 2025=4, 2024=3, 2023=2, 2022=1 avec un poids suffisant pour influer sur le classement. Elle s'appuie sur l'année officielle explicite (`officialSource.year` / `sourceYear`) et ne confond pas l'étiquette générique historique « 2022-2026 » avec la session 2026. Les questions officielles restent mêlées aux exercices originaux et la couverture par domaine et par profil de tâche est maintenue. Les années 2024, 2023 et 2022 ne sont pas encore intégrées dans ce premier lot ; elles ne sont pas oubliées et seront ajoutées après contrôle des supports et corrigés.

## Limites importantes
- Les questions de ce lot sont textuelles ou peuvent être restituées sans figure externe.
- Les questions officielles qui dépendent d'un graphique, d'un schéma, d'une carte, d'une construction ou d'un document visuel ne sont pas encore intégrées : il faut conserver leur support original, et non une transcription textuelle incomplète.
- Les réponses numériques et les comparaisons sont corrigées automatiquement. Les questions à réponses multiples ou textuelles restent sensibles à la forme de saisie ; des variantes usuelles ont été prévues lorsqu'elles sont pertinentes.
- La pondération de sélection est un mécanisme de priorité, pas une garantie qu'un examen donné contiendra une proportion mathématiquement fixe de chaque année.

## Préservation et tests
La banque est enrichie sans supprimer de question existante. Aucune progression, donnée utilisateur, connexion ou migration Supabase n'a été modifiée. Les contrôles effectués sont statiques : intégrité ZIP, syntaxe JavaScript et cohérence des métadonnées. Aucun test de navigateur, d'IA ou de Supabase n'est revendiqué.
