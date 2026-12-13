# Cap CE1D 2027 – V17.62.2

## Nouveautés V17.62.2
- Ajout d’un atelier de résolution de problèmes expérimentaux en Sciences : hypothèse, protocole équitable, variables, lecture de données, interprétation et conclusion argumentée.
- Deux situations guidées avec données explicitement simulées : croissance de jeunes plants et perméabilité de sols.
- Auto-vérification de la conclusion écrite, sans envoi ni sauvegarde des réponses.
- Accès depuis le portail Sciences et prise en compte dans le cache hors ligne.

## Nouveautés V17.62.1
- Ajout d’un atelier de construction scientifique : graphique à partir de données, circuit électrique à compléter et chaîne alimentaire à ordonner.
- Manipulations souris et tactile, rétroactions explicatives et méthodes guidées.
- Accès intégré au portail Sciences ; aucun exercice ni aucune progression existante modifiés.


## Nouveautés V17.62.0
- Atelier de placement de 16 légendes sur quatre schémas scientifiques : circuit, cycle de l’eau, réseau alimentaire et appareil respiratoire.
- Manipulation par glisser-déposer, avec alternative tactile/clavier par sélection puis cible, correction immédiate et explication.
- Scores locaux à la page ; aucune donnée de progression existante modifiée.

## Nouveautés V17.61.9
- Atelier de schémas scientifiques interactifs : circuit électrique, cycle de l’eau, réseau alimentaire et appareil respiratoire.
- Questions de compréhension avec rétroaction explicative et score local.
- Accès depuis les leçons Sciences et disponibilité hors ligne via le service worker.
- Aucun exercice existant ni aucune progression élève n’est modifié.


## Nouveautés V17.61.8
- Laboratoire interactif Sciences : mesure, construction de graphiques et conception d’expériences.
- Trois simulations guidées, avec méthode et limites clairement expliquées : `laboratoire-interactif-sciences.html`.
- Accès depuis les leçons Sciences aux simulations, aux ateliers pratiques et aux fiches visuelles.
- Les exercices et les progressions existantes sont conservés.


## Nouveautés V17.61.6
- Huit supports visuels intégrés aux théories Sciences.
- Fiches didactiques imprimables : `fiches-visuelles-sciences.html`.
- Les exercices et les progressions existantes sont conservés.

## V17.61.5 – Clarification de la préparation aux compétences de mesure et de représentation

- Renforcement de la théorie du chapitre « Démarche scientifique » pour expliciter C7 (identifier la grandeur et choisir l’instrument), C8 (exprimer la mesure avec valeur, unité, précision et encadrement éventuel) et C14 (organiser les données et construire un graphique adapté).
- Ajout de méthodes pas à pas, d’exemples concrets, de repères de choix d’instruments et de graphiques, ainsi que des erreurs fréquentes à éviter.
- Les contenus de théorie sont alignés sur les formulations des Socles de compétences Sciences, sans étendre les attendus au-delà du niveau III.
- Aucun exercice, identifiant, réponse, barème, progression ou historique élève n’a été modifié.
- Contrôles : parsing JSON, comparaison intégrale des objets de questions avant/après, contrôle des sections pédagogiques et syntaxe des scripts. Pas de test navigateur réel, de validation enseignante ni de test Supabase/OpenAI en production.

# Cap CE1D 2027 – V17.61.5

## V17.61.4 – Renforcement des domaines matière, air-eau-sol et lumière

- Ajout de quatre missions documentaires originales : météo et évaporation ; profil de sol, roches et érosion ; masse volumique ; formation et variation des ombres.
- Les activités précédentes, leurs identifiants, réponses, barèmes et progressions sont conservés.
- Audit détaillé : `Audit/AUDIT_RENFORCEMENT_SCIENCES_V17.61.4.md`.
- Contrôles locaux : données JSON, unicité des quatre nouveaux identifiants, barèmes et intégrité de l’archive.

## V17.61.3 – Renforcement de la démarche scientifique

