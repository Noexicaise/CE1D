# Audit approfondi de la théorie mathématique — V16.1.0

## Périmètre
Relecture des neuf chapitres de mathématiques de la version 16.0.0 : numération, calcul, algèbre, géométrie, solides, grandeurs/proportionnalité, fractions, statistiques et probabilités. L’audit porte ici sur la correspondance entre le contenu théorique de référence et les sections effectivement développées dans les leçons, ainsi que sur les exemples guidés et les méthodes.

## Constat principal
Les notions figuraient souvent dans le bloc théorique synthétique, mais plusieurs n’étaient pas développées dans les sections de leçon destinées à l’apprentissage. Un élève pouvait donc rencontrer une notion dans le résumé sans bénéficier d’une explication progressive, d’un exemple ou d’une méthode associée.

## Compléments intégrés
- **Numération :** nombres premiers, PGCD et PPCM, avec distinction des usages.
- **Calcul :** division de puissances de même base et condition d’application.
- **Algèbre :** traduction d’un problème en équation, résolution et vérification contextualisée.
- **Géométrie :** distinction médiane/hauteur/bissectrice/médiatrice ; étapes de construction des transformations, dont la rotation.
- **Solides :** lecture des vues orthogonales, perspective cavalière, conversions et contrôle des volumes.
- **Grandeurs :** relations distance-vitesse-durée et cohérence des unités.
- **Fractions :** fraction d’une quantité ; conversion fraction-décimal-pourcentage.
- **Statistiques :** médiane avec effectif pair et impair ; construction d’un graphique en ligne.

## Taxonomie
Les sections de leçon mathématiques disposent maintenant d’un `theoryType` et d’un `learningStage`. Les valeurs manquantes ont été complétées avec `explanation` et `understand`, sans reclasser arbitrairement les contenus existants.

## Limites et suites
- Les ajouts enrichissent la théorie ; ils ne constituent pas encore des activités distinctes de découverte, d’évaluation autonome ou de transfert.
- Les exemples et explications devront encore être confrontés systématiquement aux socles et aux épreuves officielles, en pondérant les sessions 2026 à 2022 de façon dégressive.
- Les schémas interactifs et la qualité d’affichage dans le navigateur n’ont pas été validés par un test E2E dans cette phase.
- Les questions, examens, barèmes, profils, progression et paramètres Supabase/RLS n’ont pas été modifiés.

## Validation
Contrôle de structure JSON, présence des taxonomies, conservation des 9 chapitres et des questions, contrôle de syntaxe des scripts JavaScript et intégrité de l’archive.
