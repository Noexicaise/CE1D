# V10.47.0 — Suppression de la tuile Sciences en double

- Correction de `renderExamChoices()` : Sciences était généré une première fois par la boucle générique des matières, puis ajouté une seconde fois avec ses choix de formats.
- La boucle générique ignore maintenant `sci` ; la carte dédiée Sciences reste seule et conserve les boutons Entraînement (15 questions) et Examen blanc (30 questions).
- Les cartes Français, Mathématiques, Néerlandais et Examen complet CE1D ne sont pas modifiées. Aucun changement de données, de scores, de progressions ou de Supabase.

# V10.46.0 — Relecture grammaire, conjugaison et orthographe

- `conjugaison-q005` : la consigne « Hier, nous … au musée » ne précisait pas le genre du groupe sujet. Comme le choix attendu était « sommes allés », la question précise désormais qu’il s’agit d’un groupe de garçons ; l’explication rappelle l’accord du participe passé avec le sujet lorsque l’auxiliaire est être.
- Relecture ciblée des 23 questions de grammaire, 23 de conjugaison et 23 d’orthographe : les autres réponses et explications examinées ne présentaient pas d’erreur certaine nécessitant une modification. Les points dépendant du contexte grammatical ou d’une formulation à discuter sont consignés dans le rapport.
- Aucun changement des points, des tentatives, des progressions ou du schéma Supabase.

# V10.45.0 — Relecture de la compréhension à l’écoute

- `fr-ecoute-q026-2` : reformulation de la question « Comment les échanges sont-ils suivis ? », qui présupposait un suivi alors que le script précise qu’aucun emprunt n’est enregistré. La question demande maintenant ce que le message indique au sujet de l’enregistrement des emprunts. Le corrigé (réponse : aucun emprunt n’est enregistré) et les choix restent cohérents.
- Relecture ciblée des scripts d’écoute associés aux séries examinées : les réponses contrôlées correspondent aux informations des scripts. Les autres points à valider sont consignés dans le rapport d’audit.
- Aucun changement des points, des tentatives, des progressions ou du schéma Supabase.

# V10.44.0 — Relecture pédagogique ciblée du français

- `fr-orthographe-q020` : précision de l’explication sur la formation de « malheureusement » (féminin « malheureuse » + suffixe `-ment`). La réponse attendue reste inchangée.
- Relecture ciblée des 8 chapitres de français et contrôle des barèmes des productions écrites ; aucun autre changement de contenu sans erreur certaine identifiée.
- Ajout du rapport `AUDIT_PEDAGOGIQUE_FRANCAIS_V10.44.0.md`, qui distingue la correction certaine des points à faire valider par un enseignant.
- Aucun changement Supabase, aucune migration et aucune réinitialisation des progressions.

# V10.43.0 — Harmonisation graphique de l’écran des examens blancs

- Cartes de matières alignées en haut et espacements harmonisés dans la grille des examens.
- Sciences présente les formats entraînement (15 questions) et examen long (30 questions), avec une carte cohérente avec les autres matières.
- Ajout d’un appel à l’action visible sur la carte de l’examen complet CE1D.
- Aucun changement des données, des scores, des progressions ou de Supabase.

# V10.42.0 — Correctif bloquant : rétablissement de l’accès aux mathématiques

- `priorityForChapter()` appelait `mathPriority()`, fonction inexistante ; la table déclarée `MATH_PRIORITY` est maintenant utilisée directement.
- Ajout d’une priorité de repli pour éviter qu’un identifiant de chapitre non répertorié ne bloque l’affichage.
- Rétablissement de l’ouverture des chapitres de mathématiques et des filtres/tri qui évaluent la priorité CE1D.
- Aucun contenu pédagogique, exercice, corrigé, score ou progression modifié ; aucun changement Supabase. Rapport : `CORRECTIF_ACCES_MATHEMATIQUES_V10.42.0.md`.

# V10.41.0 — Corrections ciblées en algèbre, géométrie et problèmes

- `algebre-q011` : reformulation d’une consigne ambiguë ; la lecture attendue est désormais « le double d’un nombre, puis diminuer le résultat de 5 ».
- `geometrie-q018` : correction de la réponse attendue de « rectangle en B » vers « rectangle en A », conformément aux coordonnées A(2 ; 1), B(7 ; 1) et C(2 ; 5).
- `math-calcul-multi-001` : clarification de la consigne pour demander le solde restant après paiement, et non une somme « restant à payer ».
- Ajout du rapport `AUDIT_MATHEMATIQUES_ALGEBRE_GEOMETRIE_PROBLEMES_V10.41.0.md`. Aucun changement Supabase, aucune migration et aucune réinitialisation des progressions.

# V10.40.0 — Relecture des fractions, probabilités et statistiques

- `fractions-q008` : retrait d’une option équivalente à la réponse attendue, afin de rendre le QCM non ambigu.
- `probabilites-q014` : correction de la liste des bonnes réponses ; les événements « nombre pair », « nombre supérieur à 3 » et « nombre inférieur à 4 » ont chacun une probabilité de 1/2 sur un dé équilibré.
- Ajout du rapport `AUDIT_MATHEMATIQUES_FRACTIONS_DONNEES_V10.40.0.md`.
- Aucun changement des barèmes, des progressions ou de Supabase.

# V10.39.0 — Clarification des consignes et barèmes en mathématiques

- Géométrie (`geometrie-q031`) : la propriété des diagonales du losange est désormais formulée dans le cadre d’un parallélogramme.
- Construction (`math-geo-construct-003`) : retrait des demandes de calcul et de conclusion non saisies par l’interface de construction ; le corrigé conserve l’explication complémentaire.
- Problème (`calcul-q022-v2`) : explicitation du quotient entier et du reste (25 par groupe, 2 restants).
- Ajout du rapport d’audit des consignes et des réponses géométriques/problèmes. Aucun changement Supabase, aucune migration et aucune réinitialisation des progressions.

# V10.38.0 — Relecture des corrigés de mathématiques

- Correction du corrigé de `nombres-q018` : la réponse correcte est 4 128, car 4 + 1 + 2 + 8 = 15, multiple de 3. La réponse cochée désignait auparavant 4 126.
- Ajout d’un rapport d’audit ciblé séparant les anomalies certaines des contrôles structurels et des points restant à valider par un enseignant.
- Nettoyage des doublons documentaires des versions 10.34.0 à 10.37.0 ; aucun historique antérieur supprimé.
- Aucun changement Supabase, aucune migration et aucune réinitialisation des progressions.



# V10.37.0 — Restauration de l’historique et audit ciblé des mathématiques

- Restauration de l’historique complet du README et du CHANGELOG à partir de la dernière documentation cumulative complète, puis ajout des versions 10.34.0 à 10.37.0.
- Correction de quatre étiquettes taxonomiques mathématiques : des réponses courtes automatiquement corrigées étaient classées à tort comme productions rédigées.
- Contrôle structurel des 255 questions de mathématiques : identifiants uniques, énoncés, explications, barèmes et index de réponses.
- Ajout du rapport `AUDIT_PEDAGOGIQUE_MATHEMATIQUES_V10.37.0.md`, qui distingue les contrôles automatisés des validations pédagogiques humaines.
- Aucun changement Supabase, aucune migration et aucune réinitialisation des progressions.

