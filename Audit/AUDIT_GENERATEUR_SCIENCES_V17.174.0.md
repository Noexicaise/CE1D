# Audit du générateur de Sciences — V17.174.0

Date : 30/12/2026  
Base : archive complète V17.173.0  
Périmètre : fonction `buildLongScienceExam()` et métadonnées de version.

## Anomalie identifiée

La V17.173.0 sélectionnait d'abord les questions par chapitre, puis tentait d'atteindre 90 points avec une recherche locale aléatoire (recuit simulé, 12 000 itérations). Cette méthode pouvait renvoyer un tableau vide même lorsqu'une composition conforme existait. Le résultat dépendait de la trajectoire aléatoire et ne garantissait donc pas la réussite de la génération.

## Correction

La sélection est maintenant réalisée par programmation dynamique :
- respect des quotas fixes : 20 questions au bloc 1 et 10 au bloc 2, avec la répartition prévue par chapitre ;
- sélection de 30 questions distinctes ;
- maintien obligatoire des dossiers `sci-dossier-isolation-materiaux-001` et `sci-dossier-qualite-ruisseau-001` dans leurs blocs respectifs ;
- total exact de 90 points ;
- minimisation des réutilisations : questions inédites d'abord, questions des examens plus anciens ensuite, questions du dernier examen en dernier recours.

## Validation automatisée

Le test exécute 1 000 générations consécutives en faisant glisser l'historique des deux examens précédents. Résultat :
- 1 000 examens retournés ;
- 1 000/1 000 à 30 questions ;
- 1 000/1 000 à 90 points ;
- 1 000/1 000 avec 20 questions au bloc 1 et 10 au bloc 2 ;
- 1 000/1 000 respectent les quotas par chapitre ;
- aucun doublon d'identifiant dans un examen ;
- les deux dossiers obligatoires sont présents dans chaque examen.

Le test est exécuté sur la fonction JavaScript de la version et sur les données Sciences extraites de `DATA.sci`.

## Limites

Ce test vérifie les contraintes techniques et arithmétiques du générateur. Il ne valide pas à lui seul la qualité pédagogique des questions, la pertinence des corrections ni le rendu dans un navigateur réel. Aucun déploiement GitHub Pages n'a été effectué.