- Ajout de trois missions documentaires originales dans le chapitre « La démarche scientifique » : classement autonome de sols (C12), confrontation d’hypothèses à plusieurs résultats (C15), construction d’un concept d’isolant thermique à partir d’exemples et contre-exemples (C16), avec transfert à un nouveau matériau (C17).
- Chaque mission comporte des documents, une réponse de référence, un corrigé explicatif et un barème analytique totalisant respectivement 6, 7 et 7 points.
- Les 32 activités existantes, leurs identifiants, réponses, barèmes et progressions sont conservés sans modification.
- Les trois nouvelles missions sont signalées au générateur documentaire (`missionDocumentary: true`) et ajoutées au chapitre Sciences.
- Mise à jour de VERSION.txt, README.md, CHANGELOG.md, du pied de page, du manifeste et du cache du service worker.
- Contrôles locaux : parsing JSON applicatif, unicité des identifiants, cohérence des barèmes et intégrité ZIP. Pas de test navigateur réel, de validation enseignante ni de test Supabase/OpenAI en production.


## V17.61.0 – Préparation de la génération des audios français

- Ajout du manifeste `audio-manifest-fr.json` contenant les sept scripts français actuellement associés aux exercices d’écoute.
- Ajout de `generate_fr_audio.py` pour générer et remplacer directement les sept MP3 via le service TTS du NAS.
- Les dialogues utilisent les balises de changement d’interlocuteur déjà prises en charge par l’API (voix Emma/Siwis et Lucas/Tom).
- Les noms de fichiers et les associations audio de l’application sont conservés. Les audios NL ne sont pas modifiés.
- La génération effective doit être lancée depuis un poste ayant accès au service TTS du NAS.

## V17.59.0 – Préparation du lecteur audio TTS

- Le lecteur néerlandais accepte désormais un fichier MP3 défini par la propriété facultative `audioFile` de la question.
- En l’absence de `audioFile`, la lecture SpeechSynthesis existante reste disponible.
- Le déblocage de la transcription après deux écoutes est conservé pour les MP3 et la lecture vocale navigateur.
- Aucun contenu pédagogique, réponse, barème, compte, progression ou code Supabase n’a été modifié.
- Aucun MP3 néerlandais n’est inclus : les chemins `audioFile` seront renseignés après génération et contrôle des enregistrements.

## V17.58.0 – Déblocage du parcours après échec de correction IA

- Lorsqu'une correction IA de réponse rédigée est refusée, annulée ou indisponible, le champ de réponse est de nouveau modifiable.
- Le bouton de vérification est réaffiché afin que l'élève puisse corriger sa réponse et relancer l'analyse.
- Aucun point n'est attribué tant que l'analyse IA obligatoire n'a pas abouti.
- Aucun changement des questions, barèmes, profils, données de progression ou du backend.

## V17.55.0 – Corpus de tests du correcteur IA

- Ajout d’un corpus de 24 réponses synthétiques couvrant six questions ouvertes de compréhension à l’écoute.
- Scénarios : reformulation équivalente, réponse partielle, contradiction et hors sujet.
- Livrables JSON, CSV et rapport Markdown dans `QA_CORRECTION_IA_V17.55.0/`.
- Aucun changement du code applicatif, des barèmes, des données élèves ou du backend. Aucun test réel de la fonction IA/Supabase.

## V17.54.0 — Contrôle de cohérence du correcteur IA
- Validation de la cohérence entre score global et points attribués aux critères, pour exercices et examens.
- Blocage de toute estimation incohérente ou hors barème.

## V17.53.0 — Audit de la correction des réponses ouvertes
- Audit statique des 51 questions du chapitre français « Compréhension à l’écoute ».
- Vérification des grilles des réponses rédigées et analyse des limites de correction binaire/IA.
- Aucun changement des questions, barèmes, comptes, données de progression ou backend.

## V17.52.0 — Renforcement de la compréhension à l’écoute
- Ajout de six tâches ouvertes : prise de notes, mise en relation, inférence, synthèse et reformulation fidèle.
- Banque d’écoute portée de 45 à 51 questions.
- Scripts audio et progression existants conservés.

# Cap CE1D 2027 – V17.51.0