# V10.36.0 — Accès au format long de néerlandais

- Le format long de néerlandais (22 questions) est désormais accessible depuis l’écran des examens.
- Présentation explicite des deux blocs : compréhension à l’audition/lecture puis deux productions écrites.
- Rappel que l’expression orale est travaillée séparément et nécessite une appréciation humaine.
- Inventaire des banques et contrôle des sélections documentés dans `AUDIT_EXAMENS_BLANCS_V10.36.0.md`.
- Aucun changement du schéma Supabase et aucune modification des progressions existantes.

# V10.35.0 — Transparence des scores des examens blancs

- Les bilans précisent quand les productions écrites sont auto-évaluées et que leurs points sont déclaratifs.
- Le bilan imprimable reprend le même avertissement ; les libellés distinguent les questions au score maximal des réponses réellement corrigées.
- Les formats longs et les bilans par matière/compétence sont documentés dans l’audit des examens blancs.
- Aucun changement du schéma Supabase.

# V10.34.0 — Validation humaine des compétences

- Ajout d’une validation explicite depuis l’audit parent pour les compétences nécessitant un regard humain.
- La production écrite en français et en néerlandais rejoint les compétences orales du néerlandais dans ce circuit de vérification.
- Une validation devient possible uniquement lorsque le seuil de réussite et le nombre minimal de tentatives sont atteints.
- Une tentative postérieure à la validation impose une nouvelle vérification ; le parent peut aussi retirer une validation.
- Les validations sont stockées dans le JSON de progression existant et fusionnées lors de la synchronisation, sans modification du schéma Supabase.

# V10.33.0 — Fiabilisation des critères de réussite

- Les trois tentatives retenues pour calculer la maîtrise sont désormais triées explicitement par date avant pondération, indépendamment de leur ordre de stockage ou de synchronisation.
- Le libellé de vérification humaine est configurable par chapitre via `humanReviewLabel` ; à défaut, un libellé neutre « À vérifier par un adulte » est utilisé. Les chapitres d’oral conservent leur libellé oral existant lorsqu’il est défini.
- Aucun seuil, historique, résultat, contenu d’exercice ou schéma Supabase n’est modifié.

# V10.32.0 — Audit transversal et tri avancé des chapitres

- Ajout d’un tri des chapitres par ordre du programme, priorité CE1D, progression à renforcer en premier ou nombre d’activités. Le tri s’applique à l’intérieur de chaque domaine et ne modifie aucun résultat.
- L’audit pédagogique global présente maintenant la répartition des priorités CE1D par matière et vérifie leur couverture explicite, sans masquer une priorité manquante derrière une valeur par défaut.
- Les filtres existants restent combinables et le bouton de réinitialisation rétablit aussi le tri par défaut.
- Aucun changement des banques de questions, des critères de réussite, des tentatives, de Supabase ou des données élève.

## V10.31.0 — Approfondissement des sciences et schémas ciblés

- Énergie : transfert de chaleur par conduction, convection et rayonnement, avec exemples concrets.
- Corps humain : rôles complémentaires du squelette, des articulations, des muscles et du système nerveux.
- Air, eau et sol : approfondissement de la compressibilité et de la pression de l’air à partir d’une seringue bouchée.
- Ajout de schémas SVG dédiés à la chaîne énergétique, aux systèmes du corps et à la méthode de lecture des fossiles.
- Maintien des illustrations déjà présentes sur les autres chapitres ; aucun doublon de rangée de cartes réintroduit.
- Pas de changement aux banques d’exercices, aux résultats, aux filtres, aux critères de réussite ou à Supabase.

## V10.30.0 — Audit français et approfondissement ciblé

- Correction du comptage réel : 208 activités françaises (199 dans le tableau principal + 9 ajoutées par le module de variété), soit 840 activités dans les quatre matières.
- Enrichissement de la théorie de grammaire : expansions du nom, apposition et propositions relatives avec fonction du pronom relatif.
- Enrichissement de la théorie de conjugaison : accords du participe passé des verbes pronominaux selon la fonction de « se » et la place du COD.
- Mise à jour des rapports d’audit pour distinguer le comptage statique de la banque principale du comptage à l’exécution.
- Aucun changement des données de progression, des critères, des filtres, de Supabase ou des historiques.

## V10.29.0 — Correction du parcours adaptatif

- Correction de `weakChapterCandidates()` : passage de `chapter.id` à `chapterCompetency()` au lieu de l’objet chapitre complet.
- Rétablissement de la sélection des chapitres à travailler dans l’accueil et le parcours adaptatif.
- Aucun changement aux résultats enregistrés, aux critères de réussite ou à Supabase.

## V10.28.0 — Suppression des doublons visuels

- Retrait de la rangée de cartes redondante sous les schémas de synthèse.
- Conservation des illustrations détaillées et des schémas spécifiques aux chapitres.
- Détection de la présence visuelle fondée sur le conteneur didactique, et non uniquement sur la présence d’un SVG.
- Aucun changement fonctionnel aux exercices, aux filtres avancés, aux critères de réussite ou à la persistance Supabase.

## V10.27.0 — Approfondissement pédagogique ciblé

- 18 sections guidées supplémentaires : une dans chacun des 8 chapitres de sciences et des 10 chapitres de néerlandais. Les sciences comptent désormais 6 ou 7 sections par chapitre ; le néerlandais en compte 5.
- Sciences : protocoles expérimentaux, classification, lecture de graphiques, transferts d’énergie, fonctions des organes, cycle de l’eau, équilibre des écosystèmes et lecture des traces du passé.
- Néerlandais : consolidation de la langue en contexte, avec toutes les explications en français et des exemples néerlandais traduits.
- La recherche de chapitre parcourt désormais aussi le contenu des leçons et leurs aides méthodologiques.
- Filtre complémentaire par difficulté des activités (découverte, application, approfondissement).
- L’audit pédagogique exige désormais 350 mots cumulés, 5 sections guidées et 8 activités comme repères minimaux de structure.
- Aucun changement de schéma Supabase, aucune migration, aucune remise à zéro et aucune réécriture des résultats.

## V10.26.0 — Illustrations pédagogiques dans les 35 chapitres

- Supports visuels SVG ajoutés aux 35 chapitres des quatre matières.
- Six schémas détaillés conservés ; 29 illustrations de synthèse supplémentaires créées à partir des objectifs et étapes de chaque leçon.
- Couleurs, pictogrammes et repères adaptés à la matière ; légendes et explications textuelles maintenues.
- Affichage responsive et impression PDF pris en charge.
- Explications du néerlandais toujours en français.
- Aucun changement des données, des banques d’exercices, de Supabase, des filtres ou des critères de réussite.

## V10.25.0 — Priorités CE1D harmonisées dans les quatre matières

