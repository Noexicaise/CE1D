# Audit visuel — V10.28.0

## Correction des répétitions

L’affichage des leçons associait le schéma principal (SVG ou illustration HTML) à une seconde rangée de cartes reprenant les mêmes étapes et libellés. Cette répétition alourdissait les fiches et donnait l’impression de deux schémas concurrents.

La seconde rangée a été retirée. Le schéma principal demeure la représentation visuelle de référence ; les légendes et le conseil pédagogique restent affichés. Les illustrations détaillées (écosystème et classification animale, cycle de l’eau, changements d’état, réseau alimentaire, analyse grammaticale et frise des temps) sont conservées.

## Contrôle de couverture

L’audit technique détecte maintenant le conteneur `lesson-diagram`, ce qui inclut les illustrations HTML accessibles, même lorsqu’elles ne contiennent pas de balise SVG. Il ne confond donc plus absence de SVG et absence de support visuel.

## Périmètre préservé

Aucun contenu de cours ou d’exercice n’a été supprimé. Les filtres avancés, priorités CE1D, critères de réussite, paramètres de suivi, profils, données élève et intégration Supabase sont inchangés. Aucune migration SQL et aucune remise à zéro.
