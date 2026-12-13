## V17.62.36 — 13/12/2026
- Ajout de l’écoute longue néerlandaise 30 au manifeste TTS NAS.
- Correction du générateur : il traite désormais toutes les entrées du manifeste (27 à 30) et conserve les MP3 déjà présents ; seul le fichier 30 manquant sera généré.
- Synchronisation de VERSION.txt, README, CHANGELOG, pieds de page, manifeste et cache service worker.

## V17.62.35 — 13/12/2026

- Préparation d’une quatrième écoute conversationnelle néerlandaise « De afspraak die verandert » : changement de salle et d’horaire, accès alternatif, distinction entre heure de début et heure limite, estimation et information confirmée.
- Script TTS NAS ajouté dans `audio-scripts-nl-30.md` et rapport de préparation dans `Audit/PREPARATION_ECOUTE_NL_30_V17.62.35.md`.
- Le MP3 n’est pas encore généré ; aucune question n’est ajoutée à la banque avant contrôle de l’enregistrement.
- Aucun exercice, audio existant, historique élève ou fichier de `assets/official/` n’est modifié.

## V17.62.34 — 13/12/2026

- Badges quantifiés : la progression chiffrée (nombre atteint / objectif et pourcentage) reste visible après déblocage, avec la date d’obtention si disponible.
- Les compteurs utilisent le nombre de résultats d’exercices enregistrés dans le profil ; les objectifs non quantifiés conservent leur affichage habituel.
- Aucun contenu pédagogique, exercice, audio ou donnée de progression n’est modifié.


- Intégration de l’écoute néerlandaise 29 « De schooltuin » avec quatre questions multi-informations et barèmes analytiques.
- Simulation d’audition étendue à 12 questions, 36 points et 45 minutes (écoutes 27 à 29).
- Affichage de la progression chiffrée des badges de traitement de questions (ex. 132/500 et pourcentage).
- Conservation des exercices et audios antérieurs, ainsi que de `assets/official/`.

## Nouveautés V17.62.32

- Préparation d’une troisième écoute néerlandaise originale (`nl-listening-29`) : conversation à trois autour d’un projet de jardin scolaire, avec changement de programme, contraintes horaires et décision encore à confirmer.
- Ajout du script détaillé `audio-scripts-nl-29.md` et de son entrée dans `audio-manifest-nl-long.json`, pour génération exclusivement via le TTS NAS du projet.
- Aucune nouvelle question n’est encore intégrée : le MP3 doit d’abord être généré puis contrôlé afin de garantir la concordance exacte entre l’audio, les questions et les réponses attendues.
- Les 46 activités néerlandaises existantes et les 28 MP3 néerlandais présents dans `assets/audio/` sont préservés.
- Rapport : `Audit/PREPARATION_ECOUTE_NL_29_V17.62.32.md`.

## Nouveautés V17.62.31

- Ajout d’une simulation ciblée de compréhension à l’audition néerlandaise : 8 questions fixes (Q39–Q46), les deux nouveaux audios, 24 points et 35 minutes indicatives.
- Les huit questions sont sélectionnées explicitement, dans l’ordre, et leurs barèmes analytiques de 3 points sont conservés.
- La simulation est distincte du format long néerlandais de 22 questions ; les réponses construites restent évaluées par grille.
- Rapport : `Audit/SIMULATION_AUDITION_NL_V17.62.31.md`.
- Les banques de questions et les fichiers audio ne sont pas modifiés.

## Nouveautés V17.62.30

- Intégration de deux nouveaux supports audio néerlandais fournis par Julien (`nl-listening-27.mp3` et `nl-listening-28.mp3`) dans `assets/audio/`.
- Ajout de huit questions de compréhension multi-informations (quatre par écoute), avec réponses attendues, explications et barèmes analytiques.
- Les 38 activités antérieures et les 26 anciens fichiers audio sont préservés.
- Rapport : `Audit/INTEGRATION_ECOUTES_NL_27_28_V17.62.30.md`.

## Nouveautés V17.62.29

- Audit transversal des 87 réponses construites en mathématiques : 74 grilles structurées valides, 3 absentes et 10 non conformes.
- Rapport détaillé ajouté dans `Audit/AUDIT_REPONSES_CONSTRUITES_MATHS_V17.62.29.md`.
- Aucune question, réponse attendue, grille existante, donnée ou progression n'a été modifiée. Les grilles officielles non conformes restent en saisie manuelle plutôt que d'être corrigées sans source.