- Repères de priorité affichés dans les parcours, les cartes de chapitres et les leçons des quatre matières.
- Filtre de priorité aligné sur le niveau du chapitre, pour éviter que des questions marquées « non évaluées » masquent la priorité réelle du chapitre.
- Justification pédagogique accessible au survol et dans la leçon.
- Mention explicite du caractère indicatif et non officiel de ce classement.
- Aucun changement Supabase, aucune migration, aucune remise à zéro et aucune modification des résultats élève.

# Changelog

## V10.24.0 — Illustrations pédagogiques enrichies

- Schémas illustrés originaux ajoutés aux leçons de sciences : écosystème, cycle de l’eau, états de la matière et relations alimentaires.
- Visuels explicatifs ajoutés en français pour la grammaire (sujet, verbe, complément) et la conjugaison (passé, présent, futur).
- Légendes et explications textuelles associées aux illustrations ; affichage responsive et intégration à l’export PDF.
- Conservation des 35 cartes de synthèse, du contenu théorique approfondi, des exercices, des critères de réussite, de l’audit et des filtres avancés.
- Aucun changement Supabase, aucune migration SQL, aucune remise à zéro ni modification des données élève.


## V10.23.0 — Audit pédagogique global et dernière phase de consolidation

- Théorie néerlandaise enrichie dans les 10 chapitres avec explications, consignes, méthodes, pièges, indices et corrections en français ; exemples néerlandais conservés et traduits.
- Schémas de synthèse ajoutés aux 10 chapitres de néerlandais et aux 9 chapitres de mathématiques ; schémas français et sciences conservés.
- Filtres avancés par recherche, état de maîtrise, domaine, type d’activité, priorité CE1D, niveau et nombre d’activités.
- Audit pédagogique transversal : profondeur cumulée, sections structurées, volume d’exercices, schémas et langue d’explication.
- Accueil élève enrichi : compétences récemment confirmées, badges débloqués et prochaine étape de révision.
- Les compétences d’expression orale néerlandaise nécessitent une vérification humaine et ne sont pas certifiées automatiquement par des exercices écrits.
- Aucun changement Supabase, aucune migration SQL et aucune suppression de données.

## V10.22.0 — Schémas visuels pour les cours de français et sciences

- Ajout de cartes visuelles didactiques dans les 8 chapitres de français et les 8 chapitres de sciences : étapes de compréhension, structure de phrase, repères temporels, chaîne des accords, rédaction, écoute, cohérence et lexique ; démarche scientifique, besoins du vivant, états de la matière, transferts d’énergie, fonctions du corps, cycle de l’eau, écosystèmes et construction des connaissances.
- Schémas responsives composés de blocs colorés, lisibles sur mobile et dans les fiches PDF ; chaque schéma est accompagné d’un conseil de mémorisation.
- Correction du contexte matière lors de la génération des fiches PDF : les schémas et étiquettes utilisent désormais la matière du chapitre imprimé, et non la matière actuellement ouverte dans l’application.
- Les contenus des exercices, critères de réussite, paramètres Gemini et données Supabase sont inchangés. Aucune migration SQL, aucune remise à zéro et aucune suppression de progression.

## V10.21.0 — Renforcement des cours de français et sciences

- Leçons approfondies structurées dans les 8 chapitres de français et les 8 chapitres de sciences.
- Ajout d’exemples guidés, pièges à éviter, méthodes et pauses actives.
- Correction de l’affichage des chapitres Énergie et Matière en sciences.
- Lecture vocale des scripts d’écoute en français via la synthèse vocale du navigateur.
- Rectification du contenu sur la photosynthèse selon les Socles fournis.

## V10.20.0 — Harmonisation des critères de réussite globaux

- Alignement des indicateurs de maîtrise des chapitres, des résultats d’exercice, des vues par matière et de l’audit parental sur une seule règle : trois dernières tentatives pondérées, seuil et minimum d’essais configurés par compétence.
- Séparation des moyennes d’entraînement et des résultats d’examens blancs ; les deux restent visibles dans l’historique.
- Fiabilisation des badges globaux : exercices uniquement pour les moyennes, cinq exercices minimum par matière pour « Polyvalent », et lecture des examens depuis les tentatives réellement enregistrées.
- Aucun changement de schéma Supabase, aucune migration SQL, aucune remise à zéro.

# Changelog

## V10.19.2 — Correction IA avec Gemini

- Migration de la fonction Supabase Edge `correct-writing` vers l’API Gemini (`gemini-3.8-flash` par défaut).
- Ajout d’un avertissement permanent et d’une confirmation détaillée avant l’envoi du texte, de la consigne et du barème à Google. L’avertissement indique les conditions de l’offre gratuite, notamment l’utilisation possible des contenus pour améliorer les produits Google et l’examen possible de certains échanges.
- Clé `GEMINI_API_KEY` conservée côté serveur. Les erreurs Gemini (clé refusée, quota, réponse vide) sont journalisées sans enregistrer le texte de l’élève ni la clé.
- Aucun changement de base de données, aucune migration SQL, aucune remise à zéro.

- Amélioration du diagnostic des erreurs de correction IA : l’application lit désormais le message renvoyé par la fonction Edge au lieu d’afficher uniquement « Edge Function returned a non-2xx status code ».
- La fonction Edge distingue les erreurs de configuration, les refus de l’API OpenAI et les erreurs internes ; elle journalise le statut et le message technique sans journaliser le texte de l’élève ni la clé API.
- Aucun changement de schéma Supabase, aucune migration et aucune remise à zéro. **La fonction Edge `correct-writing` doit être redéployée** pour bénéficier des diagnostics côté serveur.

## V10.19.0 — Audit transversal des réussites

- Ajout d’un audit parental des **35 compétences/champs de révision** des quatre matières (Français 8, Mathématiques 9, Sciences 8, Néerlandais 10).
- Chaque compétence peut être incluse ou retirée du suivi des réussites, avec un seuil réglable à **75 % ou 85 %** et un minimum de **2 ou 3 tentatives**. Le retrait du suivi ne supprime aucune question ni aucun résultat.
- Harmonisation de la maîtrise : calcul pondéré sur les **trois dernières tentatives**, avec davantage de poids pour la plus récente ; une réussite n’est confirmée qu’après le nombre minimal d’essais et l’atteinte du seuil choisi.
- Ajout dans l’espace élève d’une section « Compétences reconnues », distincte des badges de motivation. Les badges « maîtrise confirmée » tiennent désormais compte des critères actifs.
- Gestion parentale des badges : masquer/réactiver les badges prédéfinis, créer des réussites personnalisées (exercices, moyenne, matière, jours actifs, examens) et supprimer les objectifs personnalisés.
- Correction de deux références de codes matière dans les badges Sciences et Langues modernes (`sci` et `nl`), qui empêchaient leur décompte correct. Correction de l’affichage du chapitre prioritaire dans le bilan imprimable.
- Les critères personnalisés sont stockés dans l’objet de progression du profil et préservés lors de la fusion locale/Supabase. **Aucune migration SQL et aucune réinitialisation de données**.
- Voir `AUDIT_REUSSITES_TRANSVERSAL.md` pour la méthode, les limites et les contrôles.

