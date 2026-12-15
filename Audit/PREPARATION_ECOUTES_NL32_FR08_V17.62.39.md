# Préparation des prochaines écoutes — V17.62.39

## Écoute néerlandaise 32 — De bibliotheek verandert
- Script : `audio-scripts-nl-32.md`
- Manifeste : `nl-listening-32`
- Cible : 90–110 secondes, trois interlocuteurs.
- Compétences : changements d'horaires, exceptions, réservations, échéances.
- Questions proposées : 5, total indicatif 10 points.
- MP3 non généré ; aucune question intégrée à la banque.

## Écoute française 08 — Organiser la journée portes ouvertes
- Script : `audio-scripts-fr-08.md`
- Manifeste : `fr-listening-08`
- Cible : 2 min 15 à 2 min 45, trois interlocuteurs.
- Compétences : chronologie, décisions, contraintes, données chiffrées et échéances.
- Questions proposées : 6, total indicatif 15 points.
- MP3 non généré ; aucune question intégrée à la banque.

## Sécurisation du générateur français
`generate_fr_audio.py` conserve désormais les MP3 déjà présents par défaut. L'option `--force` est nécessaire pour remplacer les fichiers existants. Cette modification évite que l'ajout d'une nouvelle écoute dans le manifeste ne régénère les sept anciens audios à chaque exécution.

## Limites à vérifier lors de l'encodage groupé
- Confirmer que le service TTS route bien les trois marqueurs `emma`, `lucas` et `noor` vers trois voix distinctes.
- Écouter les nombres, dates, heures et changements de locuteur.
- Les questions restent des propositions jusqu'au contrôle des MP3.
