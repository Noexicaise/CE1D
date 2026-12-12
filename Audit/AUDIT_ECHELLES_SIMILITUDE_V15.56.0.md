# Audit ciblé — Échelles, agrandissements et réductions — V15.56.0

## 1. Constat de départ et rectification

La V15.55.0 avait signalé une couverture fragile des échelles et des agrandissements/réductions. La revue du contenu réel de la banque a permis de retrouver quatre exercices déjà présents depuis une version antérieure (V15.19.0) :
- `math-echelle-carte-001`
- `math-echelle-distance-002`
- `math-agrandissement-aire-001`
- `math-reduction-perimetre-aire-001`

Ces quatre exercices sont tous `practice-only`. Ils ne sont donc pas comptabilisés comme questions éligibles aux examens blancs. La V15.55.0 décrivait correctement leur faible présence dans le vivier d'examen, mais la formulation de la priorité pouvait laisser croire que les contenus n'existaient pas du tout dans la banque. Cette distinction est clarifiée ici.

## 2. Compléments V15.56.0

Quatre exercices rédigés ont été ajoutés dans le chapitre « Grandeurs, mesures et proportionnalité » :
1. **Itinéraire sur une carte** : additionner deux tronçons, puis utiliser une échelle 1:20 000.
2. **Comparer deux plans** : retrouver l'échelle inconnue d'un second plan à partir d'une distance réelle commune.
3. **Agrandissement et périmètre** : déterminer les dimensions et le périmètre après un agrandissement de rapport 2.
4. **Jardin sur plan** : représenter un rectangle à l'échelle 1:300 et vérifier le rapport des périmètres.

La banque contient maintenant huit exercices ciblés sur ces familles (quatre préexistants et quatre nouveaux).

## 3. Décision d'éligibilité

Les quatre nouveaux exercices restent `practice-only`, comme les quatre exercices préexistants. Ils enrichissent l'entraînement, mais ne sont pas injectés dans les examens blancs. Ce choix évite de déduire une éligibilité à partir de la seule présence d'une compétence dans un référentiel ou d'un item ponctuel dans une épreuve passée.

Les exercices d'agrandissement/réduction qui dépassent l'application directe d'une échelle sont présentés comme des approfondissements pédagogiques. Aucun numéro de compétence directe supplémentaire n'est inventé.

## 4. Barèmes et correction

Les quatre nouveaux exercices sont des réponses rédigées :
- itinéraire : 4 points ;
- comparaison de plans : 4 points ;
- agrandissement et périmètre : 4 points ;
- jardin sur plan : 5 points.

Chaque critère de correction est explicite et la somme des critères correspond au total de points. La correction par le module IA reste le mécanisme de notation des réponses rédigées ; l'auto-évaluation de l'élève ne distribue aucun point.

## 5. Contrôles mathématiques indépendants

Le script `scripts/audit-scale-similarity-v15.56.0.py` vérifie les huit identifiants, les types, les statuts `practice-only`, la somme des barèmes et les calculs suivants :
- itinéraire : 1 140 m = 1,14 km ;
- échelle du plan B : 1:40 000 ;
- périmètre agrandi : 34 cm ;
- dimensions du jardin sur le plan : 6 cm × 4 cm ;
- périmètre du dessin : 20 cm, soit 1/300 du périmètre réel.

## 6. Limites

Il s'agit d'exercices originaux de consolidation, pas de reproductions de questions officielles. L'audit ne certifie pas qu'ils apparaîtront au CE1D 2027. Les contrôles automatisés ne remplacent pas une validation par un enseignant, un test navigateur ou un essai d'impression.
