# Audit des calculs équivalents — V17.110.0

## Objectif
Reconnaître des écritures différentes d'un même calcul dans les réponses mathématiques rédigées, sans accepter une simple ressemblance textuelle.

## Règle ajoutée
Lorsque la réponse de référence contient une égalité numérique, la réponse de l'élève doit elle aussi contenir une égalité numérique valide. Les deux écritures doivent donner le même résultat. Les parenthèses, les signes +, −, ×, ÷ et la virgule décimale sont pris en charge.

## Garde-fous
- Une valeur seule ne remplace pas un calcul explicitement demandé.
- Une égalité fausse est refusée.
- Les expressions avec variables ne passent pas par ce nouvel évaluateur.
- L'analyseur refuse tout caractère ou opérateur hors de sa grammaire numérique restreinte.
- Les barèmes de raisonnement et leurs points ne sont pas modifiés.

## Tests ciblés
11 cas exécutés : calculs équivalents, ordre inversé de l'égalité, parenthèses, virgule décimale, mauvais résultat, réponse finale seule, équation sans rapport, division par zéro, appel de fonction et variable. Résultat : 11/11.

## Limites
Cette amélioration reconnaît des calculs numériques équivalents ; elle ne constitue pas une correction sémantique complète d'un raisonnement rédigé. Aucun test navigateur réel n'est revendiqué.
