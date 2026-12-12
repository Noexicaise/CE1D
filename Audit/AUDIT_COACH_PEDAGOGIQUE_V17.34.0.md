# Audit V17.34.0 — Parcours guidé du coach pédagogique

## Objet
Le coach quotidien propose désormais un parcours en trois temps à partir du chapitre prioritaire déjà calculé par V17.33.0 : réactivation de la théorie, entraînement court et défi adaptatif.

## Modifications
- Remplacement de l'action unique « Commencer ma séance » par trois actions explicites.
- « Réviser la théorie » ouvre le chapitre en mode théorie.
- « 5 exercices » ouvre directement une session de cinq questions maximum.
- « Défi adaptatif » lance une session de cinq questions maximum avec le réglage adaptatif existant.
- Les actions restent désactivées si le jour n'est pas disponible, si la séance est déjà déclarée terminée ou si aucun chapitre n'est disponible.
- La validation de la séance reste déclarative ; elle ne modifie pas les scores et ne certifie pas la maîtrise.

## Réutilisation
Le parcours réutilise `openChapter`, `startQuiz`, les mécanismes de brouillon, de correction et d'enregistrement déjà présents. Aucun contenu d'exercice ni examen officiel n'a été modifié.

## Contrôles
- Vérification syntaxique des scripts JavaScript intégrés avec Node.js.
- Contrôle de présence des trois actions et de leurs gestionnaires.
- Contrôle d'intégrité de l'archive ZIP.

## Limites
Aucun test de bout en bout dans un navigateur, sur iOS/iPadOS, avec Supabase ou avec le correcteur IA n'a été effectué. Aucun déploiement GitHub Pages n'a été réalisé. Les trois étapes constituent un parcours conseillé ; l'application ne certifie pas automatiquement que la théorie a été lue ni que chaque exercice a été compris.