## V10.18.0 — Consolidation des langues modernes (néerlandais)

- Passage de 5 à **10 chapitres et 226 activités** en néerlandais, couvrant les cinq compétences CE1D : compréhension à l’audition, compréhension à la lecture, expression écrite, expression orale sans interaction et expression orale en interaction.
- Répartition : **87 QCM (38.5 %)**, 50 réponses construites, 68 productions rédigées avec barème et 21 associations.
- Ajout de 30 activités d’audition avec messages originaux lus par la synthèse vocale du navigateur ; la transcription se débloque après deux écoutes. La disponibilité d’une voix néerlandaise dépend de l’appareil. Les pistes audio officielles ne sont pas redistribuées.
- Ajout de textes fonctionnels, de productions écrites de 60 mots ou plus, de préparations à l’oral et de jeux de rôle inspirés des situations récentes du CE1D. Les tâches orales sont préparées par écrit puis prononcées par l’élève ; aucune reconnaissance vocale ni notation de la prononciation n’est intégrée.
- Examen blanc écrit de 22 questions : 10 d’audition, 10 de lecture et 2 productions écrites d’au moins 60 mots, en deux blocs de 100 et 50 minutes avec pause. L’oral reste entraîné séparément. Le barème est propre aux questions sélectionnées.
- Extension de la fonction Edge `correct-writing` aux productions en néerlandais A2- ; retour en français, critères et score indicatif. Déploiement de la fonction mise à jour et clé OpenAI côté serveur requis.
- Aucune migration SQL, aucun changement de schéma Supabase et aucune remise à zéro de progression. Voir `AUDIT_PEDAGOGIQUE_LANGUES_MODERNES.md`.

## V10.17.0 — Consolidation pédagogique des Sciences

- Passage à **8 chapitres et 151 activités Sciences**, couvrant les six domaines des Socles de compétences.
- Ajout des domaines air/eau/sol, environnement et histoire de la vie et des sciences, jusque-là insuffisamment représentés.
- Banque Sciences équilibrée entre **75 QCM et 76 activités non-QCM** : réponses courtes, raisonnements rédigés avec barème, associations, mises en ordre, choix multiples et tableaux numériques.
- Les mises en ordre et associations sont mélangées ; les productions rédigées utilisent des grilles d’auto-évaluation critériées.
- Ajout d’un examen blanc Sciences de 30 questions en deux blocs de 100 et 50 minutes, séparés par une pause, inspiré de l’organisation des épreuves officielles récentes.
- Priorisation pédagogique fondée sur les guides de correction 2023–2026 (2026 ×5, 2025 ×4, 2024 ×3, 2023 ×2). Les domaines environnement et histoire restent couverts même sans part autonome dans les tableaux de points récents.
- Voir `AUDIT_PEDAGOGIQUE_SCIENCES.md` pour les sources, la couverture et les limites.
- Aucun changement de schéma Supabase, aucune migration et aucune remise à zéro de progression.

## V10.16.0 — Français : variété des questions et correction IA facultative

- 9 activités originales supplémentaires : associations, mises en ordre, réponses courtes et productions longues.
- La banque française compte désormais 208 activités réparties dans 8 chapitres.
- Ajout de deux sujets de rédaction (argumentation et récit) avec critères détaillés.
- Correction IA facultative via une fonction Supabase Edge sécurisée, pour les exercices de rédaction et les productions du bilan d’examen.
- Confirmation explicite avant transmission du texte ; clé API conservée côté serveur ; retour structuré par critères et score indicatif.
- Aucun changement de schéma Supabase, aucune migration, aucune suppression de données.

## V10.15.0 — Consolidation pédagogique du français

- Passage de 5 à 8 chapitres français et enrichissement à 199 exercices originaux.
- Ajout de compétences de compréhension à l’écoute, d’analyse de l’organisation et de la cohérence, et de lexique/vocabulaire.
- Théorie alignée sur les Socles de compétences – niveau III, avec des exemples, méthodes et erreurs à éviter.
- Ajout de réponses courtes et de productions écrites à barème critérié.
- Ajout d’un examen blanc français de 40 questions en deux blocs de 100 minutes, avec pause. Les contenus d’écoute utilisent un script à faire lire à voix haute ; aucune piste audio native n’est fournie.
- Priorité de sélection modérée aux contenus récents 2025–2026 et aux Socles ; les références explicitement anciennes 2022–2023 sont moins pondérées.
- Aucun changement Supabase/SQL, aucune migration et aucune suppression de progression.
- README, CHANGELOG, VERSION, pied de page, manifeste et cache service worker synchronisés.

# Changelog

## V10.14.0 — Audit approfondi et fidélité des examens blancs de mathématiques

- Le format long de 41 questions reprend l’organisation officielle 2026 : livret 1 (questions 1–5, 15 min maximum, sans calculatrice), livret 2 (questions 6–21, 85 min, calculatrice autorisée) et livret 3 (questions 22–41, 100 min, calculatrice autorisée).
- Les cinq questions du premier livret sont sélectionnées exclusivement parmi les items du domaine « Nombres » ; les 36 autres questions couvrent les neuf chapitres.
- Ajout des chronomètres propres à chaque bloc et d’une pause entre les livrets 2 et 3 ; la pause ne consomme pas le temps de passation.
- Les règles de calculatrice sont affectées explicitement à chaque question du format long et conservées dans le détail du résultat.
- Simulation de 1 000 examens : 41 questions uniques, couverture des neuf chapitres dans 100 % des examens, répartition vérifiée des formats et des difficultés.
- Simulation de 200 séries de cinq examens successifs : aucune répétition d’identifiant entre deux examens consécutifs grâce à l’exclusion des deux examens précédents.
- Correction du moteur de réponses textuelles : la réponse de référence et les variantes acceptées sont toutes reconnues ; normalisation du signe de multiplication et des exposants usuels.
- Remplacement d’un doublon exact dans le chapitre Algèbre par une équation distincte ; contrôle des 255 réponses, explications, points et barèmes critériés.
- Les 22 questions rédigées disposent d’un barème dont la somme correspond au nombre de points annoncé. La notation reste une auto-évaluation guidée, et non une correction automatique du raisonnement libre.
- Aucun changement Supabase/SQL, aucune migration et aucune suppression de données. VERSION, README, CHANGELOG, pied de page, manifeste et cache service worker synchronisés.

## V10.13.0 — Durée officielle du format long et audit de cohérence

- Correction du chronométrage de l'examen blanc de mathématiques en format long : 200 minutes effectives au lieu de 82 minutes.
- La durée de 200 minutes correspond à l'épreuve CE1D 2026 : blocs de 15, 85 et 100 minutes, avec pause entre les deux derniers.
- Le format long reste une sélection pédagogique aléatoire de 41 activités issues de la banque ; il ne prétend pas reproduire l'ordre, les livrets, les sous-questions ni le barème officiel de 130 points.
- L'étiquette du format long affiche désormais sa durée ; le bilan conserve le total réel des points des questions sélectionnées.
- Correction de la documentation : README et CHANGELOG sont alignés sur la version réellement livrée.
- Aucun changement Supabase/SQL, aucune migration et aucune suppression de données.


