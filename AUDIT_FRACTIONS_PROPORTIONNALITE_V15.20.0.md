# Audit pédagogique — Fractions et proportionnalité — V15.20.0

## 1. Périmètre et méthode

Analyse des chapitres « Fractions et nombres rationnels » (22 questions en V15.19.0) et « Grandeurs, mesures et proportionnalité » (32 questions en V15.19.0). L’audit distingue les formats techniques (QCM, numérique, tableau, réponse rédigée) des tâches mathématiques réellement demandées.

## 2. Constats sur les fractions

La banque couvrait déjà les fractions équivalentes, la simplification, la comparaison, les opérations, les fractions d’une quantité, les représentations décimales et des problèmes à étapes. Le besoin principal n’était donc pas d’ajouter des exercices de calcul isolé, mais de consolider les transferts entre représentations et la lecture d’une situation contextualisée.

### Ajouts

- `math-fractions-participants-001` : calculer les 3/8 de 240 participants puis déterminer le complément.
- `math-fractions-pourcentage-001` : relier 3/8, 0,375 et 37,5 %, puis calculer l’effectif correspondant dans un groupe de 160 élèves.

## 3. Constats sur la proportionnalité

La banque proposait déjà plusieurs situations de proportionnalité directe : prix, recettes, débit, vitesse, tableaux et pourcentages. Un point pédagogique méritait davantage d’attention : une relation croissante n’est pas nécessairement proportionnelle. La présence d’un forfait fixe constitue un contre-exemple accessible et pertinent.

### Ajouts

- `math-proportion-recette-001` : résoudre une situation de proportionnalité directe en passant par la valeur pour une portion.
- `math-proportion-taxi-001` : calculer deux prix avec un forfait fixe et justifier que le prix n’est pas proportionnel à la distance.

## 4. Barèmes et évaluation

Les quatre exercices sont des réponses rédigées avec critères explicites et corrigés détaillés. Ils s’intègrent au dispositif existant d’évaluation par IA pour les questions écrites. La grille d’auto-évaluation de l’élève reste informative et n’attribue aucun point.

## 5. Référentiel et examens blancs

Les quatre questions sont marquées `examEligibility: practice-only`. Elles ne modifient donc ni la structure ni la pondération des examens blancs. Aucun numéro de compétence des Socles n’est ajouté lorsque le rattachement direct n’a pas été vérifié dans le document source complet. Les nouveaux items sont classés dans le domaine Grandeurs, conformément au classement actuel du chapitre Fractions dans l’application ; ce choix de classement applicatif ne vaut pas attribution d’une compétence numérotée.

## 6. Vérifications

Les contrôles automatisés vérifient les structures de données, l’unicité des identifiants, les barèmes, les profils de nature de tâche, les QCM, la syntaxe JavaScript et l’intégrité de l’archive. Ils ne remplacent pas une validation pédagogique humaine, un test navigateur réel ou un test d’intégration Supabase/OpenAI.
