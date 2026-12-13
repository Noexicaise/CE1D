# Intégration TTS – V17.61.0

Cap CE1D lit les MP3 statiques publiés avec l’application. Le navigateur ne contacte pas le NAS pendant les exercices ; le NAS sert uniquement à produire les fichiers en amont.

## Associer un MP3 à une question
Ajouter à l’objet de question concerné la propriété facultative :

```json
"audioFile": "assets/audio/nl/nom-du-fichier.mp3"
```

Le chemin est relatif à la racine du site GitHub Pages. `audioText` reste la transcription de référence.

## Comportement
- Si `audioFile` existe : lecteur HTML natif MP3.
- Sinon : lecture SpeechSynthesis existante.
- La transcription reste verrouillée jusqu’à deux fins de lecture pour les MP3.
- Le parcours français conserve ses associations `audioFile` existantes et ses 7 noms de fichiers MP3. Les anciens enregistrements français sont obsolètes et doivent être remplacés.

Convention recommandée : `assets/audio/nl/nl-listening-<identifiant-stable>.mp3`. Utiliser l’identifiant stable de question (taxonomy.id lorsqu’il existe), jamais le seul index de question.

## À faire avant publication
1. Générer les MP3 sur l’instance TTS de développement du NAS.
2. Contrôler les noms propres, nombres, heures et prononciation belge.
3. Ajouter les fichiers dans `assets/audio/nl/` et les propriétés `audioFile` correspondantes.
4. Tester sur mobile et ordinateur.

Aucun MP3 néerlandais n’est fourni dans cette version.


## V17.60.0 — Génération des 26 audios néerlandais
1. Installer `requests` avec `python3 -m pip install requests`.
2. Depuis le dossier extrait, lancer :
   `python3 generate_nl_audio.py https://tts-dev.noexicaise.synology.me ./assets/audio`
3. Le script génère les 26 MP3 avec la voix Nathalie (NL-BE), en réutilisant la même session HTTPS.
4. Vérifier les fichiers dans `assets/audio/` avant de publier l'application.


## V17.61.0 — Génération des 7 audios français

Depuis le dossier du projet, sur un poste ayant accès au NAS :

```bash
python3 -m pip install requests
python3 generate_fr_audio.py https://tts-dev.noexicaise.synology.me ./assets/audio
```

Le script utilise `audio-manifest-fr.json`, vérifie la disponibilité des voix Kokoro Siwis et Piper Tom, puis remplace directement les sept fichiers `fr-listening-01.mp3` à `fr-listening-07.mp3`. Il ne saute pas les fichiers déjà présents. Les marqueurs `[speaker:emma]` et `[speaker:lucas]` sont transmis tels quels à l’API pour les changements d’interlocuteur. Les fichiers NL ne sont jamais touchés.


## V17.62.27 — Deux nouvelles écoutes longues néerlandaises

Depuis la racine du projet, sur un poste ayant accès au NAS :

```bash
python3 -m pip install requests
python3 generate_nl_long_audio.py https://tts-dev.noexicaise.synology.me ./assets/audio
```

Ce générateur dédié ne traite que les identifiants 27 et 28. Il conserve les fichiers déjà présents ; `--force` est requis pour remplacer les deux MP3 cibles. Les marqueurs `[speaker:emma]` et `[speaker:lucas]` sont transmis à l'API pour le changement d'interlocuteur. Écouter et valider les MP3 avant d'ajouter `audioFile` aux questions de la banque.