## V10.11.0 — Stabilisation des examens blancs de mathématiques

- Audit de la représentation des neuf chapitres, des formats, des niveaux et des questions multi-étapes.
- Normalisation des types à partir de la taxonomie ; correction du rendu des QCM sans champ `type` et des questions de justification.
- Équilibrage des formats et des niveaux selon la disponibilité réelle des questions.
- Historique des questions des cinq derniers examens et exclusion prioritaire des deux examens précédents.
- Enregistrement des identifiants et types réels dans les résultats d'examen.
- Barèmes critériés maintenus pour les réponses rédigées ; aucune modification de schéma Supabase.


## V10.10.0 — Audit et fiabilisation de la banque mathématique

- Audit des 255 questions réellement présentes dans les neuf modules de mathématiques.
- Identifiants taxonomiques dupliqués corrigés ; thèmes manquants complétés pour 13 questions.
- Répartition des formats et effectifs recalculés depuis les données de l'application.
- Documentation pédagogique dédoublonnée et chiffres obsolètes remplacés.
- Aucun changement Supabase, aucune migration et aucune suppression de données.

## V10.9.0 — Géométrie interactive et statistiques

- Ajout de 3 exercices de construction sur repère : rectangle, symétrie axiale par rapport à l’axe des ordonnées et triangle avec calcul de longueurs.
- Ajout de 3 exercices statistiques à compléter : effectifs et moyenne pondérée, effectif manquant et pourcentages, minimum/maximum/étendue/moyenne.
- Les exercices utilisent les composants existants de placement de points et de tableaux à compléter ; aucun nouveau mécanisme de réponse n’est introduit.
- Taxonomie complétée : thèmes, niveau, priorité CE1D, type d’exercice et compétence.
- README, audit, pied de page, VERSION.txt, CHANGELOG, manifeste et cache service worker alignés sur 10.9.0.
- Aucun changement Supabase et aucune suppression de données.

## V10.8.0 — Problèmes multi-étapes et barèmes critériés

- Ajout de 9 problèmes originaux à plusieurs étapes, un par module de mathématiques, avec contextualisation, raisonnement explicite et correction détaillée.
- Chaque nouveau problème comporte un barème critérié avec points partiels ; les critères couvrent les étapes de calcul, la justification, les unités et la conclusion selon la tâche.
- Les nouveaux exercices sont classés par matière, domaine, thèmes, niveau, priorité CE1D, type « Réponse rédigée avec barème » et compétence afin de rester compatibles avec les filtres futurs.
- Les examens équilibrés peuvent désormais intégrer davantage de réponses rédigées grâce à l’enrichissement de ce format dans les neuf modules.
- Correction de l’intitulé du type d’exercice « Réponse rédigée avec barème » dans les étiquettes.
- Pied de page, VERSION.txt, README.md, CHANGELOG.md, manifeste et cache du service worker alignés sur 10.8.0.
- Aucun changement de schéma Supabase et aucune suppression de données.

## V10.7.0 — Examens équilibrés et sessions courtes

- Les évaluations de mathématiques proposent trois formats : Express (8 questions), Standard (12) et Complète (18), avec une durée adaptée.
- Les sélections d’examen sont désormais aléatoires à chaque lancement, sans doublon dans une même session, avec une couverture des chapitres aussi équilibrée que possible.
- La sélection cherche à diversifier les types de questions disponibles (QCM, numérique, réponses construites/rédigées, tableaux, choix multiples et constructions).
- Les entraînements de chapitre proposent 5, 10, 15 questions ou le chapitre complet.
- Les questions sont mélangées et réparties pour éviter de retrouver toujours les mêmes en premier.
- La progression d’une session d’exercice est sauvegardée après chaque réponse ; une session interrompue peut être reprise au même endroit.
- Le titre des leçons est simplifié : le nom pédagogique devient le titre principal ; le code du module et le numéro de leçon passent en repère secondaire.
- Pied de page, VERSION.txt, README.md, CHANGELOG.md, manifeste et cache du service worker alignés sur 10.7.0.
- Aucune modification Supabase et aucune suppression de données.


- Refonte de la sélection des questions d’examen : couverture des chapitres, alternance des formats disponibles et limitation des répétitions de QCM lorsque la banque propose d’autres modalités.
- Les examens de mathématiques intègrent désormais plus systématiquement les réponses numériques, réponses construites, tableaux, choix multiples et constructions géométriques présents dans la banque.
- Les examens blancs complets sélectionnent deux questions par chapitre en privilégiant la diversité des types d’exercice disponibles.
- Intégration du barème critérié dans les examens pour les réponses rédigées : auto-évaluation guidée et attribution de points partiels, avec détail dans le corrigé final.
- Enregistrement des types d’exercices dans l’historique pour alimenter les statistiques futures.
- Nouveau tableau de bord visuel : couverture réelle par matière, temps de travail par matière, diversité des formats travaillés et repères de régularité. Les anciennes tentatives sans détail de type restent prises en compte lorsqu’une question peut être identifiée.
- Pied de page, VERSION.txt, README.md, CHANGELOG.md, manifeste et cache du service worker alignés sur la version 10.6.0.
- Aucun changement de schéma Supabase et aucune suppression de données.

## V10.5.4 — Correctif des collections de matières et du profil élève

- Correction de l’origine de l’erreur `reduce` pendant la connexion élève : l’objet `taxonomy` était parcouru comme s’il s’agissait d’une matière et ne possède pas de collection `chapters`.
- Introduction d’une liste explicite des quatre matières réelles (français, mathématiques, sciences et néerlandais) pour les statistiques, les badges, les examens et les bilans.
- Normalisation défensive des données de progression et d’usage chargées depuis le stockage local ou Supabase : `attempts`, `chapters`, `examHistory` et `sessions` disposent toujours de structures compatibles.
- Aucun changement de schéma SQL, aucune modification requise dans Supabase et aucune suppression de données.

## V10.5.3 — Correctif synchronisation et vues élève

- Les appels concurrents à la synchronisation partagent désormais la même promesse ; une connexion élève attend la fin du chargement du profil au lieu de recevoir un retour prématuré.
- Réactualisation des matières, réussites, progrès et examens à chaque ouverture de ces vues, notamment après sélection d'un profil enfant depuis l'espace parent.
- Aucun changement Supabase/SQL et aucune suppression de données.
- Mise à jour de VERSION.txt, README.md, CHANGELOG.md, du manifeste et du cache applicatif.

# Changelog

## V10.9.0 — Géométrie interactive et statistiques

