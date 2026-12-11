# Audit V17.55.0 – Corpus de tests du correcteur IA

## Périmètre
Création d’un jeu de tests à partir des six questions ouvertes d’écoute actuellement situées aux indices 45 à 50 du chapitre `ecoute` dans `index.html`.

## Contenu
- 6 questions réelles de la banque, avec leur consigne, réponse de référence et barème conservés.
- 4 variantes synthétiques par question : reformulation équivalente, réponse partielle, contradiction et hors sujet.
- 24 cas au total, distribués en JSON, CSV et Markdown.

## Contrôles effectués
- Extraction des consignes, corrigés et critères depuis la banque `DATA.fr.chapters[ecoute]`.
- Vérification du nombre de cas et de la présence des quatre profils pour chacune des six questions.
- Aucun fichier applicatif `index.html` modifié ; aucune donnée utilisateur ni configuration Supabase modifiée.

## Limites
Ce corpus est un jeu de tests préparatoire, pas un résultat de benchmark. Aucun appel à OpenAI, Supabase ou à l’Edge Function `correct-writing` n’a été réalisé. Les scores exacts restent à établir par comparaison entre correcteur IA et correction humaine, critère par critère. La validation côté serveur reste à traiter séparément.
