# Audit – Affichage des liens du module Sciences – V17.62.81

## Problème constaté
Dans le panneau « Laboratoire interactif Sciences » du choix de questionnaire, les liens étaient des ancres inline placées dans un paragraphe. Le padding vertical des boutons et le retour à la ligne du texte pouvaient produire des lignes visuellement superposées, comme sur la capture fournie.

## Correction
- Les neuf liens sont regroupés dans `.science-workshop-links`, conteneur flex avec `flex-wrap` et `gap`.
- Chaque lien devient `inline-flex`, avec `box-sizing:border-box`, `min-width:0`, `max-width:100%` et `line-height` explicite.
- Sur petits écrans, les liens sont présentés en colonne et occupent la largeur disponible.
- Les destinations et libellés des liens sont inchangés.

## Contrôles
- Présence des neuf liens et vérification de leurs destinations locales.
- Vérification du nom de cache et de la synchronisation des versions.
- Contrôle syntaxique du JavaScript inline et du service worker.
- Intégrité de l’archive ZIP.

Aucun test visuel en navigateur n’est revendiqué.