- Ajout de 3 exercices de construction sur repère : rectangle, symétrie axiale par rapport à l’axe des ordonnées et triangle avec calcul de longueurs.
- Ajout de 3 exercices statistiques à compléter : effectifs et moyenne pondérée, effectif manquant et pourcentages, minimum/maximum/étendue/moyenne.
- Les exercices utilisent les composants existants de placement de points et de tableaux à compléter ; aucun nouveau mécanisme de réponse n’est introduit.
- Taxonomie complétée : thèmes, niveau, priorité CE1D, type d’exercice et compétence.
- README, audit, pied de page, VERSION.txt, CHANGELOG, manifeste et cache service worker alignés sur 10.9.0.
- Aucun changement Supabase et aucune suppression de données.

## V10.8.0 — Problèmes multi-étapes et barèmes critériés

- Ajout de 9 problèmes originaux à plusieurs étapes, un par module de mathématiques, avec contextualisation, raisonnement explicite et correction détaillée.
- Chaque nouveau problème comporte un barème critérié avec points partiels ; les critères couvrent les étapes de calcul, la justification, les unités et la conclusion selon la tâche.
- Les nouveaux exercices sont classés par matière, domaine, thèmes, niveau, priorité CE1D, type « Réponse rédigée avec barème » et compétence afin de rester compatibles avec les filtres futurs.
- Les examens équilibrés peuvent désormais intégrer davantage de réponses rédigées grâce à l’enrichissement de ce format dans les neuf modules.
- Correction de l’intitulé du type d’exercice « Réponse rédigée avec barème » dans les étiquettes.
- Pied de page, VERSION.txt, README.md, CHANGELOG.md, manifeste et cache du service worker alignés sur 10.8.0.
- Aucun changement de schéma Supabase et aucune suppression de données.

## V10.5.0 — Problèmes multi-étapes et barèmes partiels

- 12 problèmes originaux à réponse rédigée répartis dans les chapitres de mathématiques.
- Corrigés détaillés, étapes de calcul et vérifications explicites.
- Auto-évaluation critériée permettant d’attribuer les points partiels.
- Score partiel comptabilisé dans le résultat de l’entraînement.
- Archive de déploiement sans script de génération Python.

## 10.4.0 — 5 décembre 2026

- Renforcement du chapitre Solides : 10 exercices supplémentaires, soit 32 questions.
- Ajout de schémas SVG pour les vues orthogonales et l’analyse de patrons de cube.
- Travail sur les éléments des prismes et pyramides, la perspective cavalière et les patrons de cylindre.
- Ajout de conversions dm³/L et d’un problème contextualisé d’aquarium en plusieurs étapes.
- Théorie complétée : vues orthogonales, perspective cavalière et démarche de résolution de volume.
- Audit des compétences et décompte des exercices mis à jour.

## Version 10.2.0 — Graphiques et traitement de données

- Ajout de 8 exercices sur la lecture de diagrammes, l'interprétation de conclusions, les moyennes, l'étendue, le passage des fréquences aux effectifs et la construction d'un graphique en ligne.
- Ajout de deux diagrammes SVG intégrés aux questions.
- Utilisation de l'outil de construction sur repère déjà disponible pour placer les points d'un graphique.
- Enrichissement de la leçon de statistiques : lecture des axes, échelle, unités, construction et justification d'une conclusion.
- Actualisation de l'audit de couverture et des métadonnées Socles.
- Mise à jour de VERSION.txt, README.md, CHANGELOG.md, du manifeste et du cache applicatif.

## Version 10.1.0 — Audit de couverture et renforcement des compétences

- Audit initial de la banque à partir des Socles de compétences (pages 22 à 29) et des épreuves CE1D 2022–2026.
- Ajout de 17 questions ciblant notamment la décomposition en facteurs premiers, les priorités opératoires avec justification, les équations, la modélisation littérale, les transformations, les propriétés des diagonales, les volumes, les patrons, la proportionnalité, les pourcentages, les fractions, les fréquences, les moyennes et les probabilités.
- Renforcement des réponses numériques, rédigées, des justifications et des tableaux à compléter.
- Ajout d'un audit de couverture structuré dans les données mathématiques, avec constats et priorités de développement.
- Les constats de couverture ne prétendent pas établir la fréquence statistique des compétences dans les examens : ils identifient les modalités et thèmes à renforcer dans la banque existante.
- Mise à jour des fichiers de version et de documentation.

## Version 10.0.0 — Référentiel Socles de compétences

- Intégration du Socle de compétences en mathématiques fourni (références 2.1 à 2.4 et 3.1 à 3.4, pages 23 à 29 du document).
- Chaque chapitre de mathématiques est désormais associé à son domaine, aux références du Socle et à une liste de compétences ciblées.
- Chaque question reçoit des métadonnées structurées : domaine du Socle, références, compétences associées et démarches transversales mobilisées.
- Ajout des quatre compétences transversales : analyser et comprendre ; résoudre, raisonner et argumenter ; appliquer et généraliser ; structurer et synthétiser.
- Les métadonnées sont prévues pour alimenter ultérieurement les filtres par domaine, compétence, démarche, type d'exercice et priorité CE1D.
- Les priorités CE1D restent distinctes de la certification du Socle : elles sont estimées à partir des épreuves 2022–2026 et ne constituent pas une garantie de présence à l'examen.
- Banque mathématique conservée ; aucune question existante supprimée.
- Mise à jour de VERSION.txt, README.md, CHANGELOG.md, du manifeste et du cache applicatif.

## Version 9.9.0 — Figures et lignes remarquables

- Atelier géométrique étendu avec construction interactive de triangles et quadrilatères.
- Ajout de la médiane d'un triangle, construite depuis un sommet vers le milieu du côté opposé.
- Ajout de la hauteur issue d'un sommet, perpendiculaire à la droite support du côté opposé.
- Ajout de la bissectrice d'un angle, construite à partir du sommet et de deux points définissant ses côtés.
- Les outils conservent les fonctions d'annulation et de remise à zéro.
- Banque de mathématiques maintenue à 182 questions.
- Mise à jour des fichiers de version, de la documentation et du cache applicatif.

## Version 9.8.0 — Atelier de géométrie interactif

- Ajout d'un atelier manipulable dans la leçon de géométrie plane.
- Outil règle : tracer un segment en choisissant deux points.
- Outil compas : construire un cercle à partir de son centre et d'un point définissant le rayon.
- Outil médiatrice : afficher la médiatrice d'un segment, passant par son milieu et perpendiculaire au segment.
- Outil rapporteur : construire deux demi-droites et mesurer l'angle formé.
- Commandes pour annuler le dernier point et recommencer une construction.
- Explications contextualisées après chaque construction.
- Banque de mathématiques maintenue à 182 questions ; aucun exercice existant n'a été supprimé.
- Mise à jour du numéro de version, du manifeste et du cache applicatif.

## Version 9.7.0 — Géométrie, justifications et données

