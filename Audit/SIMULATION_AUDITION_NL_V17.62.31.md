# Simulation ciblée de compréhension à l’audition néerlandaise — V17.62.31

## Objectif

Créer un format d’évaluation chronométré qui mobilise explicitement les deux nouveaux documents audio fournis : `nl-listening-27.mp3` et `nl-listening-28.mp3`. Cette simulation est distincte du format long néerlandais de 22 questions.

## Composition

- 8 réponses construites : Q39 à Q46, sélectionnées explicitement par leurs identifiants `luisteren-q039` à `luisteren-q046`.
- 4 questions sur la sortie scolaire à Gand (audio 27).
- 4 questions sur le centre de jeunesse (audio 28).
- 3 points par question, soit 24 points au total.
- Durée indicative : 35 minutes.
- Les consignes et réponses attendues restent en français, conformément au parcours pédagogique de l’application.
- Les critères analytiques existants sont conservés ; chacun des huit barèmes totalise exactement 3 points.

## Fonctionnement

Un bouton dédié « Simulation audition » est ajouté dans Examens blancs > Néerlandais. Le générateur sélectionne exactement Q39–Q46, dans l’ordre, sans tirage aléatoire. Le brouillon utilise le mécanisme de sauvegarde existant. Le titre de l’évaluation est conservé dans l’historique.

Les réponses construites nécessitent une estimation par grille ; le résultat n’est pas présenté comme une correction automatique certaine. La durée est une durée de travail indicative et non une durée officielle CE1D.

## Limites audio à garder en tête

Les fichiers sont intégrés sans réencodage. Le manifeste TTS associe actuellement la même voix Piper (`nl_BE-nathalie-medium`) aux deux rendus ; les marqueurs de dialogue du script ne garantissent donc pas à eux seuls un changement réel de voix. Aucune écoute humaine indépendante ni transcription automatique n’a été réalisée dans cet environnement. Vérifier le rendu audio dans l’application avant de considérer les dialogues comme une simulation multi-voix.

## Préservation

- Les huit activités Q39–Q46 et leurs barèmes ne sont pas modifiés.
- Les autres questions, les 26 anciens MP3 NL et les deux nouveaux MP3 sont conservés.
- Aucun autre contenu de matière n’est modifié.
- Aucun déploiement GitHub Pages ni test navigateur réel n’a été effectué.
