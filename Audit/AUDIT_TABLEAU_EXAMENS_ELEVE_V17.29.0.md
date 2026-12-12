# Audit V17.29.0 — Tableau de bord des examens blancs côté élève

## Périmètre
Ajout d’une synthèse des examens blancs dans la page « Mes progrès » de l’espace élève.

## Données affichées
- Nombre d’examens blancs terminés.
- Dernier résultat et date.
- Résultats cumulés par matière, pondérés par les points obtenus et possibles, à partir du détail `subjects` conservé dans chaque tentative.
- Huit dernières simulations, de la plus récente à la plus ancienne.

## Règles pédagogiques et limites
- Les examens blancs restent séparés des exercices quotidiens et de leurs moyennes.
- Le seuil de 60 % est affiché comme repère de préparation CE1D, sans prétendre qu’un examen blanc constitue une prédiction fiable de la note officielle.
- Les matières non présentes dans le détail d’une tentative ne sont pas inventées ni extrapolées.
- Les anciennes tentatives sans date ou pourcentage exploitable sont écartées de cette vue, sans être supprimées de l’historique.

## Compatibilité
Lecture seule de `attempts` via `getExamAttempts()`. Pas de nouvelle clé de stockage, pas de migration Supabase, aucune suppression ou transformation des données existantes.

## Contrôles
À effectuer localement : syntaxe des scripts JavaScript intégrés, intégrité ZIP. Non effectués dans cette livraison : test navigateur réel, authentification/synchronisation Supabase, tests de correction IA et déploiement GitHub Pages.
