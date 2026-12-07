# Audit de compréhension à l’écoute en français — V15.88.0

## Périmètre et constats
Le chapitre `fr.ecoute` contient 30 questions réparties autour de quatre supports oraux simulés : annonce de médiathèque, présentation d’exposition/atelier, information de transport et chronique sur les boîtes à livres. Les scripts sont intégrés dans les données des questions sous un bloc `<details class="listening-script">`.

L’interface précédente affichait ce bloc repliable directement dans le contenu de la question. Un élève pouvait donc ouvrir la transcription pendant l’exercice. La lecture vocale pouvait être relancée sans limite, alors que le cours recommandait une écoute structurée et que les exercices de néerlandais limitaient déjà la lecture à deux passages.

## Correctifs V15.88.0
- Le script est retiré du texte visible de la question et reste disponible pour la fonction de lecture vocale.
- La lecture vocale française est limitée à deux passages, avec un libellé distinct pour la première et la deuxième écoute.
- En entraînement, un bouton distinct permet à la personne qui lit d’afficher le script ; il n’est activé qu’après deux lectures. Le panneau peut ensuite être masqué.
- En examen blanc, le bouton d’affichage du script n’est pas rendu.
- Le texte de question transmis à la correction et le script source stocké dans les données ne sont pas altérés.

## Limites importantes
Le masquage est une mesure d’interface : les scripts restent présents dans le fichier JavaScript téléchargé par le navigateur et ne sont donc pas protégés contre une inspection technique. La lecture vocale dépend de la disponibilité de `speechSynthesis` et d’une voix française sur l’appareil. Si la voix est indisponible, l’exercice d’écoute ne peut pas être considéré comme passé dans des conditions fiables. Il n’existe toujours pas de piste audio enregistrée native.

Le chapitre reste un entraînement guidé à la compréhension orale, pas une simulation certifiée d’un examen avec piste sonore enregistrée. Un vrai test d’écoute nécessite des fichiers audio préenregistrés, contrôlés en débit, articulation et qualité sonore.

## Vérifications statiques
- 30 questions du chapitre présentes et chacune conserve un script source.
- 4 groupes de supports conservés ; aucune question ni réponse n’a été modifiée.
- L’affichage élève retire le bloc `listening-script`.
- Le mode examen ne rend pas le bouton de révélation du script.
- La lecture vocale est plafonnée à deux passages.
- Aucun changement des compétences, barèmes, profils, scores, progression, Supabase ou RLS.
- Aucun test navigateur, appareil mobile, voix système, lecteur d’écran ni test d’écoute avec élèves n’a été exécuté.

## Recommandation
Avant toute diffusion, tester la lecture vocale sur iOS, Android, Windows et les navigateurs utilisés par les élèves. Pour rapprocher l’épreuve du format officiel, remplacer progressivement la synthèse vocale par des fichiers audio enregistrés et versionnés, avec une gestion uniforme du nombre d’écoutes.
