# Audit des productions écrites et des barèmes — V15.29.0

## Périmètre

Audit des réponses de type `written` dans la banque intégrée à `DATA`, ainsi que du parcours de correction par l’IA dans les entraînements et les examens blancs.

## Résultats de l’inventaire

| Matière | Réponses construites | Critères de barème |
|---|---:|---:|
| Français | 24 | 106 |
| Mathématiques | 44 | 156 |
| Sciences | 39 | 170 |
| Néerlandais | 68 | 194 |
| **Total** | **175** | **626** |

## Contrôles de cohérence des barèmes

Le script `scripts/written-rubric-audit.py` vérifie, pour chaque question de type `written` :

- présence d’une grille de correction ;
- somme des points des critères égale au maximum de points de la question ;
- description non vide pour chaque critère ;
- absence de valeur de points négative.

**Résultat : 0 anomalie sur les 175 réponses construites et les 626 critères.**

Cette vérification est structurelle : elle ne prouve pas à elle seule que chaque critère est pédagogiquement optimal, ni que toutes les réponses alternatives sont correctement reconnues.

## Défaut fonctionnel corrigé

Dans le parcours d’examen blanc, l’appel à `correct-writing` transmettait systématiquement `language: 'fr'`. Le backend utilise ce champ pour choisir les consignes linguistiques. Les productions en néerlandais pouvaient donc être évaluées avec les instructions françaises, malgré le fait que le backend dispose d’un mode spécifique au néerlandais (niveau CE1D A2-).

Le parcours transmet désormais `language: 'nl'` lorsque la matière de la question est le néerlandais, et `language: 'fr'` dans les autres cas. Le correcteur peut ainsi appliquer ses consignes linguistiques prévues.

## Garde-fous conservés

- Les cases d’auto-évaluation restent informatives et n’attribuent aucun point.
- Une réponse construite d’un examen blanc doit recevoir une analyse IA réussie avant de pouvoir être validée.
- Si l’élève modifie sa réponse après l’analyse, le score IA est invalidé et une nouvelle analyse est exigée.
- Les points attribués par l’IA restent plafonnés au maximum de la question et à celui de chaque critère.
- Le backend conserve les critères non renvoyés par le modèle avec zéro point, afin qu’une omission de l’IA ne crée pas de points implicites.
- Le modèle reste configuré par le secret serveur `OPENAI_MODEL` ; aucun changement de modèle n’est effectué dans cette version.

## Limites des vérifications

Le script d’audit a été exécuté localement sur la banque intégrée. La vérification du routage linguistique est un contrôle statique du code. Aucun appel réel à OpenAI, aucune session Supabase réelle et aucun test navigateur n’ont été exécutés dans cet audit. La qualité sémantique des retours IA doit encore être évaluée sur un jeu de réponses étalon en français, mathématiques, sciences et néerlandais.