## V17.51.0 – Diversification des voix pour l’écoute française
- Régénération des 7 supports audio avec plusieurs profils de synthèse (variations de voix, débit et hauteur).
- Le dialogue final est désormais interprété par quatre voix synthétiques distinctes correspondant aux quatre interlocuteurs.
- Les scripts écrits, les questions, les réponses, les points et les associations audio restent inchangés.
- Mention de transparence mise à jour dans l’interface : voix synthétiques, non officielles.
- Limite : les voix restent artificielles ; les profils ne remplacent pas des locuteurs humains enregistrés.


## V17.50.0 – Simulation française sur 95 points
- Ajout d’une simulation de français distincte en 23 questions, alignée sur les quatre parties et le barème CE1D 2026 : écoute 16, fiction 27, dossier 17, écriture 35 points.
- Sélection : 10 questions d’écoute, 6 de fiction, 6 sur le dossier documentaire et une production écrite longue.
- Deux blocs de 100 minutes ; pause et reprise dédiées après la question 16.
- Les contenus sont originaux ; l’écoute utilise les scripts de l’application et ne reproduit pas un audio officiel. Le barème de la production écrite est ramené à 35 points pour cette simulation.
- L’ancien examen blanc français de 40 questions est conservé.


## V17.48.0 – Audit global du français
- Audit statique de la banque française et de la simulation complète, sans modification du contenu pédagogique ni du moteur d'examen.
- Banque : 274 questions réparties dans 8 chapitres.
- Identification des priorités : écoute sans audio natif, normalisation des métadonnées, et alignement de la simulation longue sur le barème officiel.
- Contrôles : identifiants uniques, champs essentiels, syntaxe JavaScript et intégrité de l'archive.


## V17.47.0 – Organisation et cohérence des textes
- Ajout de 6 exercices originaux de niveau 3 au chapitre Organisation (18 points).
- Exercices : ordre chronologique, unité thématique, connecteurs, transformation de notes, progression et conclusion.
- Théorie enrichie : méthode de révision de la cohérence textuelle.
- Banque française : 274 questions ; chapitre Organisation : 21 questions.

## V17.46.0 – Vocabulaire et cohésion textuelle
- 6 exercices rédigés originaux de niveau 3, 12 points au total.
- Notions : précision lexicale, reprises nominales/pronominales, connecteurs, registre, lexique évaluatif et ambiguïté.

## V17.45.0 – Renforcement de la rédaction française
- Ajout de cinq tâches originales de production écrite de niveau 3 : courriel de réclamation, récit à point de vue imposé, article informatif, révision/enrichissement d’un texte et argumentation nuancée.
- Chaque tâche comprend une réponse modèle, une consigne de longueur, une grille analytique sur 15 points et des métadonnées pédagogiques.
- Ajout de 5 exercices et 75 points potentiels au chapitre Rédaction.
- Vérifications : identifiants uniques, cohérence des barèmes, syntaxe des scripts et intégrité de l’archive.

## V17.44.0 – Orthographe approfondie
- 6 exercices originaux de niveau 3, 18 points.
- Accords dans le GN, sujet-verbe, participe passé avec avoir, relecture, ponctuation du dialogue et homophones.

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

## V17.41.0 – Dialogue d’écoute à plusieurs interlocuteurs

- Dialogue original à quatre interlocuteurs, avec corrections d’informations et changements de décision.
- Sept questions : quatre QCM et trois réponses construites, pour 14 points.
- Compétences : prélèvement, combinaison, cohérence, rectifications et synthèse.
- Support lu par la synthèse vocale du navigateur ; pas d’enregistrement professionnel.


- Audit théorie et compétences C7/C8/C14 : `Audit/AUDIT_THEORIE_COMPETENCES_C7_C8_C14_V17.61.5.md`.


## Supports pratiques Sciences – V17.61.7

Le parcours Sciences propose désormais un livret de huit ateliers pratiques (`atelier-pratique-sciences.html`) en complément des fiches visuelles A4 (`fiches-visuelles-sciences.html`). Les deux ressources sont accessibles depuis les leçons de Sciences et prévues dans le cache hors ligne. Les ateliers comportent du matériel courant, des protocoles, des tableaux de mesures, des schémas et des pistes de correction.
