# Audit – Notation fractionnable des réponses construites en Français (V17.62.22)

## Objectif

Étendre au Français le mécanisme de sous-critères pondérés déjà disponible dans l’application depuis la V17.62.21 pour les Sciences. L’objectif est de rendre l’auto-évaluation provisoire plus fidèle lorsque le barème mentionne plusieurs éléments distincts, sans modifier les points annoncés.

## Périmètre modifié

- 15 questions de Français concernées.
- 25 critères de notation décomposés.
- 63 sous-critères pondérés ajoutés.
- Domaines couverts : lecture de dossiers documentaires, interprétation de récits, synthèse, argumentation, courriels, réclamation et article informatif.

Les décompositions ciblent uniquement des critères qui demandaient explicitement plusieurs éléments (deux indices, plusieurs contraintes, trois arguments, six informations, etc.). Les sous-points sont répartis de façon à respecter exactement le poids du critère parent.

## Exemples

- Dossier documentaire : les deux limites d’un échantillon, les deux besoins relevés, le calcul d’un écart et sa distinction avec la température de l’air, les contraintes croisées entre documents.
- Lecture de fiction : deux indices distincts, deux comportements, deux références au récit ou deux dimensions d’une interprétation.
- Production écrite : trois arguments et leur développement, six informations nouvelles, avantages, modalités d’organisation, conséquences et propositions.

## Contrôles effectués

- Les 280 questions de Français restent présentes.
- Les 95 questions rédigées de Français possèdent toujours leur grille.
- Les 25 critères fractionnés ont des sous-points dont la somme est exactement égale au poids du critère parent.
- Le total de chaque grille reste égal au barème de la question.
- Simulation de notation partielle sur un dossier documentaire : 3 points obtenus sur les sous-critères sélectionnés.
- Simulation de notation partielle sur une production argumentative : 3 points obtenus sur les sous-critères sélectionnés.
- Les banques Mathématiques, Sciences et Néerlandais sont identiques à la V17.62.21.
- Les consignes, corrigés attendus, identifiants et points maximaux des questions de Français sont inchangés ; seuls les champs `parts` ont été ajoutés aux critères ciblés.
- Les scripts JavaScript intégrés et le service worker passent le contrôle de syntaxe Node.js.

## Limites

Les simulations vérifient les calculs et les données, pas l’expérience complète dans un navigateur. Aucun test réel avec un élève, aucun test Supabase/OpenAI en production et aucun déploiement GitHub n’ont été réalisés. Les sous-critères constituent une auto-évaluation pédagogique provisoire, pas une correction officielle ni une validation enseignante.
