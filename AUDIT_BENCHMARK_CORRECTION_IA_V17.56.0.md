# Audit V17.56.0 – Exécuteur du benchmark correcteur IA

## Ajout
- Script Node.js local `run-benchmark.mjs` pour envoyer séquentiellement les 24 cas synthétiques du corpus V17.55.0 à l'Edge Function Supabase `correct-writing`.
- Utilise le contrat d'appel actuellement observé dans `index.html` et le format de réponse attendu par l'interface.
- Enregistre un rapport JSON horodaté avec statut HTTP, durée, score global, détail des critères et contrôles structurels/arithmétiques.

## Sécurité
- Les secrets et le jeton de session sont lus exclusivement depuis les variables d'environnement.
- Aucun jeton ni secret n'est écrit dans le rapport.
- Les 24 cas sont synthétiques ; aucune donnée d'élève n'est nécessaire.

## Vérifications locales
- Script syntaxiquement valide avec Node.js.
- Contrôle des variables obligatoires effectué avant tout appel réseau.
- Aucun appel réel n'a été exécuté pendant la préparation : les identifiants et le jeton de session ne sont pas disponibles ici.
- Aucun fichier applicatif, compte, donnée de progression, table ou configuration Supabase n'a été modifié.

## Limites
Les tests de cohérence structurelle et arithmétique sont automatisables. La justesse pédagogique doit être évaluée humainement sur les 24 sorties. Le test suppose que le backend déployé respecte le contrat exposé par la version locale de `index.html`.
