# Correctifs ciblés — V17.100.0

## Mathématiques — question officielle CE1D 2025, livret 2, Q9

- Identifiant : `official-math-2025-q09`.
- Cause : le champ `answer` était absent alors que le rendu de correction l'affiche et que le correcteur s'en sert comme référence. Le champ `accepted` existait, mais ne suffisait pas à couvrir la réponse détaillée saisie ligne par ligne.
- Correctif : ajout d'une réponse de référence explicite et validation structurée des dix valeurs (effectifs et fréquences dans l'ordre du tableau) ainsi que du mode `Informaticien`. La mise en forme et les libellés de lignes n'influencent plus le résultat.
- Valeurs attendues : 5 ; 12,5 ; 4 ; 10 ; 6 ; 15 ; 15 ; 37,5 ; 10 ; 25. Mode : Informaticien.

## Néerlandais — lecteurs d'audition

- 476 questions NL examinées ; 221 questions portent une référence `audioFile`, 41 ont un `audioText` embarqué.
- 180 questions ont un `audioFile` sans `audioText` : l'ancien rendu les ignorait entièrement.
- Cause supplémentaire : le lecteur cherchait uniquement le fichier dans le manifeste central par identifiant de question, sans utiliser le champ `audioFile` présent dans les données.
- Correctif : le lecteur accepte désormais un chemin direct `file` ; `dutchAudioHTML` affiche le lecteur dès qu'un `audioFile` ou un `audioText` est présent. La transcription reste facultative et n'est pas inventée.
- Contrôle : les 221 chemins MP3 référencés dans les questions NL existent dans l'archive. Aucun MP3 n'a été remplacé ou régénéré.

## Portée et limites des vérifications

- JSON `DATA` reparsé après modification.
- Vérification syntaxique JavaScript prévue séparément avec Node si disponible.
- Contrôle des chemins MP3 et de l'intégrité ZIP.
- Pas de test navigateur réel ni de test sur iPhone/iPad revendiqué.
