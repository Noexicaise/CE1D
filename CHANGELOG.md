# Changelog Cap CE1D 2027

## V17.61.0 – Préparation de la génération des audios français
- Ajout du manifeste des sept scripts de compréhension à l’écoute en français, extrait des contenus existants.
- Ajout du script de génération TTS qui remplace les MP3 français obsolètes en conservant leurs noms et chemins.
- Intégration des changements d’interlocuteur pour le reportage et le dialogue.
- Aucun exercice, contenu pédagogique, barème, compte, progression ou fichier audio néerlandais modifié.

## V17.59.0 – Préparation du lecteur audio TTS
- Ajout de la lecture de MP3 néerlandais pré-générés via la propriété facultative `audioFile`.
- Conservation de SpeechSynthesis comme solution de secours lorsqu’aucun fichier n’est associé.
- Conservation du déblocage de transcription après deux écoutes.
- Aucun changement des contenus pédagogiques, barèmes, comptes, progressions ou backend.
- Aucun nouveau fichier audio généré dans cette livraison.

## V17.58.0 – Déblocage du parcours après échec de correction IA

- Correction du blocage des réponses rédigées lorsque le correcteur IA refuse une réponse (notamment trop courte), que l'élève annule la transmission ou qu'une erreur technique survient.
- Réactivation du champ de réponse et réaffichage du bouton de vérification après un échec ou une annulation.
- L'élève peut modifier sa réponse et relancer la correction ; aucun point n'est attribué avant une analyse valide.
- Aucun changement des questions, barèmes, données élèves, progression ou backend.
- Vérifications locales : contrôle de syntaxe JavaScript, cohérence des versions et intégrité de l'archive. Aucun appel réel à Supabase/OpenAI et aucun test navigateur exécutés.

## V17.55.0 – Corpus de tests du correcteur IA

- Ajout d’un corpus de 24 réponses synthétiques couvrant six questions ouvertes de compréhension à l’écoute.
- Scénarios : reformulation équivalente, réponse partielle, contradiction et hors sujet.
- Livrables JSON, CSV et rapport Markdown dans `QA_CORRECTION_IA_V17.55.0/`.
- Aucun changement du code applicatif, des barèmes, des données élèves ou du backend. Aucun test réel de la fonction IA/Supabase.

## V17.54.0 — Contrôle de cohérence du correcteur IA
- Validation côté interface du nombre de critères, des plafonds individuels et du score global renvoyé.
- Refus d’utiliser une note si la somme des critères ne correspond pas au score global.
- Contrôle appliqué aux exercices et aux examens blancs ; aucun changement du barème pédagogique ni du backend.

## V17.53.0 — Audit de la correction des réponses ouvertes
- Audit statique des 51 questions du chapitre français « Compréhension à l’écoute ».
- Vérification des grilles des réponses rédigées et analyse des limites de correction binaire/IA.
- Aucun changement des questions, barèmes, comptes, données de progression ou backend.

## V17.52.0 — Renforcement de la compréhension à l’écoute
- Ajout de six tâches ouvertes : prise de notes, mise en relation, inférence, synthèse et reformulation fidèle.
- Banque d’écoute portée de 45 à 51 questions.
- Scripts audio et progression existants conservés.

## V17.51.0 – Diversification des voix pour l’écoute française
- 7 pistes audio régénérées avec plusieurs profils de synthèse et débits différenciés.
- Dialogue multi-interlocuteurs interprété par quatre voix synthétiques distinctes.
- Scripts et données pédagogiques inchangés ; information de transparence audio actualisée.

# Changelog Cap CE1D

## V17.50.0 – 2026-12-11
- Ajout de 7 fichiers audio MP3 synthétiques en français belge couvrant les 45 questions d’écoute.
- Lecteur audio HTML natif avec chargement à la demande ; script consultable en entraînement, masqué dans la simulation.
- Mention explicite du caractère synthétique et non officiel des enregistrements.

# Changelog