- Correctif du contrôle des réponses construites en mathématiques comportant plusieurs résultats : le moteur reconnaît désormais les résultats finaux attendus lorsqu'ils sont écrits à la fin de lignes de calcul distinctes, même si l'élève a détaillé ses étapes.
- Le contrôle vérifie les résultats dans l'ordre et évite de confondre une valeur intermédiaire avec le résultat final. Les questions et leurs corrigés ne sont pas modifiés.
- Test de régression sur la réponse de l'épreuve CE1D 2025, Q4 : les deux résultats finaux `23/12` et `2` sont reconnus malgré les étapes de calcul présentes ; une réponse avec un résultat manquant ou faux reste refusée.
- Aucun contenu de banque, identifiant de question, barème, audio ou progression élève n'est modifié.

## Nouveautés V17.62.27
- Ajout d'un manifeste TTS dédié aux écoutes longues néerlandaises 27 et 28, avec deux interlocuteurs distincts et les chemins MP3 cibles.
- Ajout de `generate_nl_long_audio.py` : contrôle de santé et de disponibilité de la voix sur le NAS, attente des tâches, validation minimale du MP3 et conservation des fichiers déjà présents. Le remplacement nécessite explicitement `--force`.
- Les scripts et le générateur sont préparés, mais les MP3 ne sont pas générés dans cet environnement : le NAS privé n'est pas joignable depuis l'environnement de travail. Aucun audio n'est prétendu prêt ou intégré.
- Les 38 activités et les 26 MP3 NL existants sont conservés ; aucune question ni progression n'est modifiée.

## Nouveautés V17.62.26
- Préparation de deux scripts originaux d'écoutes longues néerlandaises à trois voix : sortie scolaire et activité au centre de jeunesse.
- Ajout des compétences visées, questions proposées, réponses attendues et barèmes indicatifs dans `Audit/PREPARATION_ECOUTES_LONGUES_NL_V17.62.26.md`.
- Les scripts sont prêts pour une génération audio avec le TTS NAS existant ; aucun MP3 n'a été généré ni intégré dans cette version. Les 38 activités actives et les 26 audios NL existants sont préservés.

## Nouveautés V17.62.25

- Néerlandais – compréhension à l’audition : ajout de trois activités (Q36 à Q38) ciblant l’intention du locuteur, la déduction d’une conséquence et la distinction entre ouverture des portes et début d’un événement.
- Chaque activité s’appuie sur un extrait audio néerlandais existant, avec consigne et correction explicative en français et barème analytique de 2 points.
- Ajout d’une méthode pour distinguer le sujet d’un message, son objectif, l’action attendue et les conséquences annoncées.
- Aucun fichier audio n’a été créé ou remplacé ; les 26 audios néerlandais sont conservés. Les questions précédentes restent inchangées.
- Rapport : `Audit/AUDIT_ECOUTE_NEERLANDAIS_INTENTION_V17.62.25.md`.

## Nouveautés V17.62.24

- Néerlandais – compréhension à l’audition : ajout de quatre activités originales (Q32 à Q35) construites à partir de quatre extraits audio néerlandais déjà présents dans la banque. Elles travaillent la distinction entre informations modifiées et inchangées, la chronologie, les dates limites et la sélection de plusieurs informations.
- Chaque nouvelle activité comporte une réponse de référence, une explication en français et un barème analytique de 2 à 4 points.
- Enrichissement de la méthode d’écoute : marqueurs d’opposition, échéances, chronologie et contrôle de complétude.
- Les 26 fichiers audio néerlandais existants sont conservés. Aucun nouvel audio n’a été généré.
- Les questions et données déjà présentes avant cette version sont conservées ; les nouvelles activités réutilisent des extraits audio existants.
- Rapport : `Audit/AUDIT_ECOUTE_NEERLANDAIS_V17.62.24.md`.

## Nouveautés V17.62.23

- Audit transversal des 337 réponses construites des quatre matières : Français 95, Sciences 84, Mathématiques 87, Néerlandais 71.
- Confirmation de 25 critères fractionnés en Français et 20 en Sciences ; toutes les sous-grilles contrôlées respectent le total de leur critère parent.
- Identification de 13 grilles historiques de Mathématiques non exploitables automatiquement (3 absentes et 10 mal structurées ou incohérentes) ; elles restent accessibles via l’estimation manuelle.
- Correctif : sauvegarde et restauration de la saisie manuelle des points dans les brouillons d’examens, y compris après interruption avant validation. Compatibilité conservée avec les anciens brouillons.
- Aucun énoncé, corrigé attendu, identifiant ou barème maximal de question n’a été modifié.
- Rapport : `Audit/AUDIT_TRANSVERSAL_BAREMES_QUATRE_MATIERES_V17.62.23.md`.

# V17.62.22 – Notation fractionnable des réponses construites en Français

