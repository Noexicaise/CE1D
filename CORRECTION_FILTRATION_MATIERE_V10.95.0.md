# Correction de l’activité de filtration – Matière – V10.95.0

## Problème constaté

Dans la version 10.94.0, `matiere-var06` demandait d’ordonner quatre étapes : récupérer le liquide filtré, verser le mélange, installer un récipient sous l’entonnoir et placer le papier filtre dans l’entonnoir. L’ordre relatif des deux préparatifs (installer le récipient et placer le papier filtre) n’est pas scientifiquement imposé : ces gestes peuvent être réalisés dans l’un ou l’autre ordre. Un exercice de mise en ordre qui n’accepte qu’une séquence unique risquait donc de pénaliser une démarche valable.

## Correction

L’activité conserve son identifiant `matiere-var06`, son format interactif `ordering`, son niveau, ses 2 points et son rattachement pédagogique. Les quatre étapes sont désormais :

1. Plier le papier filtre pour former un cône.
2. Placer le papier filtre dans l’entonnoir et l’humidifier légèrement pour qu’il adhère aux parois.
3. Positionner l’entonnoir au-dessus du récipient qui recueillera le liquide filtré.
4. Verser doucement le mélange dans l’entonnoir, sans dépasser le bord du papier filtre.

Cette séquence porte sur les gestes de préparation et de réalisation, dans un ordre explicite et cohérent. L’explication rappelle que le solide non dissous constitue le résidu et que le liquide recueilli est le filtrat.

## Conservation

- Identifiant `matiere-var06` conservé.
- Type `ordering` conservé.
- Barème de 2 points conservé.
- Les 22 autres activités du chapitre Matière sont inchangées.
- Les trois autres matières et les sept autres chapitres de Sciences sont inchangés.
- Aucune modification Supabase ni donnée élève.

## Vérifications techniques

- Données JSON intégrées extraites et reparsées.
- Comparaison structurelle : seule l’activité `matiere-var06` diffère de la version 10.94.0.
- Scripts JavaScript inline vérifiés avec `node --check`.
- Manifeste JSON valide.
- Archive ZIP contrôlée avec `testzip()`.
- Vérification statique uniquement ; aucun test navigateur complet n’est revendiqué.
