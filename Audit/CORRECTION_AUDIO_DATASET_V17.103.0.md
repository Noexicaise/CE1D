# Correction audio — V17.103.0

## Cause racine
`render(options)` recevait le chemin MP3 (`options.file`) mais ne l'inscrivait pas dans le HTML généré. `initializeCard(card)` tentait ensuite d'utiliser `directFile`, variable locale à `render()` et donc indisponible dans cette fonction. Cette référence provoquait une exception asynchrone et laissait l'état « Préparation de l'enregistrement… » affiché.

## Correctif
- Transmission explicite du chemin via `data-audio-file`.
- Lecture du chemin dans `initializeCard()` via `card.dataset.audioFile`.
- Capture des erreurs asynchrones d'initialisation avec message visible et journal console.

## Vérifications
- Contrôle statique : les deux langues appellent le même `render()` et fournissent `file`.
- Contrôle statique : la donnée est maintenant transmise de `options.file` au DOM puis relue dans `initializeCard()`.
- Syntaxe JavaScript vérifiée avec Node.js.
- Manifeste JSON valide.
- Archive ZIP vérifiée (CRC).
- Aucun test de lecture dans un navigateur réel n'est revendiqué.
