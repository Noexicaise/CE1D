# Réparation audio FR/NL — V17.102.0

## Diagnostic
La V17.101.0 a introduit une résolution des chemins qui n'était pas suffisamment robuste pour toutes les routes de l'application. En outre, les exercices de français dépendaient du manifeste central alors que les questions possèdent déjà une référence `audioFile`.

## Correctifs
- Le lecteur français reçoit maintenant `q.audioFile` directement, comme le lecteur néerlandais.
- Le manifeste est résolu depuis le répertoire du lecteur (`assets/audio/`).
- Les MP3 sont résolus depuis la racine effective de l'application, ce qui évite de doubler le préfixe `assets/audio/` et reste compatible avec GitHub Pages sous un sous-chemin.
- Les erreurs de chargement sont explicitement signalées et journalisées avec l'identifiant, la langue, l'URL et le code d'erreur.

## Limites des vérifications
- Contrôles statiques des références et des fichiers MP3.
- Syntaxe JavaScript vérifiée avec Node.js.
- JSON du manifeste vérifié.
- Aucun test de lecture dans un navigateur réel n'a été effectué.
