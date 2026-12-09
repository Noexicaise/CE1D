# Rapport d’intégration — Questions officielles 2026 avec supports visuels

**Version :** 16.85.0  
**Matière :** Mathématiques  
**Sources :** questionnaire officiel CE1D Mathématiques 2026, livret 2, pages imprimées 3 à 5 ; guide officiel de correction 2026, section Livret 2, page 17 du document.

## Sous-questions intégrées

| ID interne | Référence officielle | Compétence | Réponse attendue | Points |
|---|---|---|---|---:|
| `official-math-2026-q06a` | Q6a | Associer un solide à sa vue de dessus | 3e proposition | 1 |
| `official-math-2026-q07a` | Q7a | Associer un solide à un développement ; faces opposées d’un dé | 2e développement | 1 |
| `official-math-2026-q08a` | Q8a | Identifier le quadrilatère MNOP | Carré | 1 |
| `official-math-2026-q08b` | Q8b | Décrire la nature du triangle EHM | Scalène rectangle | 1 |

Les énoncés, choix de réponses et supports graphiques sont repris à partir du questionnaire officiel. Les pages sources sont intégrées en PNG dans `assets/official/ce1d-2026-page-07.png`, `ce1d-2026-page-08.png` et `ce1d-2026-page-09.png`. Q8a et Q8b réutilisent la même page originale.

## Éléments non auto-corrigés

- **Q6b (2 points)** : construction de la vue de face en vraie grandeur (rectangle de 6 cm sur 3,5 cm, partage et couleurs). Le guide attribue 2 points si la construction et les couleurs sont correctes, avec 1 point partiel pour la forme correcte mais un partage incorrect, ou pour un partage correct sans respect des couleurs. Cette tâche graphique n’est pas transformée en QCM ni intégrée comme réponse textuelle auto-corrigée.
- **Q7b (2 points)** : compléter trois faces vides du développement du dé. Le guide indique que 1 doit être à droite du 2 et que 3 et 4 occupent les deux autres faces. La tâche est conservée dans la page source, mais n’est pas artificiellement convertie en exercice auto-corrigé.

## Paramètres et provenance

- Année : 2026 ; livret : 2 ; calculatrice : autorisée.
- `officialSource.year=2026`, `booklet=2`, `question` et `subQuestion` renseignés.
- `taxonomy.sourceType=official-verbatim`, `examEligibility=eligible`.
- Priorité de source calculée par le moteur : 2026 = 5, 2025 = 4, 2024 = 3, 2023 = 2, 2022 = 1.
- Les quatre items ont chacun un barème de 1 point et un identifiant unique.

## Vérifications statiques

- Banque totale : 918 questions (914 en V16.84.0 + 4).
- Mathématiques : 299 questions (295 + 4).
- Questions/sous-questions officielles de mathématiques : 14 (10 + 4).
- Aucun identifiant en doublon dans la banque.
- Présence des trois images sources et chemins référencés vérifiés.
- Aucune modification du login, des profils, des données de progression ou du schéma Supabase.
- Archive testée avec `unzip -t` ; syntaxe JavaScript vérifiée avec `node --check`.

**Limite :** il s’agit de contrôles statiques et structurels. Aucun test interactif dans un navigateur ni test des services Supabase n’est revendiqué.
