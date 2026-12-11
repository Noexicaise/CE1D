# Banc d'essai du correcteur IA – V17.56.0

Ce paquet ajoute un exécuteur local au corpus de 24 cas V17.55.0. Il ne modifie ni le site ni Supabase.

## Prérequis
- Node.js 18 ou supérieur (fetch natif).
- L'Edge Function `correct-writing` doit être déployée et configurée.
- Un compte parent doit être connecté à l'application. Récupérer son **access token de session** depuis une session de test autorisée ; ne jamais le communiquer ni le committer.
- Connaître l'URL Supabase et la clé publishable/anon du projet.

## Exécution
Dans un terminal, depuis ce dossier :

```bash
export SUPABASE_URL="https://<project-ref>.supabase.co"
export SUPABASE_ANON_KEY="<clé-publishable-ou-anon>"
export SUPABASE_ACCESS_TOKEN="<access-token-session-parent>"
node run-benchmark.mjs
```

Le script transmet les 24 réponses synthétiques au endpoint `/functions/v1/correct-writing`, en mode `rubric`, une par une avec une pause de 700 ms. Il enregistre un JSON horodaté localement. Les variables sensibles ne sont ni écrites dans les résultats ni affichées.

## Ce que le script contrôle automatiquement
- statut HTTP de chaque appel ;
- présence du retour `feedback` ;
- présence d'un score numérique et d'autant de critères que dans le barème ;
- score global dans l'intervalle autorisé ;
- égalité du score global et de la somme des points des critères (tolérance 0,01).

## Ce que le script ne peut pas décider
La qualité pédagogique (acceptation d'une paraphrase, pertinence des points partiels, rejet d'une contradiction ou d'une réponse hors sujet) nécessite une comparaison humaine critère par critère. Le champ `expected_assessment` du corpus est un attendu de test, pas une note chiffrée imposée.

## Confidentialité et coûts
Les réponses sont synthétiques, mais chaque exécution déclenche 24 appels réels à l'API et peut être facturée. Ne pas utiliser de réponses contenant des données personnelles d'élèves. Ne jamais partager le token parent. Pour interrompre le test, faire `Ctrl+C`.

## Limite importante
Le script utilise le contrat d'appel `correct-writing` exposé par le site actuel (`mode`, `prompt`, `answer`, `rubric`, `points`, `chapter`, `subject`, `expectedAnswer`, `explanation`, `language`) et le format de retour consommé par l'interface (`feedback.suggested_score`, `feedback.criteria[].suggested_points`). Si le backend déployé diverge de ce contrat, les erreurs seront enregistrées ; le script ne tente pas de corriger automatiquement le backend.
