# Audit ciblé des réponses alternatives et des crédits partiels en sciences — V16.53.0

Date : 8 décembre 2026

## 1. Périmètre et méthode

Relecture de la banque Sciences intégrée à la V16.52.0 : 8 chapitres, 178 questions, dont 55 questions `written` avec grille et 14 questions `text` à réponse courte. Le contrôle porte sur la formulation des critères, les éléments multiples réunis dans un même critère, la reconnaissance des réponses scientifiquement équivalentes et le traitement des valeurs numériques.

La correction des réponses `written` passe par la fonction Supabase `correct-writing` en mode `rubric`. Son code présent dans l’archive demande déjà :
- un crédit partiel pour les éléments réellement démontrés ;
- l’acceptation des formulations et démarches scientifiques alternatives valides ;
- une preuve issue de la réponse pour chaque point attribué ;
- l’absence de double pénalisation ;
- un score égal à la somme des points des critères, borné au maximum de chaque critère.

Cette logique est conservée. Le présent audit rend plusieurs barèmes plus explicites pour éviter que des critères multi-éléments soient évalués de manière tout-ou-rien.

## 2. Modifications apportées

### Crédits partiels explicités

Les critères multi-éléments suivants précisent maintenant comment répartir le point :
- `demarche-var01` : conditions contrôlées et mesures comparables/répétées ;
- `demarche-var02` et `demarche-var11` : deux variables ou conditions à maintenir identiques ;
- `demarche-var08` : deux valeurs documentaires exactes ;
- `vivant-var09` : classement des trois vertébrés ;
- `matiere-var02` : classement et indice expérimental pour chacune des trois situations ;
- `matiere-var04` : classification des quatre mélanges en deux groupes de critères ;
- `corps-var07` : paramètres constants et observations des deux résultats ;
- `environnement-var01` : deux différences appuyées par des valeurs ;
- `environnement-var05` : trois calculs de pourcentage et trois classements ;
- `environnement-var07` : comptage des espèces et des individus dans les deux zones ;
- `environnement-var11` : deux relations entre éléments du milieu et besoins ;
- `histoire-v1637-q01` : calcul de deux pressions ;
- `histoire-v1637-q02` : deux preuves documentaires ;
- `histoire-v1639-q01` : distinction de trois événements.

Les fractions de points ne sont attribuées qu'aux éléments explicitement demandés et observables. Les maxima des questions ne changent pas.

### Cas `environnement-var12`

Le critère global de 2 points réunissait trois bilans annuels. Il est remplacé par quatre critères indépendants de 0,5 point :
- bilan de la forêt : −2 % ;
- bilan de la population de poissons : −3 % ;
- bilan de la nappe : 0 % ;
- cohérence de la présentation des trois résultats et de leurs signes.

Le total reste de 2 points. Cette répartition permet de reconnaître les calculs corrects sans attribuer automatiquement zéro aux trois résultats lorsqu'un seul est erroné.

### Réponses courtes et numérique

- La réponse `Condensation` accepte désormais aussi `Liquéfaction` et ses formulations usuelles : ces termes désignent ici le passage de la vapeur d'eau à l'état liquide.
- La question de pression demandant uniquement une valeur numérique (10 000 Pa, sans unité à saisir) passe du type `text` au type `numeric`, avec une tolérance de 0,01. Les espaces et la virgule décimale sont déjà normalisés par le correcteur numérique. Le libellé « donne uniquement la valeur numérique » est conservé.

## 3. Principes de correction à maintenir

- Accepter les synonymes scientifiques corrects et les explications équivalentes au corrigé, à condition que la relation ou le mécanisme demandé soit réellement expliqué.
- Ne pas attribuer de point sur la seule présence d'un mot-clé si la relation scientifique est fausse ou absente.
- Accorder les points de méthode si une démarche pertinente contient une erreur de calcul isolée, sans valider le résultat erroné.
- Ne pas imposer une unité lorsque la consigne demande explicitement une valeur numérique seule ; à l'inverse, tenir compte des unités lorsqu'elles font partie du critère.
- Ne pas pénaliser deux fois la même erreur.
- Les notes de correction IA restent des estimations pédagogiques et non des notes officielles.

## 4. Contrôles techniques

- Les 8 chapitres et 178 questions de sciences sont conservés.
- Les 55 questions `written` conservent une grille dont la somme est égale au total de la question.
- Les 14 questions `text` courtes restent présentes ; la question de pression est désormais numérique et possède une tolérance explicite.
- L'identifiant de la question de pression et les autres identifiants sont inchangés.
- Le JSON pédagogique est re-parsé ; les trois blocs JavaScript sont contrôlés syntaxiquement.
- Le nombre total de questions toutes matières reste de 900.
- Les profils, scores, progressions, paramètres Supabase/RLS et contenus des autres matières ne sont pas modifiés volontairement.

## 5. Limites

Audit statique du contenu et du code inclus dans l'archive. Aucun appel réel à OpenAI, aucune correction de réponses d'élèves réelles, aucun test de la fonction Supabase en production et aucune validation enseignante n'ont été effectués. Les formulations alternatives et les répartitions de crédits partiels proposées doivent rester soumises à une validation pédagogique humaine.
