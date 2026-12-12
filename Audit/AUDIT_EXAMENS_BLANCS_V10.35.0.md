# Audit des examens blancs — V10.35.0

## Contrôle effectué

- Les formats longs sont distingués des entraînements courts : mathématiques (41 questions, 3 livrets), français (40 questions, 2 blocs), sciences (30 questions, 2 blocs) et néerlandais (22 questions, 2 blocs).
- Les examens longs en sciences et néerlandais affichent les deux durées de bloc prévues dans leur interface et basculent sur le second bloc après la pause.
- L’examen complet mélange les quatre matières et conserve le rattachement de chaque question à sa matière et à son chapitre pour le bilan.
- Les questions de type `written` sont évaluées à l’aide d’une grille cochée par l’élève : ces points sont donc une auto-évaluation, pas une correction indépendante.

## Correction V10.35.0

Le bilan et sa version imprimable signalent maintenant explicitement que le score global est indicatif lorsqu’il comprend des productions écrites auto-évaluées. Le nombre de questions au score maximal remplace la formulation trompeuse « réponses correctes ». Le bilan précise également le nombre de productions concernées et les points déclarés par l’élève.

## Limites à garder en tête

- Les contenus des examens blancs sont des exercices originaux d’entraînement ; ils ne sont pas des reproductions officielles ni une garantie de prédiction du sujet CE1D.
- Une correction IA de production écrite reste facultative et indicative ; elle ne remplace pas l’avis d’un enseignant ou d’un adulte compétent.
- L’audit porte sur la cohérence du code et des formats annoncés. Il ne constitue pas une validation externe de chaque question, de chaque corrigé ou de l’équivalence avec les épreuves officielles.
- Aucun changement du schéma Supabase, aucune migration et aucune réinitialisation de progression.

L’application reste en environnement de test.
