# Audit transversal — V16.56.0

Date : 08/12/2026

## 1. Temps de révision

Le code d'enregistrement incrémente simultanément `usage.seconds` et `usage.currentSeconds`. `seconds` est le cumul total ; `currentSeconds` est le sous-compteur de la session ouverte, remis à zéro à la fermeture de session. Les additionner dans les totaux affichés et dans le badge des cinq heures doublait donc le temps de la session en cours. Les trois usages (élève, parent, badge) utilisent maintenant `usage.seconds` seul.

## 2. Activité et régularité

Les badges de jours et semaines actifs s'appuyaient partiellement sur les tentatives d'exercices, alors que le badge « Assidu » et le tableau parent incluent aussi les sessions de travail. Une fonction commune agrège les dates des tentatives, des sessions fermées et de la session active. Les objectifs de régularité utilisent maintenant cette même définition.

## 3. Anciennes réponses et compétences

Les réponses récentes enregistrent `competencyId` au niveau de chaque réponse. Des enregistrements plus anciens peuvent ne pas posséder ce champ, bien que la question source comporte une compétence. Le calcul de maîtrise reconstruit alors la compétence à partir de `questionIndex` et des métadonnées de la banque. Il reconstruit également l'identifiant de question afin que la règle des deux questions distinctes reste effective. Les réponses sans index exploitable ne sont pas artificiellement attribuées.

La détection du suivi par compétence vérifie maintenant la présence effective de métadonnées. Les chapitres dépourvus de compétence peuvent retomber sur le suivi global. Le fallback est spécifique à la matière.

## 4. Recommandations

Les compétences maîtrisées restent exclues. Les notions non commencées passent avant les notions déjà travaillées ; à fragilité égale, la priorité CE1D sert maintenant de départage, avant le nombre de tentatives.

## 5. Espace parent

Le nombre de tentatives affiché au niveau du chapitre compte les tentatives d'entraînement du chapitre. L'historique indique explicitement s'il s'agit d'un entraînement ou d'un examen blanc.

## 6. Badges

L'audit du code source a révélé que la collection annoncée à 50 dans la documentation précédente ne contenait en réalité que 49 appels de définition. Un cinquantième badge, « Curiosité » (5 chapitres différents), est ajouté pour atteindre réellement le nombre rond demandé. Le badge « Solide comme un roc » conserve son seuil de 8 réponses sur 10, désormais décrit correctement.

## 7. Contrôles et limites

- 50 badges prédéfinis intégrés, titres et identifiants uniques.
- 4 banques de questions présentes.
- Métadonnées de compétence présentes sur les questions de la version contrôlée.
- 3 blocs JavaScript soumis à `node --check`.
- Un seul pied de page dans le DOM de l'application ; le pied de page du rapport imprimable, distinct, est lui aussi synchronisé en V16.56.0.
- VERSION, README, CHANGELOG et pied de page synchronisés.
- Intégrité CRC de l'archive vérifiée.

Les données réelles des profils n'étant pas disponibles dans cet audit statique, le recalcul des réussites sur des historiques anciens, l'authentification, la synchronisation multi-appareils et le rendu des rapports parent restent à valider dans le navigateur. Aucune donnée utilisateur n'a été modifiée pendant la préparation de cette archive.
