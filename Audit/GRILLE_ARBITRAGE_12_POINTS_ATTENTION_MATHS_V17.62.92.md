# Grille d'arbitrage pédagogique — 12 points d'attention en mathématiques

Version 17.62.92 — document de travail destiné à l'équipe pédagogique.

## Principe
Cette grille rend les critères plus observables sans changer les points des questions sources. Elle distingue résultat, démarche et interprétation. Elle ne doit pas être interprétée comme un barème officiel ni comme une modification automatique du correcteur de l'application.

## Décisions proposées

| Identifiant | Preuve observable à rechercher | Arbitrage recommandé | À ne pas pénaliser deux fois |
|---|---|---|---|
| `math-nombres-justif-001` | Démonstration que 6n est divisible par 3 et exemple numérique valide | Le point de justification est acquis si l'explication établit la propriété; l'exemple illustre, mais ne remplace pas la preuve. Si la consigne exige explicitement les deux, répartir le point selon le sous-critère annoncé avant correction. | Ne pas compter l'exemple comme une seconde preuve complète. |
| `nombres-q022` | 8 × 17,50 = 140; 12 × 6,25 = 75; total après réduction = 200; comparaison au budget | Conserver les 3 points existants. Si le critère du coût des chasubles et du total est partiellement réussi, annoter séparément les deux opérations et appliquer le sous-barème prévu par l'enseignant; ne pas inventer une fraction de point après coup. | Une erreur de multiplication ne doit pas entraîner une seconde pénalité sur le total si la méthode de total est correcte (erreur reportée). |
| `calcul-q022-v2` | Quotient et reste exacts, puis interprétation contextualisée | Séparer dans l'annotation la division de l'interprétation. Une division correcte avec une interprétation erronée doit conserver le crédit du calcul selon les critères prévus. | Ne pas retirer à nouveau le point de calcul pour une mauvaise phrase de conclusion. |
| `math-calcul-multi-001` | Calcul exact et phrase indiquant ce que représente le montant restant | Accepter toute formulation équivalente à « 216 € restent après paiement », avec unité et contexte compréhensibles. | Ne pas exiger les mots exacts du corrigé. |
| `algebre-q021-v2` | Deux quantités recherchées et contrôle des conditions | Accepter une vérification par substitution dans les deux conditions ou une vérification algébrique équivalente. Si une seule quantité est juste, appliquer uniquement les critères explicitement associés à cette quantité. | Ne pas compter deux fois la même substitution comme calcul et vérification si le barème ne le distingue pas. |
| `math-algebre-multi-001` | Résultat et preuve de cohérence | Une vérification numérique correcte OU une conclusion contextualisée suffit lorsque le critère est formulé comme « vérification ou conclusion ». | Ne pas exiger les deux formes de preuve pour un seul point. |
| `math-geometrie-paralleles-001` | Position des angles par rapport aux deux parallèles et à la sécante | Avant utilisation, fournir la figure numérotée avec une convention stable, ou reformuler les positions sans dépendre d'un dessin implicite. Ne pas noter une interprétation d'une figure absente. | Ne pas pénaliser l'élève pour une ambiguïté du support. |
| `math-proportion-multi-001` | Conservation de la somme des volumes et du rapport 3:8 | Annoter les deux contrôles séparément. N'attribuer le point global que selon la règle annoncée; si les deux sont exigés, le signaler dans la consigne/barème. | Ne pas retirer deux fois le même point pour une seule incohérence numérique propagée. |
| `math-grandeurs-justif-001` | 20 % de 120 € = 24 €; prix final = 96 €; explication de la réduction | Distinguer montant de réduction, prix final et justification dans les annotations. Une erreur de soustraction après un calcul correct de 24 € est une erreur distincte. | Ne pas sanctionner à nouveau le calcul de 20 % dans le prix final si l'erreur est seulement reportée. |
| `math-agrandissement-aire-001` | Dimensions agrandies et calcul de leur produit; facteur d'aire 1,5² si demandé | Évaluer l'usage des dimensions agrandies pour obtenir 54 cm². Ne pas imposer le calcul de l'aire initiale s'il n'est pas nécessaire à la consigne. | Ne pas exiger une étape absente de la consigne. |
| `math-stats-mediane-pair-001` | Médiane déterminée après classement; comparaison avec la moyenne et effet de la valeur 14 | Accepter une explication équivalente indiquant que la moyenne est sensible à la valeur élevée alors que la médiane dépend de la position centrale dans la série ordonnée. | Ne pas noter deux fois la seule mention de la valeur 14. |
| `math-probabilites-multi-001` | Probabilité d'un bleu au premier tirage puis au second avec remise; produit 3/10 × 3/10 = 9/100 | Réserver le dernier critère au produit des probabilités et au résultat 9/100. La justification de la remise doit être évaluée une seule fois dans le critère qui la vise déjà. | Ne pas doubler la note de la justification de la remise. |

## Règles transversales de correction
1. Accepter les méthodes équivalentes qui établissent réellement la propriété demandée.
2. En cas d'erreur reportée, distinguer l'erreur initiale des opérations ultérieures correctement menées à partir de cette valeur.
3. N'accorder un crédit partiel que si le barème ou une consigne de correction préalable le prévoit.
4. Ne pas exiger un calcul intermédiaire qui n'est ni demandé ni nécessaire.
5. Toute question dépendant d'une figure doit afficher cette figure dans le même item ou fournir une description non ambiguë.
6. Les décisions proposées doivent être validées par un enseignant avant d'être utilisées comme barème d'évaluation.

## Périmètre et limites
Cette version ajoute une grille d'arbitrage enseignant. Elle ne modifie pas les réponses attendues, les barèmes actifs, les notes, les questions, ni le moteur de correction automatique. La matrice de départ est un audit de 44 entrées issu de `validation/audit-detaille-baremes-mathematiques-v15.39.0.csv`; son ancienneté et le statut « éligibilité non renseignée » de certaines entrées doivent rester visibles lors de toute décision d'usage.
