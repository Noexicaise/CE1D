# Audit de granularité – Compréhension à l’écoute – V13.3.0

## Périmètre et constat

Le chapitre français `ecoute` contient 30 questions réparties autour de trois supports oraux simulés : une annonce de médiathèque, une présentation d’exposition/atelier, une information de transport et une chronique sur les boîtes à livres. Plusieurs questions d’un même groupe réutilisent le même script.

Les consignes demandent à un tiers de lire le script sans le montrer à l’élève ; la théorie précise également qu’une lecture à voix haute par l’appareil est possible. **Il n’y a pas de piste audio intégrée** dans ces activités. Le chapitre constitue donc un entraînement guidé à la compréhension orale, mais ne reproduit pas encore les conditions d’une épreuve avec document sonore enregistré. Cette limite est explicitement conservée dans le cours et ne doit pas être masquée par le suivi des réussites.

## Répartition des 30 questions

| Compétence | Questions | Nombre |
|---|---|---:|
| Prélever et organiser les informations explicites | q002, q003, q008, q016-1 à q016-4, q021-1 à q021-5, q026-1 à q026-3 | 15 |
| Comprendre le sujet, l’intention et le point de vue | q001, q004, q016-5, q026-4, q026-5 | 5 |
| Inférer et interpréter un message oral | q006, q007, q009, q010, q012 | 5 |
| Organiser l’écoute et reformuler les informations | q005, q011, q013, q014, q015 | 5 |

Aucun groupe ne repose sur une seule question. Les groupes de cinq questions sont des unités minimales acceptables pour un suivi de progression ; le groupe de prélèvement est plus fourni car il couvre plusieurs messages fonctionnels et données pratiques.

## Points pédagogiques observés

- Le chapitre aborde le sens global, les informations pratiques, les modalités, les inférences, le point de vue, les connecteurs et la reformulation.
- Les supports sont fonctionnels et contextualisés ; plusieurs questions d’un même support vérifient des informations distinctes.
- La présence de questions de stratégie (reprendre un détail manqué, écouter une correction, utiliser les mots interrogatifs) est utile, mais ces items évaluent aussi la connaissance de méthodes et pas uniquement la compréhension d’un document précis. Le libellé de leur compétence le rend visible.
- Le dispositif ne comporte pas de son enregistré ni de contrôle technique de lecture audio. Pour une future évolution, la priorité sera d’intégrer des fichiers audio natifs avec commandes de lecture et consignes de nombre d’écoutes, sans rendre le script visible à l’élève pendant l’évaluation.

## Évolution V13.3.0

- Attribution de quatre compétences aux 30 questions, dans `competencyId`, `competencyName` et `taxonomy.competency`.
- Conservation de l’identifiant générique antérieur dans `competencySourceId` (`fr_ecoute`).
- Activation du moteur de réussites par compétence pour le chapitre français `ecoute`, selon le même calcul que les mathématiques et la lecture.
- Les seuils 75 % / 85 %, les minima de 2 / 3 tentatives et les pondérations des trois dernières tentatives sont inchangés. Les examens blancs restent exclus.
- Les anciennes tentatives qui ne contiennent que l’identifiant générique `fr_ecoute` ne sont pas redistribuées artificiellement dans les quatre nouvelles compétences. L’historique est conservé.
- Aucun profil, progrès, résultat ni donnée Supabase n’a été supprimé ou réinitialisé.

## Contrôles

- 30 questions examinées et affectées une seule fois.
- Répartition vérifiée : 15 / 5 / 5 / 5.
- Aucun groupe à question unique.
- Vérification syntaxique des scripts JavaScript et intégrité de l’archive effectuées lors de la construction de la version.
- Pas de test navigateur de bout en bout ni de test réel de synchronisation Supabase effectué.
