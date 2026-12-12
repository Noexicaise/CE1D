# Audit d’intégration — CE1D Sciences 2026 — V17.13.0

## Objet

Ajout dans Cap CE1D 2027 d’un mode séparé « Sujet officiel 2026 » fondé sur les fichiers fournis : questionnaire officiel CE1D Sciences 2026 et guide de correction 2026. La banque des exercices originaux et le générateur d’examens blancs préexistant ne sont pas remplacés.

## Vérifications structurelles

- 15 questions, dans l’ordre officiel.
- Livret 1 : questions 1 à 12, 62 points.
- Livret 2 : questions 13 à 15, 26 points.
- Total : 88 points.
- Chaque question possède un barème et une grille de critères dont la somme est égale au barème de la question.
- Les pages originales du questionnaire sont incorporées sous forme d’images haute définition dans le support de chaque question.
- Le chronométrage reproduit les blocs de passation : 100 minutes pour le livret 1, pause non comptabilisée, 50 minutes pour le livret 2.
- Le passage entre livrets est bloqué dans la navigation arrière, comme une passation par livrets séparés.
- Les réponses construites utilisent le correcteur IA déjà présent dans l’application ; les scores sont indicatifs et dépendent de la qualité de l’analyse. L’accord parental et la connexion requis par le correcteur existant restent applicables.

## Correspondance des points

| Question | Points |
|---:|---:|
| 01 | 8 |
| 02 | 4 |
| 03 | 6 |
| 04 | 6 |
| 05 | 4 |
| 06 | 2 |
| 07 | 4 |
| 08 | 3 |
| 09 | 9 |
| 10 | 5 |
| 11 | 5 |
| 12 | 6 |
| 13 | 9 |
| 14 | 11 |
| 15 | 6 |
| **Total** | **88** |

## Limites à connaître

- Il s’agit d’une reproduction pédagogique du sujet officiel, pas d’une passation certificative.
- Les pages officielles sont visibles à l’écran ; le correcteur IA reçoit le texte de la consigne, le corrigé attendu et les critères de notation, mais pas les pixels des pages. Pour les tâches graphiques ou les schémas, l’élève doit donc décrire clairement son résultat dans sa réponse.
- Le score IA reste une estimation et ne remplace pas la correction officielle par un enseignant.
- Le guide de correction fourni a été utilisé pour les réponses attendues et les critères ; les formulations alternatives acceptables doivent être considérées dans le contexte du barème officiel.

## Non-régression

- Les huit chapitres Sciences existants et leurs questions restent présents.
- Les deux formats existants (entraînement court et simulation originale de 30 questions) restent disponibles.
- Aucun changement au login, aux profils, à Supabase, aux badges, à la synchronisation ou à la progression.

## Tests effectués

- Parsing JavaScript des scripts intégrés : réussi.
- Comptage des questions : 15.
- Vérification du total des points : 88.
- Vérification de la somme des critères par question : réussie pour les 15 questions.
- Vérification de la présence des images référencées : réussie.
- Vérification des pages du questionnaire : question 1 à 15 avec pages correspondantes.
