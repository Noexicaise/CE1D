# Audit – Dialogue adaptatif néerlandais V17.67.0

## Périmètre
La simulation orale V17.66.0 est enrichie sans modifier les huit situations ni les six relances par situation.

## Fonctionnement ajouté
- Affichage guidé d’une relance à la fois.
- Trois états déclarés par l’élève après sa prise de parole : réponse brève, réponse développée ou demande de répétition.
- Réaction écrite du partenaire adaptée à l’état choisi.
- Navigation question précédente / question suivante et indication de progression.

## Limites explicites
- La page ne capte pas le microphone et ne transcrit pas la parole.
- Le choix du type de réponse est une auto-déclaration, pas une évaluation automatique.
- Les formulations de réaction sont des supports d’entraînement rédigés pour l’application, pas des répliques officielles du CE1D.

## Contrôles
- Contrôle syntaxique JavaScript effectué sur le script de la page.
- Contrôle de présence des trois modes et des commandes de navigation.
- Contrôle de cohérence des versions : VERSION.txt, pied de page, manifeste audio et Service Worker.
