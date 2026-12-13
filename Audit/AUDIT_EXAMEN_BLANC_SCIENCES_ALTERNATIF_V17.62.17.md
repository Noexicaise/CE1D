# Audit – Deuxième examen blanc Sciences à dossiers alternatifs – V17.62.17

## Objet
Créer une deuxième paire de dossiers documentaires originaux pour varier les situations d’un examen blanc long de Sciences à l’autre, sans modifier les exercices historiques.

## Nouveaux dossiers

### Bloc 1 – Pollinisation et production des fruits (vivant, 8 points)
Trois documents : comparaison de deux groupes de plants, observations de visites d’insectes et rappel du rôle du transport du pollen. L’élève compare les données, interprète avec prudence et identifie une limite du dispositif (effet possible du filet sur la circulation de l’air).

### Bloc 2 – Séparation d’une eau trouble (matière, 8 points)
Trois documents : description de l’échantillon, résultats de décantation/filtration/évaporation et rappel des propriétés des mélanges. L’élève distingue particules retenues et substances dissoutes, puis évite de confondre eau limpide et eau potable.

## Alternance
Le générateur choisit la paire isolation thermique / qualité d’un ruisseau si la passation précédente ne contenait pas cette paire. Si la dernière passation contenait l’une des deux références initiales, il choisit la paire pollinisation / séparation des mélanges. Un dossier est maintenu dans chaque bloc. Le générateur conserve 20 questions au bloc 1 et 10 au bloc 2.

## Préservation
- Deux questions ajoutées : une dans `vivant`, une dans `matiere`.
- Toutes les questions préexistantes restent strictement identiques après comparaison JSON.
- Aucune banque autre que Sciences n’est modifiée.
- Aucun identifiant historique, corrigé, barème ou historique de progression n’est modifié.

## Contrôles
Les contrôles de parsing JSON, d’unicité des nouveaux identifiants, de syntaxe des scripts JavaScript, de service worker et d’intégrité ZIP sont effectués. Une simulation déterministe du mécanisme d’alternance vérifie les deux paires et la position des dossiers. Aucun test navigateur réel, test Supabase/OpenAI en production ni déploiement GitHub n’est revendiqué.

## Limites pédagogiques
Les dossiers sont des situations originales d’entraînement, pas des reproductions d’épreuves officielles. Les correspondances de savoir-faire Socles indiquées dans les métadonnées sont des propositions pédagogiques de Cap CE1D, pas des attributions officielles question par question.
