# Correctif génération audio NL 30 — V17.62.36

Le journal fourni montrait que le générateur ne connaissait que trois entrées (27, 28, 29). Il conservait donc les trois MP3 et ne pouvait pas créer le 30.

Le manifeste `audio-manifest-nl-long.json` contient désormais quatre entrées. L'entrée 30 reprend le dialogue de `audio-scripts-nl-30.md`, avec la voix et les paramètres déjà utilisés par les écoutes précédentes. Le générateur est décrit de manière générique et traite toutes les entrées du manifeste.

Après extraction, exécuter depuis la racine du projet :

```bash
python3 generate_nl_long_audio.py https://tts-dev.noexicaise.synology.me ./assets/audio
```

Les fichiers 27, 28 et 29 déjà présents seront conservés. Le fichier 30 sera généré s'il est absent. Aucun `--force` n'est nécessaire.