- 25 critères de Français décomposés en 63 sous-critères pondérés.
- Couverture : dossier documentaire, interprétation de récits, synthèse, argumentation et productions écrites fonctionnelles.
- Conservation stricte des points maximaux des questions et des critères ; aucun énoncé ou corrigé attendu modifié.
- Aucun changement aux banques Mathématiques, Sciences ou Néerlandais.
- Rapport : `Audit/AUDIT_NOTATION_FRACTIONNABLE_FRANCAIS_V17.62.22.md`.

# V17.62.21 – Notation fractionnable des réponses construites

- 20 critères de Sciences explicitement décomposés en sous-éléments pondérés.
- Prise en charge des sous-critères dans les exercices et les examens chronométrés.
- Conservation des points maximaux et des sélections dans les brouillons.
- Aucun énoncé, corrigé attendu ou barème total modifié.
- Rapport : `Audit/AUDIT_NOTATION_FRACTIONNABLE_SCIENCES_V17.62.21.md`.

# V17.62.20 – Audit qualité des barèmes des réponses construites

- Audit des 179 réponses construites en Français et Sciences : 773 critères, 179 grilles dont le total correspond exactement au barème.
- Identification de 25 critères de Sciences qui annoncent explicitement un crédit partiel que l’interface à cases à cocher n’applique pas.
- Aucun énoncé, corrigé, identifiant, barème ou contenu de banque n’a été modifié.
- Rapport : `Audit/AUDIT_QUALITE_BAREMES_REPONSES_CONSTRUITES_V17.62.20.md`.

# V17.62.19 – Correction IA facultative et estimation provisoire locale

- Les réponses construites peuvent recevoir une estimation provisoire calculée localement à partir des critères cochés par l’élève.
- La validation de cette estimation déverrouille la progression sans appel à Supabase/OpenAI.
- Le commentaire IA devient facultatif et n’altère pas le score provisoire.
- Les résultats distinguent explicitement auto-évaluation provisoire et commentaire IA.
- Vérification de cohérence des barèmes avant tout calcul local.
- Aucun énoncé, corrigé, identifiant d’exercice ou contenu des banques n’a été modifié.

# V17.62.18 – Fiabilisation du chronométrage et de la reprise des examens

- Enregistrement d’une échéance absolue par bloc chronométré.
- À la reprise, le temps écoulé depuis la dernière sauvegarde est désormais déduit, même si l’élève n’a pas interagi juste avant de quitter la page.
- La pause entre les blocs reste hors chronomètre.
- Compatibilité avec les brouillons antérieurs et sauvegarde sur `pagehide` / changement de visibilité.
- Aucun exercice, identifiant, barème ou historique de progression modifié.

# V17.62.17 – Deuxième examen blanc Sciences à dossiers alternatifs

- Ajout de deux dossiers documentaires originaux : pollinisation et techniques de séparation des mélanges.
- Alternance automatique des deux paires de dossiers entre deux passations successives de l’examen blanc long Sciences.
- Conservation de la structure : 30 questions, 20 au bloc 1 et 10 au bloc 2, avec un dossier documentaire par bloc.
- Aucun exercice existant, identifiant historique, corrigé, barème ou progression n’a été modifié.
- Rapport : `Audit/AUDIT_EXAMEN_BLANC_SCIENCES_ALTERNATIF_V17.62.17.md`.

# V17.62.16 – Examen blanc Sciences structuré par dossiers

- L’examen long Sciences comprend systématiquement deux dossiers multi-documents distincts, répartis entre les deux blocs : isolation thermique (bloc 1) et qualité d’un ruisseau (bloc 2).
- Le générateur conserve un dossier déjà sélectionné et, sinon, remplace une question non rédigée du même chapitre et du même bloc. Le total reste de 30 questions.
- Les deux dossiers s’appuient sur les missions originales ajoutées en V17.62.15 ; aucune question historique n’est modifiée.
- Rapport : `Audit/AUDIT_EXAMEN_BLANC_SCIENCES_MULTI_DOSSIERS_V17.62.16.md`.

# V17.62.16 – Dossiers documentaires multi-documents en Sciences

- Ajout de deux missions originales multi-documents : qualité d’un ruisseau et comparaison de matériaux isolants.
- Chaque dossier combine trois documents, des données tabulaires, une analyse croisée, une conclusion argumentée et l’examen des limites du protocole.
- Le générateur des examens blancs Sciences privilégie désormais les missions explicitement balisées comme dossiers multi-documents et en intègre une par simulation.
- Les questions existantes, leurs identifiants, leurs corrigés et les progressions ne sont pas modifiés.
- Rapport : `Audit/AUDIT_DOSSIERS_DOCUMENTAIRES_SCIENCES_V17.62.16.md`.