- Banque mathématique portée de 172 à 182 questions (+10 exercices originaux).
- Construction géométrique sur repère enrichie : tracé visible et fermeture automatique des figures construites point par point.
- Ajout de constructions de parallélogramme et de losange, avec repérage des sommets et validation automatique des coordonnées.
- Ajout de questions de vocabulaire et de raisonnement sur la médiatrice, la bissectrice, les angles d'un triangle et les propriétés du parallélogramme.
- Ajout d'exercices contextualisés sur le volume du cylindre, l'effet d'un changement de hauteur et les fréquences statistiques.
- Exercices créés à partir des formats repérés dans les épreuves officielles CE1D 2022–2026 ; les constructions interactives sur repère constituent un entraînement numérique et ne remplacent pas le tracé instrumental au compas, à la règle ou au rapporteur.
- Mise à jour des métadonnées de version et du cache applicatif.

## Version 9.6.0 — Enrichissement de la banque d'exercices de mathématiques

- Banque mathématique portée de 141 à 182 questions (+41 exercices originaux), répartis sur les neuf modules.
- Ajout de formats variés inspirés des épreuves officielles CE1D 2022–2026 : calculs avec étapes expliquées, réponses numériques, justifications courtes, tableaux à compléter, lecture de graphiques, problèmes contextualisés et QCM de raisonnement.
- Ajout d'une construction interactive sur repère : placement successif de points, avec correction automatique dans les entraînements et les examens blancs.
- Répartition des nouvelles activités sur les neuf modules de mathématiques ; difficulté graduée (découverte, application, approfondissement) et rattachement aux compétences et à la taxonomie existante.
- Corrections pédagogiques détaillées : démarche attendue, explication, indice et piste de remédiation.
- Les exercices sont des créations d'entraînement inspirées des formats et compétences observés dans les sujets officiels 2022–2026 ; ils ne sont pas présentés comme des questions officielles reproduites.
- Mise à jour des métadonnées de version et du cache applicatif.

## Version 9.5.0 — Taxonomie et étiquettes filtrables

- Mise en place d'un référentiel de taxonomie versionné (`DATA.taxonomy`) avec huit dimensions : matière, domaine, thème, niveau, priorité CE1D, type d'exercice, type de théorie et étape pédagogique.
- Ajout de métadonnées structurées sur les 24 chapitres, les 366 questions et les sections détaillées de théorie.
- Classification des exercices par compétence, thèmes, difficulté et format de réponse (QCM, numérique, réponse construite, choix multiples, tableau, etc.).
- Classification des contenus théoriques par nature pédagogique : notion/vocabulaire, explication, règle/propriété, méthode, exemple guidé, erreur fréquente et élément à mémoriser.
- Ajout de pastilles colorées sur les cartes de chapitres, les bandeaux de leçon, les sections de théorie et les questions.
- Chaque pastille porte `data-filter-dimension` et `data-filter-value` : les futurs filtres pourront exploiter directement ces identifiants stables, sans analyser les libellés affichés.
- Les priorités CE1D restent renseignées pour les modules mathématiques selon la classification existante ; les autres matières portent la valeur `unrated` plutôt qu'une priorité inventée.
- Aucun filtre interactif n'est activé dans cette version : le modèle de données et les marqueurs d'interface sont préparés pour leur ajout ultérieur.

## Version 9.4.0 — Refonte des tuiles et théorie enrichie
- Correction du conteneur de domaines qui héritait à tort de la grille de cartes `chapter-grid`, cause du chevauchement visible sur la page Matières.
- Grille de modules stabilisée avec colonnes `minmax(0,1fr)`, largeur maximale, retours à la ligne et adaptation mobile.
- Nouvelle bannière de leçon inspirée de la référence fournie : code du module, numéro, titre, pastilles thématiques colorées et priorité CE1D.
- Développement pédagogique des neuf chapitres : explications structurées, exemples guidés, pièges fréquents, méthodes et mini-questions interactives avec feedback.
- Contenus enrichis inclus dans les fiches imprimables.
- Questions conservées à l'identique (141 au total) pour isoler et valider cette évolution de l'interface et de la théorie.
- Version, README et cache service worker synchronisés.

## Version 9.3.0 — Mathématiques : tableaux interactifs
- Ajout de six exercices à tableau multi-cellules dans MATH-04, MATH-06 et MATH-08.
- Correction automatique des cellules numériques avec tolérance décimale.
- Ajout de schémas SVG pour les coordonnées et la lecture d'un diagramme statistique.
- Prise en charge du nouveau format dans les entraînements et les examens chronométrés.
- Mise à jour de VERSION.txt, README.md et du cache du service worker.


## Version 9.2.0 — Mathématiques : formats de réponse variés
- Ajout de 18 activités originales dans les 9 modules de mathématiques : sélection multiple et réponse construite.
- Le moteur corrige désormais les réponses QCM, numériques, textuelles normalisées et les sélections multiples, dans les entraînements et les examens chronométrés.
- Les fiches imprimables présentent les nouvelles questions avec des cases à cocher ou des espaces de réponse.
- Conservation de la structure V9.1.0, des priorités CE1D et des fonctionnalités des autres matières.
# Journal des modifications

## V10.12.0 — Format long et consigne calculatrice

- Ajout d’un examen mathématique long de 41 questions, en plus des formats courts existants.
- Affichage du total de points calculé depuis les barèmes réels des questions sélectionnées ; aucun gonflement artificiel pour afficher 130 points.
- Étiquette « Calculatrice autorisée » sur l’exercice de pourcentages successifs concerné.
- Vérification de l’organisation CE1D 2026 à partir des livrets fournis : 14 + 54 + 62 = 130 points ; calculatrice interdite au Livret 1 et autorisée aux livrets 2 et 3.
- Version, pied de page, manifeste et cache applicatif synchronisés. Aucun changement Supabase ni suppression de données.

## V8.3.3
- Extension de la collection de 16 à 40 badges.
- Ajout de badges liés à la progression, la régularité, la maîtrise des matières, les résultats et les examens blancs.
- Les conditions sont calculées à partir des données de progression existantes ; aucune migration Supabase n'est nécessaire.

V8.3.2
- Ajout d'une sous-navigation dans « Groupes & défis » : « Mes groupes » et « Messages ».
- Affichage d'un compteur de messages non lus, global et par groupe.
- Détection des nouveaux messages par actualisation automatique toutes les 30 secondes lorsque l'application est visible.
- Les messages d'un groupe sont marqués comme lus lorsque l'élève ouvre le groupe ou actualise la conversation.
- Les repères de lecture sont stockés localement sur l'appareil et par profil élève ; aucun changement SQL n'est requis.

# Changelog

## V10.9.0 — Géométrie interactive et statistiques

- Ajout de 3 exercices de construction sur repère : rectangle, symétrie axiale par rapport à l’axe des ordonnées et triangle avec calcul de longueurs.
- Ajout de 3 exercices statistiques à compléter : effectifs et moyenne pondérée, effectif manquant et pourcentages, minimum/maximum/étendue/moyenne.
- Les exercices utilisent les composants existants de placement de points et de tableaux à compléter ; aucun nouveau mécanisme de réponse n’est introduit.
- Taxonomie complétée : thèmes, niveau, priorité CE1D, type d’exercice et compétence.
- README, audit, pied de page, VERSION.txt, CHANGELOG, manifeste et cache service worker alignés sur 10.9.0.
- Aucun changement Supabase et aucune suppression de données.

