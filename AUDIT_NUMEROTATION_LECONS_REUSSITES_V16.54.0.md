# Correctif V16.54.0 — Numérotation des leçons et collection de réussites

## 1. Numérotation des leçons

L’interface affiche déjà un numéro vert sur chaque étape de cours, calculé à partir de sa position (`01`, `02`, etc.). Certains titres comportaient également un préfixe comme `8 · Comprendre les transferts de chaleur`, ce qui produisait une double numérotation.

Le rendu du titre retire maintenant le préfixe numérique initial et ses séparateurs usuels (`·`, `.`, `)`, `-`). Le numéro vert reste inchangé. Le texte du titre, son contenu pédagogique et l’ordre des étapes ne sont pas modifiés.

## 2. Collection de réussites

La collection passe de 41 à 50 badges prédéfinis.

Neuf ajouts :
- 400 questions traitées ;
- 500 questions traitées ;
- 5 chapitres de français confirmés ;
- 5 chapitres de mathématiques confirmés ;
- 5 chapitres de sciences confirmés ;
- 5 chapitres de néerlandais confirmés ;
- 3 examens blancs terminés ;
- 5 examens blancs terminés ;
- 10 examens blancs terminés.

Les badges de maîtrise par matière utilisent `chapterCompetency()` ; ils respectent donc les seuils, tentatives minimales, diversité des questions et validations éventuelles configurés. Ils restent des objectifs de motivation et ne remplacent ni les compétences reconnues dans le suivi pédagogique, ni le seuil officiel du CE1D.

## 3. Préservation des données

Aucune migration Supabase, modification du schéma, suppression d’historique, remise à zéro de progression ou modification de question n’est effectuée.

## 4. Contrôles

- Nombre de sections de leçon comportant un préfixe numérique : 248 dans la banque.
- Nombre de définitions de badges intégrées : 50.
- Syntaxe des blocs JavaScript : contrôlée avec `node --check`.
- Intégrité de l’archive ZIP : contrôlée.
- Authentification et parcours visuels : à revalider dans le navigateur après déploiement.
