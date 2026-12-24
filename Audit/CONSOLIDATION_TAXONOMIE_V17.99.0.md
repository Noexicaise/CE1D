# Consolidation du registre de taxonomie — V17.99.0

## Objectif

Corriger les écarts identifiés lors de l'audit transversal V17.98.0 entre les valeurs réellement utilisées dans les taxonomies des questions et le registre global `DATA.taxonomy.dimensions`.

## Modifications

- Ajout de 22 domaines manquants au registre global, sans renommer ni modifier les domaines déjà présents dans les questions.
- Ajout du niveau `4`, avec le libellé déjà utilisé par les questions : « Inférence approfondie ».
- Ajout des types d'exercices `justification`, `oral-interaction` et `oral-production`.
- Conservation de tous les identifiants existants ; aucun identifiant déjà présent n'a été remplacé.
- Aucun énoncé, corrigé, barème, audio, image ou autre média pédagogique n'a été modifié.

## Contrôles après modification

Les valeurs utilisées dans les taxonomies des 1 504 questions ont été comparées au registre global :

| Dimension | Valeurs observées | Valeurs manquantes |
|---|---:|---:|
| Matière | 4 | 0 |
| Domaine | 42 | 0 |
| Niveau | 4 | 0 |
| Priorité | 4 | 0 |
| Type d'exercice | 12 | 0 |
| Étape pédagogique | 3 | 0 |

- Aucun identifiant dupliqué dans les listes de valeurs du registre.
- Le JSON `DATA` a été réextrait et analysé après modification.
- Les domaines préexistants ont été conservés, même lorsqu'ils ne sont pas utilisés actuellement par une question.
- Les libellés ajoutés sont des libellés de catalogage ; ils ne changent pas le contenu ni la signification des compétences pédagogiques.

## Limites

Ce contrôle vérifie la présence des valeurs dans le registre central. Il ne prouve pas à lui seul que chaque filtre de l'interface les affiche correctement dans tous les parcours de l'application. Aucun test navigateur ou appareil réel n'est revendiqué dans ce rapport.

## Conclusion

Le registre global contient désormais toutes les valeurs de taxonomie effectivement observées dans les quatre banques de questions. La correction est additive et limitée aux métadonnées centrales.
