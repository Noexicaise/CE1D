# Correctif initialisation audio néerlandais — V17.101.0

## Modifications
- Observateur DOM qui initialise les lecteurs insérés dynamiquement, sans double liaison.
- Résolution des chemins MP3 par rapport à `document.baseURI`, compatible avec GitHub Pages sous un sous-chemin.
- Normalisation des codes langue régionaux (`nl-BE` devient `nl`) pour la validation du manifeste.
- Affichage du lecteur dès le chargement des métadonnées audio, sans attendre `canplay`.

## Contrôles effectués
- Références `audioFile` et fichiers MP3 NL36/NL60 présents dans l'archive source.
- Manifeste JSON valide.
- Pas de test navigateur réel ni de test sur appareil mobile revendiqué.
