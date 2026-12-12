# Audit du générateur d'examens blancs — V15.26.0

## Périmètre

Audit du code de sélection des questions dans les examens courts, les examens blancs complets et le format long de mathématiques. Contrôle spécifique de la propagation des marqueurs `taxonomy.examEligibility = "practice-only"` introduits et corrigés en V15.25.0.

## Constat principal

Le générateur long de mathématiques (`buildLongMathExam`) filtrait déjà les questions `practice-only`. En revanche, le générateur commun (`buildBalancedSubjectExam`) ne filtrait pas ces questions dans sa sélection initiale. Son mécanisme de secours relisait également toute la banque sans vérifier ce marqueur.

Conséquence : une question réservée à l'entraînement pouvait réapparaître dans un examen court de mathématiques ou dans l'examen blanc complet, même si le format long l'excluait correctement.

## Correction

- `pickExamQuestions` filtre maintenant les questions `practice-only` avant toute sélection.
- Le mécanisme de secours de `buildBalancedSubjectExam` applique le même filtre.
- Le générateur long de mathématiques conserve son filtre existant.
- Aucun exercice n'est supprimé de la banque : les questions restent disponibles dans les entraînements.

## Inventaire de la banque

| Matière | Questions | `practice-only` | Éligibles après filtre |
|---|---:|---:|---:|
| Français | 199 | 0 | 199 |
| Mathématiques | 281 | 36 | 245 |
| Sciences | 152 | 0 | 152 |
| Néerlandais | 226 | 0 | 226 |
| **Total** | **858** | **36** | **822** |

Les marqueurs `practice-only` sont actuellement présents dans la banque de mathématiques. Le filtre commun est néanmoins transversal et protège les autres matières si de tels exercices y sont ajoutés.

## Vérifications du format long de mathématiques

Le code contrôlé prévoit :
- 41 questions réparties en trois livrets ;
- livret 1 : 5 questions, 15 minutes, domaine Nombres uniquement, calculatrice interdite ;
- livret 2 : questions 6 à 21, 85 minutes, calculatrice autorisée ;
- livret 3 : questions 22 à 41, 100 minutes, calculatrice autorisée ;
- plafond de 15 % du barème pour le livret 1 ;
- pondération du reste par points selon les quatre domaines et les profils de tâches du guide 2026.

La sélection utilise une pondération heuristique et une part d'aléatoire : les pourcentages visés sont des cibles de composition, pas une garantie mathématique exacte pour chaque examen généré. L'audit ne prétend donc pas que chaque tirage reproduit exactement les proportions officielles.

## Correction des réponses construites

Le code de passation bloque la validation d'une réponse de type `written` tant que l'analyse IA n'a pas été effectuée. La note finale de ces réponses est calculée à partir de `examAiScores`; l'auto-évaluation guidée ne remplace pas l'évaluation IA et ne rapporte pas de points.

## Limites de l'audit

Les contrôles réalisés portent sur le code et les métadonnées de la banque. Ils ne constituent pas une validation pédagogique exhaustive de chaque examen tiré, ni un test en navigateur avec une connexion réelle à Supabase/OpenAI. Le format historique 2024–2026 est celui documenté dans le code de l'application ; la conformité de chaque exercice à un sujet officiel précis demanderait une comparaison item par item avec les livrets et guides officiels.

## Conclusion

Le défaut de propagation du marqueur `practice-only` est corrigé dans les parcours communs et dans le mécanisme de secours. La séparation entre entraînement et examens blancs est désormais cohérente au niveau du code de sélection.
