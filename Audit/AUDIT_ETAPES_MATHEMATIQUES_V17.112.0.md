# Audit du traitement des raisonnements en plusieurs étapes — V17.112.0

## Périmètre et méthode

Audit statique du code de `index.html` et des questions Mathématiques intégrées dans `DATA`, à partir de l'archive V17.111.0. Aucun énoncé, corrigé, barème ou média n'a été modifié. Aucun test navigateur ni test réel de correction par un élève n'est revendiqué.

## Résultats de l'inventaire

- **109 questions** de mathématiques comportent une propriété `rubric`.
- **87** utilisent une grille structurée en objets avec critères et points.
- Parmi ces 87 grilles, **85** ont une somme des points des critères égale au total de la question.
- **22** utilisent encore une grille textuelle (tableau de chaînes), non exploitable par le calculateur de grille structurée.
- **2** grilles structurées sont des barèmes à paliers alternatifs : leurs critères affichent respectivement 2 + 1 points pour une question sur 2 points. Les additionner serait incorrect, car les deux lignes décrivent des niveaux alternatifs et non des points cumulables.

## Ce que fait réellement l'application

1. Les questions `written` suivent un parcours distinct : la validation ordinaire ne leur attribue pas automatiquement les points comme à un QCM ou à une réponse numérique.
2. Le parcours écrit propose une auto-évaluation à partir des critères lorsque la grille est reconnue comme valide. Le calcul de cette estimation additionne les critères cochés et plafonne le résultat au total de la question.
3. Un commentaire IA peut également être demandé. Le retour est contrôlé côté client : nombre de critères, score global et points proposés par critère doivent respecter le barème transmis.
4. Pour les réponses mathématiques développées, la correction déterministe vérifie principalement l'équivalence de la réponse finale (y compris la dernière ligne d'un raisonnement). Elle ne reconstitue pas, de façon générale, la validité de chaque transformation intermédiaire.
5. Le code comporte donc une distinction importante : **la présence d'un barème dans les données ne signifie pas que chaque étape est automatiquement notée**.

## Anomalies et limites identifiées

### 1. Deux grilles à paliers alternatifs non compatibles avec le validateur actuel

- `official-math-2023-q35` — développement de `(6x + 5y)²` : 2 points pour l'identification du double produit manquant, ou 1 point pour une réponse moins complète.
- `official-math-2023-q19` — justification géométrique : 2 points pour la propriété correctement énoncée, ou 1 point pour une justification partielle.

Dans les deux cas, les critères sont représentés comme deux lignes additives alors que le total dépasse le maximum de la question. Le validateur strict les refuse. Il ne faut pas simplement augmenter le maximum ni additionner les deux niveaux : cela modifierait le barème.

### 2. Vingt-deux grilles historiques au format texte

Ces grilles contiennent des indications de correction lisibles, parfois avec des paliers, mais pas de structure `criterion` / `points` utilisable par le calculateur. Leur conversion nécessite de vérifier le barème source question par question ; une conversion automatique risquerait de transformer des alternatives en points cumulables.

### 3. Limite générale de la correction par étapes

La correction déterministe peut reconnaître un résultat final équivalent, mais elle ne vérifie pas toutes les lignes intermédiaires. Pour les questions écrites, le dispositif repose sur la grille d'auto-évaluation et, si elle est disponible, le commentaire IA encadré par le barème. Il ne faut donc pas présenter cette correction comme une validation mathématique complète du raisonnement.

## Décision

Aucune modification de la logique de notation n'est introduite dans cette version. Les deux grilles alternatives et les 22 grilles textuelles demandent une reprise pédagogique fondée sur les barèmes officiels, pas une règle générique de calcul. Le changement le plus sûr est de documenter précisément ces limites et de conserver les points et réponses actuels.

## Contrôles effectués pour la livraison

- Objet `DATA` intégré : extraction et analyse JSON réussies.
- Les contrôles de syntaxe JavaScript et de cohérence des versions sont effectués sur l'archive livrée.
- Archive ZIP : contrôle CRC effectué.
- Aucun test de navigateur, d'interface mobile ou de service IA en production n'est revendiqué.
