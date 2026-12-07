# Audit de la diversité entre examens successifs — V16.18.0

## Périmètre
Analyse statique des sélecteurs d’examens et du stockage d’historique dans `index.html`. Les examens terminés conservent les identifiants des questions dans `examQuestionHistory` (cinq dernières sessions). Les sélecteurs courants consultent généralement les deux dernières sessions pour éviter les répétitions.

## Constat principal
Dans l’examen long de français, les tâches obligatoires `fr_lecture_verifier` et `fr_lecture_selectionner_source` étaient choisies par leur première occurrence dans le dossier tiré, même si leurs identifiants figuraient dans l’historique récent. Cette règle créait une répétition systématique possible, malgré le filtrage de fraîcheur appliqué à d’autres tâches.

## Correction V16.18.0
Le générateur repère maintenant toutes les tâches candidates pour chacune des deux compétences obligatoires. Il choisit d’abord une variante absente des deux examens précédents. Si le dossier courant ne propose aucune variante fraîche, il conserve la tâche disponible : la couverture des compétences obligatoires prime alors sur l’évitement absolu de répétition. Les autres sélections et quotas ne changent pas.

## Limites de diversité restantes
- Mathématiques long : une question de calcul obligatoire du livret 1 peut être répétée, car elle est une ancre de format ; le reste de la sélection évite l’historique si le vivier frais suffit.
- Sciences long : évite d’abord les deux derniers examens, puis réutilise l’avant-dernier avant le dernier en cas de vivier insuffisant.
- Néerlandais long : le filtrage récent s’applique par bloc, mais retombe sur le vivier complet si le nombre de tâches fraîches est insuffisant.
- Français long : les deux compétences documentaires sont maintenues même si aucune variante fraîche n’existe. Le récit et les autres tâches dépendent des dossiers tirés et de la taille des viviers.
- Examens courts et examen complet : les deux derniers examens sont exclus lorsque le vivier suffit ; un recours au vivier complet peut être nécessaire pour atteindre la longueur demandée.

## Interprétation
La diversité est une préférence conditionnelle, pas une garantie d’absence de répétition. Les examens courts sont des échantillons ; les quotas de domaines et de compétences ne signifient pas que chaque passation couvre toute la taxonomie. Les historiques existants ne sont ni réécrits ni migrés.

## Tests et limites de validation
Le script d’audit vérifie les règles source et les invariants de l’historique. Il ne simule pas le navigateur réel, ne teste pas le tirage avec une base d’élèves réelle et ne valide pas l’équivalence pédagogique des variantes de tâches. Aucun appel OpenAI ou Supabase n’est effectué.
