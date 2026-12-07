# Audit des solides et de la géométrie dans l’espace — V15.59.0

Date : 7 décembre 2026  
Base : Cap-CE1D V15.58.0  
Périmètre : chapitre « Solides, vues, patrons et volumes », ateliers existants, cohérence des unités et transferts entre objets 3D et représentations planes.

## 1. État de la banque existante

Le chapitre contient 34 questions. La théorie couvre le vocabulaire des solides, prismes, pyramides, cylindres, cônes, boules, patrons, vues orthogonales, perspective cavalière, volumes et conversions.

La répartition est inégale : plusieurs questions portent sur le calcul direct du volume d’un pavé droit (`solides-q005`, `q011`, `q013`, `q015`, `q016`, `q021`), tandis que les représentations 3D/2D sont évaluées par un nombre plus limité d’items (`q012`, `q026`, `q028`, `q032`, `q033`). Les patrons sont abordés pour le cube et le cylindre (`q004`, `q023`, `q027`, `q031`).

Les trois contextes d’aquarium (`solides-q029`, `solides-q033-v2`, `math-solides-multi-001`) partagent une stratégie de volume et conversion, même si les inconnues et les données diffèrent. L’audit V15.17.0 avait déjà signalé cette proximité et transformé `solides-q029` en problème inverse. Les trois items sont conservés sans duplication supplémentaire.

## 2. Renforcement ajouté

Nouveau support autonome `atelier-solides-espace.html`, relié au chapitre Solides :

1. Prisme droit à base triangulaire : aire d’une section triangulaire, puis volume.
2. Solide composé de deux pavés : décomposer, calculer chaque volume et additionner ; expliciter pourquoi un pavé unique de hauteur constante ne convient pas.
3. Vues orthogonales : retrouver les dimensions visibles de face, de dessus et de côté.
4. Patron latéral d’un cylindre : relier la longueur du rectangle à la circonférence de la base et calculer l’aire latérale.

Le corrigé adulte est séparé et totalise 16 points indicatifs. Les unités (cm²/cm³) sont explicitées. La calculatrice est inutile pour A à C et facultative pour D. La fiche reste un support autonome d’entraînement, non noté, sans appel IA.

## 3. Précautions de programme et de notation

- Les activités sont originales et complémentaires ; elles ne sont pas présentées comme des items officiels ni comme une prédiction du CE1D 2027.
- Les questions de la banque ne sont pas modifiées, promues ou repondérées. Les 34 questions du chapitre Solides restent inchangées.
- Les exercices de volumes du cylindre et de prisme sont conservés comme approfondissement ; leur présence dans la théorie ne vaut pas confirmation de leur évaluation au CE1D 2027.
- Les schémas sont illustratifs, pas à l’échelle. La fiche n’évalue pas automatiquement la lecture de dessins produits par l’élève.

## 4. Contrôles

Le script `scripts/audit-solids-space-v15.59.0.py` vérifie les quatre situations, les résultats numériques, la séparation du corrigé adulte, l’absence de notation automatique, l’intégration au chapitre et le maintien des 34 questions.

Limites : contrôles statiques uniquement ; pas de test navigateur réel, de validation d’impression physique ni de validation pédagogique externe. Aucun appel à l’API OpenAI ou Supabase.
