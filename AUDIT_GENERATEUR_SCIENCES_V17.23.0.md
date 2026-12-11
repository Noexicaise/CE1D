# Audit du générateur de simulations Sciences — V17.23.0

## Périmètre

Analyse du générateur long `buildLongScienceExam` dans `index.html`, de sa sélection par chapitre et du mécanisme de diversité des formats. Les épreuves officielles 2022–2026 ne sont pas modifiées par cette évolution.

## Fonctionnement avant correction

Une simulation Sciences longue contient 30 questions. Les quotas sont fixes :

| Chapitre | Questions par simulation |
|---|---:|
| Sciences du vivant | 6 |
| Corps humain | 5 |
| Énergie | 9 |
| Matière | 4 |
| Air, eau et sol | 3 |
| Environnement | 1 |
| Démarche scientifique | 1 |
| Histoire des sciences | 1 |
| **Total** | **30** |

Le sélecteur cherche à équilibrer les types d'exercices et favorise certaines sources récentes. Les nouvelles missions documentaires sont toutes des réponses rédigées et de difficulté élevée. Le test Monte-Carlo de la logique antérieure a montré qu'elles n'étaient jamais retenues dans 20 000 simulations synthétiques : elles étaient écartées par la combinaison des quotas et du classement des candidats.

## Correction V17.23.0

Chaque simulation longue remplace désormais une question par une mission documentaire originale choisie parmi les dix missions `sci-mission-*` intégrées en V17.20.0 à V17.22.0.

- La mission est choisie aléatoirement parmi les dix.
- La sélection évite les missions utilisées dans le dernier examen et l'avant-dernier lorsque d'autres choix sont disponibles.
- Le remplacement se fait dans le même chapitre que la mission retenue.
- Le nombre total de questions reste 30.
- Les quotas par chapitre restent inchangés.
- La banque et les sujets officiels ne sont pas modifiés.

## Contrôle statistique

Une simulation de 20 000 examens synthétiques a été exécutée avec la logique de sélection mise à jour. Fréquence observée de chaque mission :

| Mission | Chapitre | Fréquence observée |
|---|---|---:|
| Protocole et variables | Démarche scientifique | 10,0 % |
| Tri et classification | Sciences du vivant | 10,1 % |
| Cycle de vie | Sciences du vivant | 9,8 % |
| Graphique de chauffage | Matière | 10,3 % |
| Force à l'échelle | Énergie | 10,0 % |
| Diagnostic d'un circuit | Énergie | 9,8 % |
| Tableau des transformations énergétiques | Énergie | 10,2 % |
| Respiration et effort | Corps humain | 10,1 % |
| Infiltration dans les sols | Air, eau et sol | 10,1 % |
| Données de biodiversité | Environnement | 9,6 % |

Les écarts sont compatibles avec un tirage aléatoire sur dix missions. Il s'agit d'une simulation algorithmique, pas d'un test d'utilisation réelle.

## Contrôles techniques

- 197 questions dans la banque Sciences.
- 197 identifiants distincts selon la fonction `examQuestionId` (priorité à `taxonomy.id`, puis `id`).
- 10 missions documentaires identifiées par leur `id` `sci-mission-*`.
- 30 questions conservées par simulation et quotas par chapitre inchangés dans le test de sélection.
- Syntaxe JavaScript contrôlée avec `node --check`.
- Archive ZIP contrôlée après génération.

## Limites

Aucun test navigateur réel, aucune connexion Supabase, aucun appel au correcteur IA et aucun déploiement GitHub Pages n'ont été réalisés. La sélection garantit une mission documentaire dans les simulations longues Sciences, mais ne garantit pas que les dix missions différentes soient vues au cours d'un petit nombre d'examens.
