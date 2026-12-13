# Audit du générateur des examens blancs Sciences — V17.62.13

## Périmètre

Contrôle du générateur long Sciences de 30 questions : quotas par chapitre, séparation en deux blocs, unicité des questions et insertion d'une mission documentaire. Le code de sélection est comparé aux métadonnées des 205 questions Sciences de la V17.62.12.

## Vérification de l'insertion des missions

Le code choisit une mission documentaire dans la banque puis, si elle n'est pas déjà sélectionnée, remplace une question du même chapitre. Une première simulation simplifiée a suggéré un risque de doublon, mais elle ne reproduisait pas le tri pondéré réel de `pickExamQuestions` ; son taux de 13,8 % n'est donc pas retenu.

Le générateur réel de la V17.62.12 a ensuite été exécuté 10 000 fois avec le code et les données de l'application : aucun doublon ni aucune absence de mission n'a été observé. Les 205 identifiants Sciences de la banque sont également uniques. Le contrôle ajouté en V17.62.13 est donc un garde-fou défensif : si une évolution future du classement fait qu'une mission est déjà sélectionnée, elle ne sera pas insérée une seconde fois.

## Correction défensive

Avant toute substitution, le générateur vérifie désormais si l'identifiant de la mission est déjà présent. Dans ce cas, il conserve l'examen tel quel. Si la mission est absente, la substitution ciblée dans le même chapitre est effectuée comme auparavant. Le nombre de questions, les quotas par chapitre et les deux blocs ne changent pas.

## Composition attendue

| Chapitre | Bloc 1 | Bloc 2 | Total |
|---|---:|---:|---:|
| Êtres vivants | 4 | 2 | 6 |
| Corps humain | 3 | 2 | 5 |
| Énergie | 6 | 3 | 9 |
| Matière | 3 | 1 | 4 |
| Air, eau et sol | 2 | 1 | 3 |
| Environnement | 1 | 0 | 1 |
| Démarche scientifique | 1 | 0 | 1 |
| Histoire de la vie et des sciences | 0 | 1 | 1 |
| **Total** | **20** | **10** | **30** |

La composition est indicative et fixe par chapitre ; le choix des questions à l'intérieur de chaque chapitre reste aléatoire et tient compte de l'historique récent.

## Préservation

Aucune question, réponse, explication, grille, barème, identifiant ni donnée de progression n'a été modifié. Seul le garde-fou d'insertion de mission dans `buildLongScienceExam` a changé.

## Vérifications locales

- 205 identifiants Sciences présents et uniques.
- Simulation du code réel de la V17.62.12 avant correction : 10 000 tirages, aucun doublon, une mission par examen.
- Simulation du code réel V17.62.13 : 10 000 tirages, 30 questions par examen, 20 dans le bloc 1 et 10 dans le bloc 2 ; aucune répétition d'identifiant ; une mission documentaire présente dans chaque simulation.
- Sur les 300 000 questions tirées après correction, répartition des niveaux : 19,1 % niveau 1, 61,0 % niveau 2 et 19,9 % niveau 3. Cette répartition décrit le générateur ; elle n'est pas présentée comme une pondération officielle CE1D.
- Les types de tâches sont variés : réponses construites, associations, réponses textuelles, QCM, mises en ordre, tableaux, réponses numériques et constructions.
- Vérification syntaxique des scripts JavaScript inline et du service worker.
- Archive ZIP contrôlée intégralement.

## Limites

Il s'agit de simulations locales du générateur et de contrôles statiques. Aucun test de navigation réel, de passation chronométrée sur appareil, d'appel Supabase/OpenAI ou de déploiement GitHub n'a été effectué. Les proportions par domaine restent des cibles de préparation ; elles ne constituent pas une reproduction exacte de chaque épreuve officielle.
