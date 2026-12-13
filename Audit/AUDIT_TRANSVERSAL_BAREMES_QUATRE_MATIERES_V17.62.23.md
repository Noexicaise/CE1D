# Audit transversal des barèmes des quatre matières – V17.62.23

## Périmètre et méthode

Audit de la banque intégrée à `index.html` dans l’archive V17.62.22, puis correction ciblée de la persistance des estimations manuelles dans les examens chronométrés. Les 1 209 questions des quatre matières ont été comptées ; l’analyse détaillée porte sur les questions de type `written` et leurs grilles.

## Inventaire des réponses construites

| Matière | Questions | Réponses construites | Grilles présentes | Critères fractionnés |
|---|---:|---:|---:|---:|
| Français | 280 | 95 | 95 | 25 |
| Sciences | 209 | 84 | 84 | 20 |
| Mathématiques | 489 | 87 | 84 | 0 |
| Néerlandais | 231 | 71 | 71 | 0 |
| **Total** | **1 209** | **337** | **334** | **45** |

## Contrôles de cohérence

- Français : les 95 grilles totalisent le barème de chaque question. Les 25 critères fractionnés possèdent des sous-points positifs et libellés ; la somme des sous-points égale exactement le poids du critère parent.
- Sciences : les 84 grilles totalisent le barème de chaque question. Les 20 critères fractionnés possèdent des sous-points positifs et libellés ; la somme des sous-points égale exactement le poids du critère parent.
- Néerlandais : les 71 grilles présentes totalisent le barème annoncé. Aucune décomposition fractionnée n’est présente dans cette banque.
- Mathématiques : 3 réponses construites n’ont pas de grille exploitable et 10 grilles sont mal structurées ou ne totalisent pas le barème annoncé. Le mécanisme `hasValidScoringRubric()` les rejette et l’interface propose l’estimation manuelle bornée par le barème de la question. Ces grilles n’ont pas été réécrites automatiquement, afin de ne pas inventer de critères de correction.

Les anomalies de Mathématiques comprennent notamment des grilles historiques stockées sous forme de chaînes de caractères au lieu d’objets `criterion`/`points`, des critères dont la somme dépasse le barème et des rubriques textuelles non calculables automatiquement.

## Correctif apporté en V17.62.23

L’estimation manuelle des anciennes grilles de Mathématiques était disponible à l’écran, mais la valeur saisie avant validation n’était pas incluse dans le brouillon d’examen. En cas d’interruption avant validation, l’élève pouvait donc perdre cette saisie.

Ajouts :
- tableau `examManualScores` indexé par question ;
- sauvegarde dans `manualScores` du brouillon local ;
- restauration de la valeur lors de la reprise ;
- prise en charge des anciens brouillons qui ne contiennent pas encore `manualScores` (initialisation à `null`) ;
- sauvegarde immédiate à chaque modification du champ.

Les sélections fractionnées continuent d’être sauvegardées dans `rubrics`, et le score validé reste dans `aiScores` (nom historique de la variable, désormais utilisé pour l’estimation provisoire).

## Vérifications techniques

- 6 blocs JavaScript intégrés : contrôle de syntaxe Node.js réussi.
- `service-worker.js` : contrôle `node --check` réussi.
- Les champs de version sont synchronisés : `VERSION.txt`, README, CHANGELOG, manifeste, trois pieds de page et nom du cache du service worker.
- Aucune banque de questions, consigne, réponse attendue ou note maximale n’a été modifiée dans cette version.

## Limites

Les contrôles de grilles et les vérifications de syntaxe sont automatisés. La reprise du champ manuel a été vérifiée au niveau du code et du schéma de brouillon, mais pas par une passation dans un navigateur réel. Aucun test sur appareil, Supabase ou OpenAI en production et aucun déploiement GitHub n’ont été réalisés. Les estimations personnelles restent provisoires et ne remplacent pas une correction enseignante.
