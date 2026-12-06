# Correctif graphique — V10.43.0

## Constat
L’écran des examens blancs mélangeait des cartes `<button>` et `<section>` avec des comportements d’alignement différents. La carte Sciences semblait vide en haut, tandis que la carte de l’examen complet ne présentait pas d’action explicite.

## Modifications
- Grille d’examens avec hauteur de ligne cohérente et cartes étirées de manière uniforme.
- Contenu de chaque carte aligné en haut.
- Sciences utilise désormais la même structure de carte que Français, Mathématiques et Néerlandais, avec les deux formats annoncés (15 et 30 questions).
- La carte de l’examen complet affiche un bouton visuel d’appel à l’action tout en conservant son comportement cliquable.
- Retours à la ligne contrôlés pour éviter les boutons trop étroits.

## Périmètre
Aucun changement Supabase, aucune migration, aucune modification des progressions ou des questions.
