# Audit espace parent — V16.31.0

## Défauts constatés sur la capture
- La barre latérale parentale conservait un fond blanc en thème sombre, avec des libellés peu lisibles.
- Le tableau de bord conservait une grille latérale + contenu trop large pour les fenêtres étroites.

## Corrections
- Couleurs de la sidebar basées sur les variables de thème (`--card`, `--ink`, `--line`, `--green2`, `--green`).
- États normal, survolé et actif explicitement traités en thème sombre.
- Passage à une grille parentale en une colonne sous 1100 px.
- Largeurs minimales des enfants de grille remises à zéro, contrôles et tableaux contraints au conteneur.
- Navigation en deux colonnes sur mobile, puis une colonne sous 380 px.

## Vérifications
- Contrôle syntaxique JavaScript à effectuer séparément ; cette version ne modifie pas les scripts applicatifs.
- Les règles CSS ont été ajoutées sans modifier les profils, historiques, progressions, paramètres d'authentification ni Supabase/RLS.
- Le rendu réel doit encore être confirmé dans le navigateur aux largeurs 1440, 1024, 866, 600 et 375 px, ainsi qu'en thème clair/sombre.
