# Audit – épreuve intégrée néerlandaise 17.62.45

## Composition
- 8 questions d'audition : `luisteren-q039` à `luisteren-q046`.
- 8 questions de lecture : `lezen-q036` à `lezen-q043`.
- Total : 16 questions.
- Barème : audition 8 × 3 points = 24 ; lecture 8 × 2 points = 16 ; total 40 points.
- Durée programmée : 60 minutes.

## Audition
Les questions s'appuient sur les audios NAS existants `nl-listening-27.mp3` et `nl-listening-28.mp3` (quatre questions par audio). Chaque question doit posséder son fichier audio et un barème rubric non vide ; le constructeur refuse le démarrage si cette condition n'est pas remplie.

## Lecture
Les questions Q036–Q043 sont issues du dossier « Herstelmiddag » et utilisent les trois documents fonctionnels déjà intégrés (e-mail, affiche et article).

## Accès
Évaluations > Néerlandais > Épreuve intégrée – audition + lecture.

## Contrôles effectués
- Références audio 27 et 28 présentes dans l'archive.
- Sélection des identifiants explicitement bornée à 8 + 8 questions.
- Contrôle dans le constructeur du nombre de questions, de la présence des audios et rubriques, et du total de 40 points.
- Durée programmée à 60 minutes.
- Métadonnées VERSION, README, CHANGELOG, manifest et cache service worker synchronisées.

## Limites
Contrôle structurel du code et des références seulement. Pas d'exécution dans un navigateur, pas de test audio à l'écoute, pas de test Supabase et pas de déploiement.
