# Audit – Examen blanc Sciences structuré par dossiers documentaires

**Version :** 17.62.16  
**Base :** V17.62.15  
**Périmètre :** générateur de l'examen long Sciences (`buildLongScienceExam`) et présentation de l'examen.

## Objectif

La V17.62.15 avait ajouté deux dossiers originaux multi-documents, mais le générateur n'en garantissait qu'un seul par simulation. Cette version transforme l'examen long de Sciences en une évaluation structurée par deux dossiers complémentaires, répartis entre les deux blocs chronométrés.

## Structure obtenue

- **30 questions au total**, sans modification de la durée ni des deux blocs.
- **Bloc 1 : 20 questions**, avec le dossier « Quel matériau ralentit le mieux le refroidissement de l’eau ? » (énergie / isolation thermique).
- **Bloc 2 : 10 questions**, avec le dossier « Le ruisseau près de l’école est-il en bonne santé ? » (air, eau et sol / qualité de l'eau).
- Chaque dossier présente trois documents et une grille de correction de 8 points ; les deux dossiers représentent donc 16 points dans la simulation.
- Le barème global reste calculé à partir des questions effectivement sélectionnées ; il n'est pas présenté comme un barème officiel.

## Règle du générateur

Pour chacun des deux dossiers requis :
1. rechercher le dossier dans le chapitre concerné ;
2. le conserver s'il figure déjà dans la sélection de base ;
3. sinon, remplacer une question non rédigée du même chapitre et du même bloc ;
4. ne jamais augmenter le nombre de questions ni déplacer le dossier dans l'autre bloc.

Cette règle évite les doublons et garantit la présence des deux dossiers sans ajouter de questions au total.

## Vérifications réalisées

- Simulation du **code réel** de `buildLongScienceExam` sur 10 000 tirages : 0 anomalie.
- À chaque tirage : 30 questions, 30 identifiants distincts, 20 questions au bloc 1, 10 au bloc 2, exactement un exemplaire de chacun des deux dossiers.
- Le total de points observé varie selon les autres questions tirées (74 à 97 points sur l'échantillon) ; ce total demeure un barème interne variable et non une reproduction du barème officiel.
- Les grilles des deux dossiers totalisent chacune exactement 8 points.
- Comparaison profonde des banques entre V17.62.15 et V17.62.16 : les 280 questions Français, 489 Mathématiques, 207 Sciences et 231 Néerlandais sont strictement identiques.
- Les six blocs JavaScript intégrés passent `node --check` ; `service-worker.js` passe également le contrôle de syntaxe.
- `VERSION.txt`, README, CHANGELOG, manifeste, trois pieds de page et cache du service worker sont synchronisés en V17.62.16.
- Archive ZIP testée intégralement.

## Limites

Aucun test navigateur réel, test mobile, test Supabase/OpenAI en production ni déploiement GitHub n'a été effectué. Le test du générateur est une simulation Node du code applicatif et de ses dépendances locales, pas une passation utilisateur de bout en bout.

## Conclusion

L'examen blanc long Sciences conserve sa structure de 30 questions et ses deux blocs, mais il comprend désormais systématiquement deux dossiers documentaires distincts. Les exercices historiques et les progressions des élèves ne sont pas modifiés.
