# Audit des transformations géométriques — V15.18.0

Date : 6 décembre 2026  
Base : Cap-CE1D V15.17.0  
Périmètre : transformations géométriques du chapitre Géométrie.

## 1. Constat à partir de la matrice des Socles

La matrice `MATRICE_SOCLES_MATHEMATIQUES_V10.61.0.md` identifie la compétence 38 comme « Reconnaître et caractériser translation, symétrie axiale et rotation » et la compétence 42 comme « Décrire l’effet d’une transformation sur les coordonnées ». Elle signale une couverture limitée (3 rattachements pour la compétence 38) et recommande de renforcer la variété des transformations et leurs effets sur les coordonnées.

La banque travaillait surtout la symétrie axiale, avec des changements de signe dans les coordonnées. La translation et la rotation n’étaient pas illustrées par des exercices dédiés dans le chapitre Géométrie.

## 2. Ajouts V15.18.0

Trois exercices originaux ont été ajoutés :

| Identifiant | Compétence | Barème | Objectif |
|---|---|---:|---|
| `geometrie-transform-translation-001` | 38, 42 | 2 | Appliquer un vecteur de translation aux coordonnées. |
| `geometrie-transform-rotation-001` | 38, 42 | 2 | Déterminer l’image d’un point par un quart de tour antihoraire de centre O. |
| `geometrie-transform-isometries-001` | 38 | 1 | Identifier les propriétés conservées par translation et rotation. |

Les réponses et explications détaillent les règles de transformation. Les deux exercices de coordonnées utilisent un tableau à compléter ; le troisième est un QCM.

## 3. Périmètre des examens blancs

Les trois items portent sur des compétences explicitement présentes dans les Socles. Toutefois, leur présence n’a pas été établie dans les questionnaires CE1D récents consultés dans le cadre de cet audit. Ils sont donc marqués `examEligibility: practice-only` : ils enrichissent la préparation et la consolidation, mais ne sont pas injectés dans le générateur d’examens blancs calibré sur les épreuves récentes. Cette distinction évite de confondre couverture des Socles et fréquence observée dans les épreuves officielles.

## 4. Contrôles

À vérifier par le script de qualité : présence unique des trois identifiants, cohérence des réponses et profils de tâches, conservation de l’exclusion `practice-only`, décompte global et cohérence des versions. La validation visuelle des tableaux de réponse doit encore être réalisée dans un navigateur. Aucun appel Supabase/OpenAI n’est requis par ces ajouts.

## 5. Limites

Cette évolution ne prétend pas démontrer que translation et rotation seront évaluées dans le prochain CE1D. Elle répond à la couverture des Socles et reste distincte de la sélection des examens blancs fondée sur les formats officiels récents.
