# Revue approfondie des défis de transfert en mathématiques — V15.54.0

Date : 7 décembre 2026  
Base : V15.53.0  
Périmètre : les neuf défis de transfert mathématiques, leurs corrigés, critères et consignes de calculatrice.

## Décisions et corrections

### 1. Nombres — Organiser une collecte

- Vérification : PGCD(168, 120) = 24 ; chaque sachet contient 7 crayons et 5 gommes.
- Le raisonnement peut être présenté par recherche de diviseurs communs ou décomposition. Le choix du PGCD doit être justifié par la recherche du plus grand partage sans reste.
- Calculatrice facultative.
- **Réserve de programme :** la pertinence du vocabulaire et de la procédure PGCD doit être confrontée au référentiel CE1D 2027 effectivement publié/enseigné ; le défi reste un entraînement de transfert, pas un item officiel.

### 2. Calcul — Comparer deux offres

- Vérification : à 37 élèves, les deux offres coûtent 629 € ; à 38, A coûte 641 € et B 646 €. A devient strictement moins chère à partir de 38 élèves.
- Une comparaison de valeurs, un tableau ou une formalisation littérale peuvent être acceptés. La correction ne doit pas imposer l'écriture d'une inéquation si l'élève démontre correctement le seuil autrement.
- Calculatrice facultative ; la démarche doit rester visible.

### 3. Algèbre — Préparer des rangées

- Vérification exhaustive des facteurs dans les intervalles demandés : (12 rangées, 13 sièges) et (13 rangées, 12 sièges).
- Les deux organisations sont bien distinctes si le nombre de rangées et le nombre de sièges par rangée sont des grandeurs orientées. Le corrigé conserve explicitement les deux possibilités.
- Calculatrice facultative ; une recherche systématique des facteurs suffit.

### 4. Géométrie — Vérifier un plan de rampe

- Vérification : longueur = √(3,6² + 0,9²) = √13,77 ≈ 3,71 m ; elle dépasse 3,70 m.
- Le calcul doit être arrondi au centième pour éviter qu'un arrondi au dixième transforme 3,71 en 3,7 et masque le dépassement.
- Calculatrice autorisée et recommandée pour la racine carrée. La modélisation en triangle rectangle et l'identification de l'hypoténuse restent essentielles.

### 5. Solides — Choisir un emballage

- **Correction de l'ambiguïté initiale :** la première version demandait au singulier quel carton convenait, alors que les deux contenaient les 24 boîtes.
- Nouvelle consigne : déterminer si les deux cartons conviennent, puis lequel évite les emplacements inutilisés.
- Vérification : 20 × 15 × 10 cm accueille 4 × 3 × 2 = 24 cubes ; 25 × 15 × 10 cm accueille 5 × 3 × 2 = 30 cubes. Les deux conviennent ; le premier n'a aucun emplacement inutilisé, le second en a six.
- Calculatrice facultative ; schéma ou tableau de dimensions recevable.

### 6. Grandeurs — Adapter une recette et son budget

- Vérification : coefficient 7/4 ; 525 g de riz nécessaires ; deux paquets achetés pour 3,60 € ; légumes 4,20 € ; total payé 7,80 €.
- Le corrigé distingue explicitement la quantité nécessaire (525 g) de la quantité achetée (1 000 g). Les 475 g restants ne sont pas soustraits du prix payé.
- Calculatrice autorisée ; toute démarche proportionnelle correcte est recevable.

### 7. Fractions — Répartir des portions restantes

- Vérification : 3/8 + 1/3 = 17/24 ; reste 7/24 ; 7/24 < 1/3 (= 8/24).
- Un schéma correctement gradué et un calcul avec dénominateur commun sont deux voies recevables.
- Calculatrice facultative ; les étapes doivent être visibles.

### 8. Données — Choisir un horaire à partir de données

- Vérification : moyenne 55 ; médiane 48.
- La médiane est une réponse argumentée plausible pour représenter une valeur habituelle en présence de la valeur élevée 82, mais elle n'est pas une vérité universelle : l'élève peut discuter le choix à condition de justifier la mesure et de rappeler que quatre observations constituent un petit relevé.
- Calculatrice facultative.

### 9. Probabilités — Évaluer un jeu équitable

- Vérification : gain moyen = 2 points ; à 0,50 € le point, valeur moyenne = 1 €, inférieure au prix de 1,50 €.
- Il faut distinguer le gain moyen théorique du résultat d'une partie particulière. « Non équitable pour le joueur » signifie ici que la valeur moyenne du gain est inférieure au coût, et non que chaque joueur perd nécessairement.
- Calculatrice autorisée.
- **Réserve de programme importante :** le calcul d'espérance pondérée et sa terminologie peuvent dépasser les attendus du CE1D selon le référentiel applicable. À conserver comme défi d'approfondissement uniquement tant que leur présence dans les attendus 2027 n'est pas confirmée.

## Ajustements d'interface

- La phrase générique « tu peux utiliser la calculatrice si nécessaire » est remplacée par une indication spécifique à chaque défi.
- La consigne est présentée au-dessus de la réponse, afin de rendre explicites les conditions de calculatrice avant le démarrage.
- Les défis restent non notés, non persistés et sans appel au correcteur IA ; aucun point ni réussite n'est accordé.

## Limites de l'audit

Cette revue vérifie les calculs, la cohérence interne des consignes et les possibilités de démarche. Elle ne constitue pas une validation officielle du programme CE1D 2027 : les deux réserves explicites (PGCD et espérance) doivent être confrontées aux documents normatifs définitifs. Aucun corrigé IA en direct, appel OpenAI, appel Supabase ou test navigateur réel n'a été effectué.

## Contrôles

Le script `scripts/audit-math-transfer-v15.54.0.py` vérifie les neuf activités, les résultats numériques, la consigne de calculatrice, la correction du défi des solides, l'absence de notation et les métadonnées de version.
