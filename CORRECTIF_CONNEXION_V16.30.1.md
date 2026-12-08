# Correctif connexion — V16.30.1

## Référence
Base de travail : archive fournie `Cap-CE1D-V16.30.0-corrections-presentation-export.zip`.

## Cause constatée
Le script principal associait directement `onclick` à `#adaptiveBtn` et `#theoryPdfBtn`. Ces deux éléments ne figurent pas dans le HTML de cette version. Le premier accès à `.onclick` sur `null` provoquait une exception et empêchait l'exécution des instructions suivantes, notamment le déplacement de `#studentLoginCard` dans `#authCards`.

## Correctifs
- Liaisons conditionnelles pour les boutons facultatifs absents.
- Déplacement défensif de la carte élève dans la zone d'accueil et suppression de sa classe `hidden`.
- Liaison explicite de `#portalParentBtn` à `openParentGate`.
- Protection des autres liaisons de navigation facultatives dans les vues d'examen et de chapitre.

## Périmètre préservé
Aucune modification de `DATA`, des banques de questions, des profils, des clés `localStorage`, de Supabase, des fonctions Edge, des migrations SQL ou des politiques RLS.

## Vérifications effectuées
- Les trois scripts JavaScript intégrés sont syntaxiquement valides (`node --check`).
- Les identifiants `adaptiveBtn` et `theoryPdfBtn` sont effectivement absents du HTML de référence.
- Le code qui place la carte élève dans `authCards` est désormais atteint après les liaisons conditionnelles.
- Les fichiers `VERSION.txt`, `CHANGELOG.md`, `README.md` et le pied de page portent la version 16.30.1.

## Limites
L'environnement d'exécution a bloqué l'ouverture locale Chromium (`ERR_BLOCKED_BY_ADMINISTRATOR`). Le parcours navigateur, la connexion Supabase réelle et la fonction Edge `student-access` ne sont donc pas déclarés comme testés.
