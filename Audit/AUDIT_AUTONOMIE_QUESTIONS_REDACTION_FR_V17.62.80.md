# Audit – V17.62.80

## Problème constaté
Les questions de production écrite FR-Q043 et FR-Q044 faisaient référence à une nouvelle ou à un récit lu dans le premier bloc. Cette dépendance rendait la tâche injuste si le texte n’avait pas été vu, était différent ou n’était pas accessible au moment de la rédaction.

## Correction
- Chaque question contient désormais son propre récit-support original, affiché avec sa consigne.
- Les consignes ne renvoient plus à un bloc précédent.
- Les indices et remédiations ont été reformulés pour renvoyer au récit fourni dans la question.
- Les grilles restent sur 15 points ; les critères de cohérence narrative et de qualité de langue sont conservés.
- Le support est propre à chaque question et n’est plus remplacé par le récit aléatoirement sélectionné dans le bloc 1.

## Contrôles effectués
- Syntaxe des scripts JavaScript intégrés : vérifiée avec Node.js.
- Présence des deux récits-supports dans les objets de questions : vérifiée.
- Absence des anciennes références au premier bloc dans les deux consignes : vérifiée.
- Cache versionné en V17.62.80.

## Limite
Aucun test interactif dans un navigateur ni test en production n’a été effectué.