## V10.8.0 — Problèmes multi-étapes et barèmes critériés

- Ajout de 9 problèmes originaux à plusieurs étapes, un par module de mathématiques, avec contextualisation, raisonnement explicite et correction détaillée.
- Chaque nouveau problème comporte un barème critérié avec points partiels ; les critères couvrent les étapes de calcul, la justification, les unités et la conclusion selon la tâche.
- Les nouveaux exercices sont classés par matière, domaine, thèmes, niveau, priorité CE1D, type « Réponse rédigée avec barème » et compétence afin de rester compatibles avec les filtres futurs.
- Les examens équilibrés peuvent désormais intégrer davantage de réponses rédigées grâce à l’enrichissement de ce format dans les neuf modules.
- Correction de l’intitulé du type d’exercice « Réponse rédigée avec barème » dans les étiquettes.
- Pied de page, VERSION.txt, README.md, CHANGELOG.md, manifeste et cache du service worker alignés sur 10.8.0.
- Aucun changement de schéma Supabase et aucune suppression de données.

## V8.3.1
- Refonte de la page « Mes réussites » : badges plus grands, organisés par catégories et mieux répartis sur la page.
- Affichage des badges déjà obtenus et des badges encore à débloquer, avec explication de chaque condition.
- Ajout de nouveaux objectifs : régularité, moyenne, exploration des matières, chapitres maîtrisés et examens blancs.
- Suppression des raccourcis « Mon entraînement personnalisé » et « Fiches théorie en PDF » de la page des réussites.

# Journal des versions — Cap CE1D 2027

## V8.3.0 — 4 décembre 2026

- Réorganisation de l’espace parent avec un menu dédié : vue d’ensemble, résultats et compétences, historiques, référentiel/calendrier, paramètres et sauvegarde.
- Présentation des profils élèves revue en lignes/cartes responsive : code, avatar et actions ne se chevauchent plus ; accès direct à la réinitialisation du PIN conservé.
- Correction du référentiel : seuil de réussite affiché en **gras à 60 %**.
- Calendrier CE1D 2027 complété : langues modernes écrit le 18 juin, oral du 18 au 24 juin, mathématiques le 21 juin, français le 22 juin et sciences le 23 juin.
- Conservation de la navigation parent/enfant et des corrections multi-profils de V8.2.0.


## V8.2.0 — 4 décembre 2026

- Correction du rafraîchissement du tableau de bord parent lors du changement d’élève : statistiques, résultats par matière, compétences et historiques sont recalculés à partir du profil actif.
- Ajout de l’action « Réinitialiser le PIN » pour chaque accès élève activé. Le parent définit un nouveau PIN ; seul son hash est conservé côté serveur via la fonction `student-access`.
- Clarification de la navigation : « Vers l’espace enfant » depuis l’espace parent et « Retour à l’espace parent » depuis le profil élève consulté par un parent.
- Ajout d’une vue de profil en lecture seule lorsque le parent consulte l’espace élève.
- Ajout d’une synthèse de résultats officiels agrégés pour 2023 et 2024, avec les limites des données affichées et un lien vers les archives officielles.
- Ajout d’un récapitulatif des objectifs/chapitres de révision par matière, basé sur les contenus déjà présents dans l’application.
- Ajout du calendrier CE1D 2027 avec les dates officiellement confirmées à ce jour : mathématiques le 21 juin et français le 22 juin. Les autres dates restent explicitement à confirmer.
- Mise à jour du cache du service worker pour forcer le chargement de la nouvelle version.

## V8.1.1 — 4 décembre 2026

- Messagerie de groupe réellement intégrée.
- Réactions, signalements, blocage individuel et modération parentale/du responsable.

## V8.1.0 — 4 décembre 2026

- Communication encadrée dans les groupes privés.
- Modération, signalement et contrôle parental des fonctionnalités sociales.

## V9.0.0 — Refonte pédagogique Mathématiques (première livraison)

- Remplacement du contenu mathématique existant par 9 modules structurés : nombres, calcul numérique, calcul littéral, géométrie plane, solides, grandeurs/proportionnalité, fractions, statistiques et probabilités.
- Cours théoriques enrichis, méthodes, propriétés, formules et erreurs à surveiller.
- 108 questions originales de type CE1D avec réponses, explications, niveaux de difficulté, compétences, indices et remédiation.
- Évaluation mathématique équilibrée sur les 9 chapitres (18 questions, 35 minutes).
- Examen blanc complet ajusté à 48 questions sur les 4 matières (100 minutes), deux questions par chapitre.
- Conservation des identifiants historiques des cinq anciens chapitres mathématiques : nombres, fractions, proportion, géométrie et données. Le chapitre proportionnalité est remplacé par le chapitre plus large grandeurs, mesures et proportionnalité, en conservant l’identifiant historique `proportion` pour préserver les progressions.
- Aucune modification du schéma Supabase ni de la configuration du projet.

## 9.1.0 – Refonte pédagogique et interface Mathématiques
- Refonte visuelle des parcours matières : domaines mieux hiérarchisés, cartes structurées et états de progression visibles.
- Ajout d’étiquettes de priorité CE1D à la théorie et aux questions de mathématiques, avec légende et avertissement sur leur caractère estimatif.
- Ajout d’exercices à réponse numérique libre dans les neuf modules de mathématiques, avec correction et tolérance de saisie.
- Compatibilité des réponses numériques avec les évaluations chronométrées et les examens blancs.

## 10.3.0 — 5 décembre 2026
- Ajout de 10 exercices de géométrie variés, dont deux constructions sur repère avec contraintes explicites.
- Renforcement du raisonnement sur les triangles, les quadrilatères, les diagonales et Pythagore.
- Audit de couverture et répartition des types d’exercices recalculés.


## V10.5.1 — Correctif connexion et démarrage (05/12/2026)
- Suppression d’un fragment de données dupliqué et invalide placé après l’objet DATA, qui interrompait l’exécution du script principal.
- Rétablissement de l’affichage de la carte de connexion élève sur l’écran d’accueil.
- Raccordement explicite des deux boutons d’accès parent à l’ouverture de la connexion parentale.
- Pied de page synchronisé sur la version 10.5.1.
- Incrément du cache du service worker pour forcer le renouvellement des fichiers.


## V10.5.2 — Correctif initialisation et authentification (05/12/2026)

- Corrige une référence anticipée à `openParentGate` dans le script principal, qui interrompait l'initialisation avant la fin des branchements d'événements.
- Raccorde le bouton d'accès parent après la déclaration de la fonction de portail.
- La connexion élève transmet désormais les erreurs réelles de synchronisation au message de statut au lieu de les masquer derrière une erreur générique.
- Version du pied de page, manifeste et cache service worker synchronisés sur 10.5.2.
