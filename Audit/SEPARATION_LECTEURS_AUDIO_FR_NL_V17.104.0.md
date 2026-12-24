# Séparation des lecteurs audio FR/NL — V17.104.0

## Constat
Sur un exercice de français, `frenchListeningHTML(q)` créait correctement le lecteur français. Mais `dutchAudioHTML(q)` était également appelé et ne vérifiait pas la matière : la présence de `audioFile` ou `audioText` suffisait à injecter un second lecteur dont le libellé disait « en néerlandais ».

## Correctif
- `dutchAudioHTML(q)` retourne immédiatement une chaîne vide lorsque la matière courante et la matière de la question ne sont pas `nl`.
- Les exercices néerlandais conservent leur chemin de rendu et leur lecteur existants.
- Aucun MP3, manifeste, question ou correction n'a été modifié.

## Vérifications
- Garde de matière vérifiée dans la fonction.
- JSON du manifeste audio valide.
- Syntaxe JavaScript vérifiée avec Node.js.
- Archive ZIP contrôlée (CRC).
- Aucun test de navigateur réel revendiqué.