## V17.49.0 – 2026-12-11
- Nouvelle simulation française sur 95 points, distincte du format long d’entraînement existant : 10 questions d’écoute (16 pts), 6 de fiction (27 pts), 6 de dossier (17 pts) et une production écrite longue (35 pts).
- Deux blocs chronométrés de 100 minutes avec pause entre les livrets.
- Contrôle interne du nombre de questions et du total de points avant le démarrage.
- Supports et questions originaux ; audio non natif/non officiel.


## V17.48.0 – 2026-12-11
- Audit global du français : 274 questions, 8 chapitres, contrôles structurels et taxonomiques.
- Diagnostic de la simulation : format de préparation en 32 items, à distinguer d'une reproduction du barème officiel de 95 points.
- Aucune modification de fond de la banque ni des règles de correction dans cette version d'audit.


## V17.47.0 – 2026-12-11
- Ajout de 6 exercices de niveau 3 en organisation et cohérence textuelle (18 points).
- Ajout d’une méthode de révision : unité thématique, ordre logique/chronologique, connecteurs, reprises et conclusion.
- Total français : 274 questions ; Organisation : 21 questions.

## V17.46.0 – Vocabulaire et cohésion textuelle
- Ajout de 6 exercices rédigés de niveau 3 (12 points) : nuances lexicales, reprises, connecteurs, registre, intention et ambiguïté référentielle.
- Enrichissement de la fiche de théorie du chapitre Vocabulaire.

## V17.45.0 – Renforcement de la rédaction française
- Ajout de cinq tâches originales de production écrite de niveau 3 : courriel de réclamation, récit à point de vue imposé, article informatif, révision/enrichissement d’un texte et argumentation nuancée.
- Chaque tâche comprend une réponse modèle, une consigne de longueur, une grille analytique sur 15 points et des métadonnées pédagogiques.
- Ajout de 5 exercices et 75 points potentiels au chapitre Rédaction.
- Vérifications : identifiants uniques, cohérence des barèmes, syntaxe des scripts et intégrité de l’archive.

## [17.44.0] – 2026-12-11
- Ajout de 6 exercices rédigés de niveau 3 dans le chapitre Orthographe (18 points).
- Ajout d’une méthode de relecture et de vérification des accords.

# V17.43.0 – Approfondissement de la conjugaison française

- Ajout de 6 exercices originaux de niveau 3, à réponse rédigée, pour 18 points.
- Notions : concordance des temps, valeurs de l’imparfait/passé simple/plus-que-parfait, discours direct et indirect, réécriture avec changement de personne et accords.
- Ajout d’une synthèse méthodologique à la théorie du chapitre Conjugaison.
- Les autres chapitres, profils, progression, données et paramètres Supabase sont conservés.
- Contrôles : identifiants uniques, barèmes totalisant 18 points, syntaxe JavaScript et intégrité ZIP.

# V17.42.0 – Approfondissement de la grammaire française

- Ajout de 6 exercices originaux de niveau 3, tous à réponse rédigée avec barème analytique (18 points).
- Notions : phrase complexe et propositions, accord du participe passé avec avoir, COD/COI, proposition relative, liens logiques et reprises pronominales.
- Ajout d’une section méthodologique dans le chapitre Grammaire.
- Les autres chapitres, profils, progression et paramètres de synchronisation sont conservés.
- Contrôles : identifiants uniques, somme des barèmes, syntaxe JavaScript et intégrité ZIP.

## V17.41.0
- Ajout d’un dialogue d’écoute à plusieurs interlocuteurs, avec informations rectifiées, décisions finales, horaires, effectifs et consignes pratiques.
- Sept exercices (14 points) : quatre QCM et trois réponses rédigées avec barèmes détaillés.



## V17.60.0 — Préparation des audios néerlandais TTS
- Association des 26 textes d'écoute néerlandais à des chemins MP3 dédiés.
- Ajout du manifeste `audio-manifest-nl.json`.
- Ajout du générateur `generate_nl_audio.py` utilisant une session HTTPS persistante.
- Les MP3 doivent être générés avant publication ; les chemins sont préparés mais les fichiers audio ne sont pas inclus.
