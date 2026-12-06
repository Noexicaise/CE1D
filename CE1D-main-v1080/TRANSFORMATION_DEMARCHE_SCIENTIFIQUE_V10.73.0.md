# V10.73.0 — Transformation de l’activité de démarche scientifique

## Périmètre

Cette version transforme uniquement l’activité existante `demarche-var02` du chapitre « La démarche scientifique ». Son identifiant est conservé afin de préserver le rattachement de l’activité à son historique de progression. Aucune autre activité n’est ajoutée, supprimée ou modifiée.

## Nouvelle tâche intégrée

L’élève reçoit l’affirmation : « Le sel fait fondre la glace plus vite. » Il doit produire une investigation structurée en six étapes :

1. formuler une question scientifique vérifiable ;
2. proposer une hypothèse ;
3. identifier la variable modifiée ;
4. identifier au moins deux conditions à contrôler ;
5. décrire un protocole comprenant une situation témoin, une mesure et plusieurs essais ;
6. analyser des résultats simulés et rédiger une conclusion prudente.

Les résultats simulés sont explicitement signalés comme tels :

| Situation | Essai 1 | Essai 2 | Essai 3 |
|---|---:|---:|---:|
| Sans sel | 40 min | 42 min | 41 min |
| Avec sel | 28 min | 27 min | 29 min |

Les moyennes sont de 41 minutes sans sel et 28 minutes avec sel. Les données soutiennent l’hypothèse dans les conditions présentées, sans autoriser une généralisation à toutes les conditions possibles.

## Barème

L’activité passe de 3 à 8 points. Le barème comporte huit critères indépendants d’un point : question, hypothèse, variable, conditions contrôlées, comparaison témoin/test, mesure et répétitions, lecture des résultats, conclusion argumentée et prudente. La somme du barème a été contrôlée : 8 points.

L’application propose une auto-correction guidée : l’élève compare sa réponse au corrigé et coche les critères qu’il estime avoir respectés. Ce mécanisme n’est pas une correction automatique de son texte. Il faut donc présenter le score comme une auto-évaluation, pas comme une note certifiée par un enseignant.

## Compétences principalement travaillées

- C1 : formuler une question scientifique ;
- C3-C5 : hypothèse, variable et conception du protocole ;
- C6 : organiser une investigation ;
- C10 et C13 : lire et comparer des données ;
- C14-C15 : communiquer les résultats et confronter l’hypothèse aux observations.

Cette activité ne remplace pas une manipulation réelle en laboratoire. Elle évalue la conception d’un protocole et l’analyse d’un jeu de données simulées.

## Modifications techniques

- Identifiant `demarche-var02` conservé.
- Format `written` conservé, avec réponse libre et barème critérié.
- Priorité CE1D portée à « très haute ».
- Consigne, corrigé attendu, explication, indice, remédiation et barème actualisés.
- Aucun changement aux comptes, à l’authentification, à la base Supabase, aux autres activités ou aux données de progression.

## Contrôles

- Vérification de l’unicité de l’identifiant `demarche-var02`.
- Vérification de la cohérence entre les 8 points annoncés et les 8 critères du barème.
- Contrôle syntaxique des scripts JavaScript intégrés et du service worker.
- Vérification de l’archive ZIP.

## Limites pédagogiques

La tâche couvre désormais une chaîne d’investigation plus complète, mais une seule activité ne suffit pas à démontrer une maîtrise autonome et transférable de toute la démarche scientifique. Les lots suivants devront varier les phénomènes, les types de mesures et les supports, sans répéter mécaniquement le même scénario.
