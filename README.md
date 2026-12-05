# V10.47.0 — Suppression de la tuile Sciences en double

- L’écran des examens construisait deux cartes Sciences : une ancienne tuile générique (15 questions · 30 minutes) et la nouvelle carte de choix des formats (15 ou 30 questions).
- La génération générique exclut désormais Sciences ; une seule carte Sciences dédiée est affichée, avec ses deux formats.
- Les autres matières et la carte de l’examen complet CE1D restent inchangées. Aucun contenu pédagogique, score ou progression modifié.
- Aucun changement Supabase, aucune migration et aucune réinitialisation des données.

# V10.46.0 — Relecture grammaire, conjugaison et orthographe

- `conjugaison-q005` : la consigne « Hier, nous … au musée » ne précisait pas le genre du groupe sujet. Comme le choix attendu était « sommes allés », la question précise désormais qu’il s’agit d’un groupe de garçons ; l’explication rappelle l’accord du participe passé avec le sujet lorsque l’auxiliaire est être.
- Relecture ciblée des 23 questions de grammaire, 23 de conjugaison et 23 d’orthographe : les autres réponses et explications examinées ne présentaient pas d’erreur certaine nécessitant une modification. Les points dépendant du contexte grammatical ou d’une formulation à discuter sont consignés dans le rapport.
- Aucun changement des points, des tentatives, des progressions ou du schéma Supabase.

# V10.45.0 — Relecture de la compréhension à l’écoute

- `fr-ecoute-q026-2` : reformulation de la question « Comment les échanges sont-ils suivis ? », qui présupposait un suivi alors que le script précise qu’aucun emprunt n’est enregistré. La question demande maintenant ce que le message indique au sujet de l’enregistrement des emprunts. Le corrigé (réponse : aucun emprunt n’est enregistré) et les choix restent cohérents.
- Relecture ciblée des scripts d’écoute associés aux séries examinées : les réponses contrôlées correspondent aux informations des scripts. Les autres points à valider sont consignés dans le rapport d’audit.
- Aucun changement des points, des tentatives, des progressions ou du schéma Supabase.

# Cap CE1D 2027 — Version 10.47.0

## V10.44.0 — Relecture pédagogique ciblée du français

- Correction de l’explication de `fr-orthographe-q020` : « malheureusement » est formé sur le féminin « malheureuse » auquel s’ajoute `-ment`.
- Relecture ciblée des 8 chapitres de français et contrôle des barèmes des productions écrites.
- Les points discutables, notamment la distinction entre témoignage et fait observé dans `lecture-q009`, sont consignés dans `AUDIT_PEDAGOGIQUE_FRANCAIS_V10.44.0.md` plutôt que modifiés sans certitude.


## V10.43.0 — Harmonisation graphique de l’écran des examens blancs

- Alignement des cartes d’examens : contenu ancré en haut, espacements et hauteurs harmonisés, marges de grille cohérentes.
- La carte Sciences reprend la même présentation que les autres matières et propose clairement l’entraînement de 15 questions ainsi que le format long de 30 questions.
- La carte « Examen blanc complet CE1D » affiche désormais un appel à l’action visible.
- Les libellés des boutons peuvent revenir à la ligne proprement sans déformer les cartes. Aucun contenu de progression ni schéma Supabase modifié.


## V10.42.0 — Correctif bloquant : rétablissement de l’accès aux mathématiques

- Correction de `priorityForChapter()` : le parcours mathématique appelait une fonction inexistante (`mathPriority`) alors que la table des priorités est déclarée sous le nom `MATH_PRIORITY`.
- La fonction utilise désormais directement `MATH_PRIORITY[chapterId]`, avec une priorité de repli explicite pour tout chapitre non répertorié.
- Le correctif rétablit l’ouverture des mathématiques et le fonctionnement des filtres/du tri par priorité, qui appellent tous cette fonction.
- Aucun contenu, exercice, corrigé, résultat ou historique élève n’est modifié. Aucun changement Supabase, aucune migration et aucune réinitialisation.
- Ajout du rapport `CORRECTIF_ACCES_MATHEMATIQUES_V10.42.0.md`.

L’application reste en environnement de test.


## V10.41.0 — Corrections ciblées en algèbre, géométrie et problèmes

- Algèbre (`algebre-q011`) : reformulation d’une consigne ambiguë afin de distinguer clairement le double d’un nombre diminué de 5 de l’expression du double de la différence.
- Géométrie (`geometrie-q018`) : correction du corrigé ; les coordonnées donnent un angle droit en A, et non en B.
- Problème multi-étapes (`math-calcul-multi-001`) : clarification de la question, qui demandait une somme « restant à payer » alors que le calcul déterminait le solde positif après paiement.
- Ajout du rapport `AUDIT_MATHEMATIQUES_ALGEBRE_GEOMETRIE_PROBLEMES_V10.41.0.md`. Aucun changement des points, des tentatives, de la progression ou du schéma Supabase.


## V10.40.0 — Relecture des fractions, probabilités et statistiques

- Fractions (`fractions-q008`) : suppression d’une deuxième proposition équivalente à la bonne réponse dans un QCM. La réponse 2/3 reste la seule réponse attendue.
- Probabilités (`probabilites-q014`) : ajout de la troisième réponse correcte. Sur un dé équilibré, obtenir un nombre inférieur à 4 correspond aussi à 3 issues sur 6, donc à une probabilité de 1/2.
- Contrôle ciblé des exercices de fractions, proportionnalité, pourcentages, statistiques et probabilités ; les calculs vérifiés et les limites de cette passe sont détaillés dans le rapport d’audit.
- Aucun changement des points, des tentatives, de la progression ou du schéma Supabase ; aucune migration ni réinitialisation.

L’application reste en environnement de test.


## V10.39.0 — Clarification des consignes et barèmes en mathématiques

- Géométrie (`geometrie-q031`) : reformulation de la question sur les diagonales du losange. La propriété est désormais demandée dans le cadre d’un parallélogramme, ce qui évite de demander une propriété « supplémentaire » après avoir déjà donné que les quatre côtés sont égaux.
- Construction (`math-geo-construct-003`) : retrait de la demande de calcul de longueurs et de conclusion sur le caractère isocèle, car l’interface de réponse ne permet que de placer les trois points. Le calcul des distances reste expliqué dans le corrigé comme approfondissement, mais n’est plus présenté comme une tâche à remettre.
- Problème (`calcul-q022-v2`) : la consigne et la réponse attendue précisent maintenant les 25 élèves par groupe et les 2 élèves restants après la division euclidienne.
- Ajout du rapport `AUDIT_MATHEMATIQUES_GEOMETRIE_PROBLEMES_V10.39.0.md`.
- Historique cumulatif conservé ; aucun changement Supabase, aucune migration et aucune réinitialisation des progressions.

L’application reste en environnement de test.

## V10.38.0 — Relecture des corrigés de mathématiques

- Correction du corrigé de `nombres-q018` : la bonne réponse est 4 128 (4 + 1 + 2 + 8 = 15), et non 4 126.
- Relecture ciblée des réponses et explications mathématiques ; le rapport distingue l’erreur certaine corrigée des points qui nécessitent encore une validation enseignante.
- Nettoyage des doublons d’entrées récentes dans le CHANGELOG, sans suppression de l’historique antérieur.
- Aucun changement des énoncés, barèmes, progressions ou du schéma Supabase, hormis le corrigé explicitement signalé.

L’application reste en environnement de test.

## V10.37.0 — Restauration de l’historique et audit ciblé des mathématiques

- Restauration de l’historique complet du README et du CHANGELOG à partir de la dernière documentation cumulative complète, puis ajout des versions 10.34.0 à 10.37.0.
- Correction de quatre étiquettes taxonomiques mathématiques : des réponses courtes automatiquement corrigées étaient classées à tort comme productions rédigées.
- Contrôle structurel des 255 questions de mathématiques : identifiants uniques, énoncés, explications, barèmes et index de réponses.
- Ajout du rapport `AUDIT_PEDAGOGIQUE_MATHEMATIQUES_V10.37.0.md`, qui distingue les contrôles automatisés des validations pédagogiques humaines.
- Aucun changement Supabase, aucune migration et aucune réinitialisation des progressions.

L’application reste en environnement de test.

## V10.36.0 — Accès au format long de néerlandais

- Le format long de néerlandais (22 questions) est désormais accessible depuis l’écran des examens.
- Présentation explicite des deux blocs : compréhension à l’audition/lecture puis deux productions écrites.
- Rappel que l’expression orale est travaillée séparément et nécessite une appréciation humaine.
- Inventaire des banques et contrôle des sélections documentés dans `AUDIT_EXAMENS_BLANCS_V10.36.0.md`.
- Aucun changement du schéma Supabase et aucune modification des progressions existantes.

L’application reste en environnement de test.

## V10.35.0 — Transparence des scores des examens blancs

- Les bilans précisent quand les productions écrites sont auto-évaluées et que leurs points sont déclaratifs.
- Le bilan imprimable reprend le même avertissement ; les libellés distinguent les questions au score maximal des réponses réellement corrigées.
- Les formats longs et les bilans par matière/compétence sont documentés dans l’audit des examens blancs.
- Aucun changement du schéma Supabase.

L’application reste en environnement de test.

## V10.34.0 — Validation humaine des compétences

- Ajout d’une validation explicite depuis l’audit parent pour les compétences nécessitant un regard humain.
- La production écrite en français et en néerlandais rejoint les compétences orales du néerlandais dans ce circuit de vérification.
- Une validation devient possible uniquement lorsque le seuil de réussite et le nombre minimal de tentatives sont atteints.
- Une tentative postérieure à la validation impose une nouvelle vérification ; le parent peut aussi retirer une validation.
- Les validations sont stockées dans le JSON de progression existant et fusionnées lors de la synchronisation, sans modification du schéma Supabase.

L’application reste en environnement de test.

## V10.33.0 — Fiabilisation des critères de réussite

- Tri chronologique explicite des trois dernières tentatives avant calcul de la moyenne pondérée.
- Libellé de vérification humaine configurable par compétence, avec formulation neutre par défaut.
- Aucun changement des seuils ni des données existantes.

## V10.32.0 — Audit transversal et tri avancé

- Tri des chapitres par ordre du programme, priorité CE1D, progression à renforcer d’abord ou nombre d’activités.
- Audit global enrichi avec répartition et couverture explicite des priorités CE1D dans les quatre matières.
- Réinitialisation des filtres rétablit également le tri par défaut.
- Aucune modification des résultats, des banques d’exercices ou de Supabase.

## V10.31.0 — Approfondissement des sciences et schémas ciblés

- Sciences – Énergie : ajout d’une section guidée sur la conduction, la convection et le rayonnement, avec exemples de la vie quotidienne.
- Sciences – Corps humain : ajout d’une section sur le système locomoteur et la coordination des mouvements par le système nerveux.
- Sciences – Air, eau et sol : approfondissement de la masse, du volume, de la compressibilité et de la pression de l’air, avec une expérience à la seringue.
- Nouveaux schémas dédiés : chaîne énergétique, coopération des systèmes du corps et lecture d’une trace fossile ; conservation du schéma du cycle de l’eau existant.
- Les schémas sont intégrés dans le bloc visuel existant afin d’éviter la répétition de rangées de cartes déjà corrigée en V10.28.0.
- Aucun changement des banques de questions, des critères de réussite, des filtres, de Supabase ou des données de progression.


## V10.30.0 — Audit français et approfondissement ciblé

- Correction du comptage des activités françaises : 199 activités du tableau principal + 9 activités complémentaires injectées = 208 activités réellement disponibles.
- Total des quatre matières corrigé : 840 activités (208 français, 255 mathématiques, 151 sciences, 226 néerlandais).
- Grammaire : ajout des expansions du nom, de l’apposition et de l’analyse des pronoms relatifs dans les propositions subordonnées.
- Conjugaison : approfondissement de l’accord du participe passé des verbes pronominaux, avec cas COD, COI et COD placé après le verbe.
- Aucun changement des tentatives, des critères de réussite, des filtres, de Supabase ou des données élève.

## V10.29.0 — Correction de la recommandation adaptative

- Correction d’un appel qui transmettait l’objet chapitre au lieu de son identifiant lors de la recherche des compétences à réviser.
- Le tableau de bord peut désormais retrouver correctement les chapitres à consolider et proposer une prochaine étape ; le parcours adaptatif peut sélectionner une compétence active.
- Aucun changement des scores, des seuils, des tentatives, des banques d’exercices ou de la synchronisation.


## V10.28.0 — Nettoyage des doublons visuels

- Suppression de la seconde rangée de cartes qui répétait les mêmes étapes déjà présentes dans le schéma principal de chaque leçon.
- Conservation des schémas spécifiques, des illustrations SVG générées, des légendes et des conseils pédagogiques.
- Audit visuel ajusté : un support `lesson-diagram` est désormais reconnu même lorsqu’il s’agit d’une illustration HTML didactique plutôt que d’un SVG.
- Aucun changement des banques d’exercices, des critères de réussite, des filtres, de Supabase ou des données élève.

## V10.27.0 — Approfondissement des cours de sciences et de néerlandais

- Ajout d’une étape guidée supplémentaire dans chacun des 8 chapitres de sciences et des 10 chapitres de néerlandais.
- Explications supplémentaires sur la démarche expérimentale, les relations écologiques, les transformations de la matière, les transferts d’énergie, le corps humain, le cycle de l’eau et l’interprétation de documents scientifiques.
- En néerlandais : conjugaison en contexte, mémorisation du vocabulaire, ordre des mots, stratégies de lecture et d’écoute, rédaction, prise de parole et interaction. Les consignes et explications restent en français.
- Recherche avancée étendue au contenu des leçons, aux exemples, aux méthodes et aux pièges à éviter.
- Nouveau filtre par difficulté des activités : découverte, application ou approfondissement.
- Audit pédagogique renforcé : repère de profondeur à 350 mots cumulés, au moins 5 sections guidées et 8 activités par chapitre. Ce repère reste un indicateur technique, pas une certification de qualité.
- Aucun changement des banques de questions, des données élève, de Supabase ou des critères de réussite.

## V10.26.0 — Illustrations dans les 35 chapitres

- Extension des supports visuels à l’ensemble des 35 chapitres des quatre matières.
- Conservation des six schémas détaillés existants (écosystème, cycle de l’eau, matière, relations alimentaires, grammaire et conjugaison).
- Ajout d’illustrations vectorielles de synthèse aux autres chapitres : repères visuels différenciés pour la lecture, l’écriture, la langue, les nombres, les fractions, la géométrie, les statistiques, l’énergie, le corps humain et les compétences en néerlandais.
- Les schémas reprennent les étapes et notions déjà présentées dans chaque leçon ; ils sont intégrés aux fiches PDF, accessibles avec une description et adaptés aux petits écrans.
- Les explications et consignes de néerlandais restent en français.
- Aucun changement des banques d’exercices, des critères de réussite, des filtres, de Supabase ou des données de progression.

## V10.25.0 — Priorités CE1D harmonisées dans les quatre matières

- Les repères « Priorité très haute », « Priorité élevée » et « Priorité importante » sont désormais visibles dans les parcours de français, mathématiques, sciences et néerlandais.
- Les cartes de chapitres, les leçons et la légende des filtres affichent les mêmes niveaux de priorité.
- Le filtre « Priorité CE1D » s’appuie maintenant sur la priorité pédagogique du chapitre, et non sur les étiquettes parfois absentes ou « non évaluées » des questions individuelles.
- Chaque chapitre non mathématique dispose d’une justification expliquant pourquoi la compétence mérite une attention particulière.
- Les priorités sont des repères pédagogiques indicatifs : aucun classement officiel de notions par niveau de priorité n’est publié par la Fédération Wallonie-Bruxelles. Elles ne prédisent pas le contenu d’une future épreuve.
- Aucun changement des banques d’activités, des critères de réussite, des données de progression ou du schéma Supabase.


## V10.24.0 — Illustrations scientifiques et repères visuels enrichis

- Ajout de schémas illustrés originaux dans les leçons de sciences : écosystème, cycle de l’eau, états et changements d’état, relations alimentaires.
- Ajout de visuels explicatifs en français : analyse d’une phrase (sujet, verbe, complément) et frise passé / présent / futur.
- Les schémas sont accompagnés d’une légende et d’une explication en français ; les couleurs sont doublées de libellés pour rester compréhensibles et accessibles.
- Les cartes de synthèse, les explications détaillées, les exemples guidés, les pièges, les méthodes et les pauses actives sont conservés.
- Les illustrations sont intégrées aux fiches de révision imprimables.
- Aucun changement des banques d’exercices, des critères de réussite, des filtres, de Supabase ou des données de progression.

## V10.23.0 — Audit pédagogique global, cours de néerlandais et filtres avancés

- Ajout d’un parcours théorique approfondi pour les 10 chapitres de néerlandais : toutes les consignes, règles, explications, méthodes, pièges et exemples guidés sont présentés en français ; les exemples néerlandais restent accompagnés de leur traduction.
- Ajout de schémas de synthèse aux 10 chapitres de néerlandais et aux 9 chapitres de mathématiques ; les cartes visuelles existantes du français et des sciences sont conservées.
- Ajout de filtres avancés dans les matières : recherche textuelle, état de progression (à découvrir / à consolider / maîtrisé), domaine, niveau et taille de la banque d’activités. Les états de maîtrise utilisent les critères parentaux unifiés.
- Ajout d’un audit pédagogique global dans l’espace parent : profondeur cumulée des leçons, nombre de sections, couverture des exercices, schémas, langue d’explication du néerlandais et cohérence des critères.
- Les deux compétences d’expression orale néerlandaise affichent « À vérifier à l’oral » lorsque les exercices préparatoires atteignent le seuil ; elles ne sont pas certifiées automatiquement sans évaluation de la prise de parole.
- Enrichissement de l’accueil élève avec les compétences récemment confirmées, les badges débloqués et une prochaine étape de révision directement accessible.
- Aucun changement du schéma Supabase, aucune migration SQL, aucune remise à zéro et aucune suppression de progression.


## V10.22.0 — Schémas visuels pour les cours de français et sciences

- Ajout de cartes visuelles didactiques dans les 8 chapitres de français et les 8 chapitres de sciences : étapes de compréhension, structure de phrase, repères temporels, chaîne des accords, rédaction, écoute, cohérence et lexique ; démarche scientifique, besoins du vivant, états de la matière, transferts d’énergie, fonctions du corps, cycle de l’eau, écosystèmes et construction des connaissances.
- Schémas responsives composés de blocs colorés, lisibles sur mobile et dans les fiches PDF ; chaque schéma est accompagné d’un conseil de mémorisation.
- Correction du contexte matière lors de la génération des fiches PDF : les schémas et étiquettes utilisent désormais la matière du chapitre imprimé, et non la matière actuellement ouverte dans l’application.
- Les contenus des exercices, critères de réussite, paramètres Gemini et données Supabase sont inchangés. Aucune migration SQL, aucune remise à zéro et aucune suppression de progression.

## V10.21.0 — Renforcement des cours de français et sciences

- Leçons approfondies structurées dans les 8 chapitres de français et les 8 chapitres de sciences.
- Ajout d’exemples guidés, pièges à éviter, méthodes et pauses actives.
- Correction des chapitres Énergie et Matière qui n’apparaissaient pas dans le parcours sciences.
- Lecture vocale des scripts de compréhension à l’écoute en français via la voix du navigateur.
- Alignement des contenus scientifiques sur les Socles fournis, notamment la photosynthèse non exigible au niveau III.

## V10.20.0 — Harmonisation des critères de réussite globaux

- Toutes les vues de maîtrise des chapitres utilisent désormais les critères configurés dans l’audit parental : seuil 75/85 %, minimum 2/3 tentatives et moyenne pondérée des trois derniers essais.
- Le résultat de fin d’exercice affiche le même statut et les mêmes critères que l’audit parental ; les examens blancs ne sont pas pris en compte dans la maîtrise d’un chapitre.
- Les moyennes générales et par matière distinguent les exercices d’entraînement des examens blancs. Les historiques conservent les deux types de résultats.
- Les badges de moyenne reposent sur les exercices ; le badge « Polyvalent » exige au moins cinq exercices dans chacune des quatre matières avant de vérifier le seuil de 75 %.
- Les badges d’examen lisent désormais les examens réellement enregistrés dans l’historique des tentatives.
- Aucun changement de schéma Supabase, aucune migration SQL et aucune remise à zéro.

## V10.19.2 — Migration de la correction IA vers Gemini

- Remplacement de l’appel OpenAI par l’API Gemini côté serveur dans la fonction Edge `correct-writing`. Modèle par défaut : `gemini-3.8-flash` (modifiable par secret `GEMINI_MODEL`).
- La clé `GEMINI_API_KEY` reste exclusivement dans les secrets Supabase ; aucune clé n’est exposée dans le navigateur.
- Ajout d’un avertissement visible et d’une confirmation explicite avant transmission : l’offre API gratuite de Google peut utiliser les contenus pour améliorer ses produits et certains échanges peuvent être examinés.
- Aucun texte d’élève ni clé API n’est inscrit dans les journaux. Aucun changement de schéma Supabase, aucune migration SQL et aucune remise à zéro.
- Déploiement de `correct-writing` et ajout du secret `GEMINI_API_KEY` requis. L’ancien secret `OPENAI_API_KEY` peut rester en place, il n’est plus utilisé par cette version.

## V10.19.1 — Diagnostic de la correction IA

- Affichage du message détaillé renvoyé par la fonction Edge en cas d’échec de la correction IA.
- Journalisation serveur du statut et de la cause technique, sans enregistrer le texte de l’élève ni la clé API.
- Redéploiement de `correct-writing` nécessaire ; aucune migration SQL ni réinitialisation.

## V10.19.0 — Audit transversal des réussites

- Audit parental des 35 compétences des quatre matières. Inclusion/retrait, seuil de 75 % ou 85 %, minimum de 2 ou 3 tentatives.
- Réussite confirmée calculée sur les trois dernières tentatives, pondérées en faveur de la plus récente.
- Section élève « Compétences reconnues », distincte des badges de motivation. Gestion parentale des badges : masquer/réactiver, ajouter des réussites personnalisées et les supprimer.
- Paramètres enregistrés dans la progression du profil et conservés lors de la synchronisation. Aucune migration SQL ni remise à zéro.
- Détails : `AUDIT_REUSSITES_TRANSVERSAL.md`.

## V10.18.0 — Consolidation des langues modernes (néerlandais)

- Passage de 5 à **10 chapitres et 226 activités** en néerlandais, couvrant les cinq compétences CE1D : compréhension à l’audition, compréhension à la lecture, expression écrite, expression orale sans interaction et expression orale en interaction.
- Répartition : **87 QCM (38.5 %)**, 50 réponses construites, 68 productions rédigées avec barème et 21 associations.
- Ajout de 30 activités d’audition avec messages originaux lus par la synthèse vocale du navigateur ; la transcription se débloque après deux écoutes. La disponibilité d’une voix néerlandaise dépend de l’appareil. Les pistes audio officielles ne sont pas redistribuées.
- Ajout de textes fonctionnels, de productions écrites de 60 mots ou plus, de préparations à l’oral et de jeux de rôle inspirés des situations récentes du CE1D. Les tâches orales sont préparées par écrit puis prononcées par l’élève ; aucune reconnaissance vocale ni notation de la prononciation n’est intégrée.
- Examen blanc écrit de 22 questions : 10 d’audition, 10 de lecture et 2 productions écrites d’au moins 60 mots, en deux blocs de 100 et 50 minutes avec pause. L’oral reste entraîné séparément. Le barème est propre aux questions sélectionnées.
- Extension de la fonction Edge `correct-writing` aux productions en néerlandais A2- ; retour en français, critères et score indicatif. Déploiement de la fonction mise à jour et clé Gemini (`GEMINI_API_KEY`) côté serveur requise.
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

## V10.16.0 — Français : variété des réponses et correction IA facultative

- Banque française portée à **208 activités** : 168 QCM, 9 réponses courtes, 3 associations, 2 mises en ordre et 26 productions écrites avec barème.
- Ajout de tâches de mise en ordre, d’association et de réponses construites en lecture, cohérence des textes et vocabulaire.
- Ajout de deux nouvelles productions longues (argumentation et récit) avec grilles critériées.
- Ajout d’une correction IA facultative pour les productions libres, en entraînement et dans le bilan de l’examen blanc français.
- La correction IA passe par une fonction Supabase Edge côté serveur ; aucune clé fournisseur n’est exposée dans le navigateur. Le texte n’est transmis qu’après confirmation explicite.
- Le score IA reste indicatif et ne remplace ni le barème officiel ni une correction enseignante.
- Aucune migration SQL et aucune modification du schéma Supabase ; les historiques et les autres matières sont conservés.
- Déploiement de la fonction `correct-writing` et configuration de la clé API nécessaires pour activer la correction IA. Sans cette configuration, l’auto-évaluation guidée continue de fonctionner.
- Voir `AUDIT_PEDAGOGIQUE_FRANCAIS.md` et `SUPABASE_SETUP.md` pour les limites et la procédure d’activation.


## V10.15.0 — Consolidation pédagogique du français

- Passage de 5 à 8 chapitres français et enrichissement à 199 exercices originaux.
- Ajout de compétences de compréhension à l’écoute, d’analyse de l’organisation et de la cohérence, et de lexique/vocabulaire.
- Théorie alignée sur les Socles de compétences – niveau III, avec des exemples, méthodes et erreurs à éviter.
- Ajout de réponses courtes et de productions écrites à barème critérié.
- Ajout d’un examen blanc français de 40 questions en deux blocs de 100 minutes, avec pause. Les contenus d’écoute utilisent un script à faire lire à voix haute ; aucune piste audio native n’est fournie.
- Aucun changement Supabase/SQL, aucune migration et aucune suppression de progression.


## V10.14.0 — Audit approfondi et fidélité des examens blancs de mathématiques

Le format long de mathématiques suit désormais les trois blocs officiels du CE1D 2026 :

- **Livret 1 :** questions 1 à 5, 15 minutes maximum, calculatrice interdite ; les cinq items sont choisis dans le domaine « Nombres ».
- **Livret 2 :** questions 6 à 21, 85 minutes, calculatrice autorisée.
- **Livret 3 :** questions 22 à 41, 100 minutes, calculatrice autorisée, après une pause non comptabilisée.

Le chronométrage passe automatiquement au bloc suivant lorsque le temps est écoulé ; l’élève peut aussi terminer un bloc plus tôt. Les règles de calculatrice sont visibles sur chaque question et enregistrées dans le résultat de l’examen.

Une simulation de 1 000 examens confirme la sélection de 41 questions uniques et la présence des neuf chapitres dans chaque examen. La couverture, les formats, les niveaux de difficulté, les politiques de calculatrice, les répétitions successives et les barèmes sont détaillés dans `AUDIT_COUVERTURE_MATHEMATIQUES.md`.

Le total de points affiché demeure celui des activités sélectionnées. Il ne prétend pas reproduire le barème officiel de 130 points : les 41 questions de l’application restent des activités pédagogiques autonomes, et non les sous-questions exactes des trois livrets officiels.

Le moteur de correction textuelle reconnaît maintenant la réponse de référence ainsi que les variantes acceptées. Un doublon exact du chapitre Algèbre a été remplacé par une question distincte. Aucun changement de schéma Supabase, aucune migration et aucune suppression de progression.

## V10.13.0 — Durée officielle du format long et audit de cohérence

- Correction du chronométrage de l'examen blanc de mathématiques en format long : 200 minutes effectives au lieu de 82 minutes.
- La durée de 200 minutes correspond à l'épreuve CE1D 2026 : blocs de 15, 85 et 100 minutes, avec pause entre les deux derniers.
- Le format long reste une sélection pédagogique aléatoire de 41 activités issues de la banque ; il ne prétend pas reproduire l'ordre, les livrets, les sous-questions ni le barème officiel de 130 points.
- L'étiquette du format long affiche désormais sa durée ; le bilan conserve le total réel des points des questions sélectionnées.
- Correction de la documentation : README et CHANGELOG sont alignés sur la version réellement livrée.
- Aucun changement Supabase/SQL, aucune migration et aucune suppression de données.


## V10.12.0 — Format long et consigne calculatrice

- Ajout d'une session mathématiques longue de 41 questions, en complément des formats 8, 12 et 18 questions. La sélection conserve la couverture des neuf chapitres, la diversité des formats, l'équilibre des niveaux et l'évitement prioritaire des questions récemment utilisées.
- Affichage du nombre de points réellement associé à la sélection générée : le total est calculé depuis les barèmes des questions et n'est pas artificiellement présenté comme un total officiel de 130 points.
- Ajout d'une étiquette explicite « Calculatrice autorisée » à l'exercice de pourcentages successifs signalé par l'utilisateur. Les consignes propres à chaque épreuve restent prioritaires.
- Référence CE1D Mathématiques 2026 vérifiée dans les livrets fournis : Livret 1 sans calculatrice (/14), Livret 2 calculatrice autorisée (/54), Livret 3 calculatrice autorisée (/62), soit 130 points au total.
- Aucun changement Supabase/SQL, aucune migration et aucune suppression de données.
- Mise à jour du pied de page, de VERSION.txt, du README, du CHANGELOG, du manifeste et du cache du service worker.

## V10.11.0 — Stabilisation des examens blancs de mathématiques

- Vérification de la couverture des neuf chapitres, des huit formats, des trois niveaux et des neuf problèmes multi-étapes.
- Correction de la normalisation des types depuis la taxonomie : les QCM sans champ `type` et les questions de justification sont correctement rendus.
- Sélection équilibrée des formats et des difficultés, avec couverture des neuf chapitres.
- Historique des identifiants de questions des cinq derniers examens ; exclusion prioritaire des deux examens précédents pour réduire les répétitions.
- Enregistrement des identifiants et types réels dans le bilan.
- Barèmes critériés des réponses rédigées conservés ; la notation partielle est une auto-évaluation guidée.
- Aucun changement Supabase/SQL et aucune suppression de données.
- Détails et simulations : `AUDIT_COUVERTURE_MATHEMATIQUES.md`.

## V10.10.0 — Audit et fiabilisation de la banque mathématique

- Banque vérifiée : 255 questions dans neuf modules.
- Répartition recalculée depuis les données intégrées, et non depuis les anciennes statistiques documentaires.
- Identifiants taxonomiques rendus uniques ; thèmes manquants complétés pour 13 questions.
- Audit de couverture réécrit pour supprimer les chiffres périmés et les sections répétées.
- Aucun changement Supabase, aucune migration et aucune suppression de données.

## V10.8.0 — Problèmes multi-étapes et barèmes critériés

- Ajout de 9 problèmes rédigés multi-étapes, un dans chacun des neuf modules de mathématiques.
- Corrections détaillées avec barèmes critériés et attribution de points partiels.
- Étiquettes complètes : matière, domaine, thèmes, niveau, priorité, type de question et compétence.
- Les examens blancs peuvent sélectionner ces nouveaux formats dans leur recherche de diversité.
- Aucun changement Supabase et aucune suppression de données.

## V10.7.0 — Examens équilibrés et entraînements flexibles

- Évaluations mathématiques en 8, 12 ou 18 questions.
- Examens et entraînements mélangés aléatoirement, avec diversification des formats et couverture équilibrée des chapitres.
- Entraînements par chapitre en 5, 10, 15 questions ou en version complète.
- Sauvegarde automatique après chaque réponse et reprise des sessions interrompues.
- Présentation des leçons simplifiée, sans répétition du code module dans le titre principal.
- Aucun changement de schéma Supabase ; la progression locale existante est conservée.

## V10.6.0 — Examens blancs multi-formats et statistiques

Les examens blancs sélectionnent désormais les questions en couvrant les chapitres et en diversifiant les formats réellement présents dans la banque. En mathématiques, cela permet de faire apparaître plus régulièrement les réponses numériques, réponses construites, tableaux, choix multiples et constructions géométriques, en plus des QCM. Les examens blancs complets couvrent les chapitres des quatre matières et privilégient les formats alternatifs lorsqu’ils existent dans le chapitre.

Les questions de type « réponse rédigée » avec barème critérié proposent une auto-évaluation guidée pendant l’examen. Les points partiels sont comptabilisés et explicités dans le corrigé.

La page « Mes progrès » comprend maintenant des graphiques de couverture des questions par matière, de temps consacré à chaque matière et de répartition des types d’exercices. Les types sont enregistrés pour les nouvelles tentatives ; les anciennes tentatives sont classées lorsque leur index de question permet de retrouver le format d’origine.

Les filtres avancés ne sont pas encore activés : les métadonnées existantes sont conservées afin de les rendre disponibles après consolidation des quatre matières.

Aucun changement Supabase/SQL n’est requis. Les données existantes sont conservées.


Correctif ciblé : séparation explicite des matières pédagogiques et des métadonnées de taxonomie. La taxonomie n’est plus parcourue comme une matière dans les calculs de progression, statistiques, réussites et examens. Les données de progression et d’usage sont normalisées à leur lecture afin de tolérer les collections absentes dans d’anciens profils ou dans une réponse cloud partielle.

Aucune migration Supabase n’est nécessaire pour cette version.

## Correctif V10.5.3 — Synchronisation et affichage des espaces élève

- Une demande de synchronisation simultanée attend désormais la requête en cours au lieu de retourner immédiatement. Cela évite qu'une connexion élève poursuive son initialisation avant le chargement effectif du profil.
- Les vues « Mes matières », « Mes réussites », « Mes progrès » et « Examens blancs » sont réactualisées à leur ouverture à partir du profil actuellement sélectionné. Cela fiabilise notamment le retour vers le profil enfant depuis l'espace parent.
- Aucun changement de schéma SQL, de politique RLS, de fonction Supabase ou de donnée distante n'est requis par ce correctif.
- La version, le manifeste et le cache du service worker sont synchronisés en 10.5.3.
- À vérifier après déploiement : connexion élève par code/PIN, ouverture parentale, sélection d'un enfant, affichage des matières et des badges, puis actualisation du navigateur.

## Version 10.4.0 — Solides et géométrie dans l’espace

- 227 exercices de mathématiques au total.
- Chapitre Solides porté à 32 questions.
- 10 nouvelles questions variées : QCM, numérique et réponses rédigées.
- Schémas intégrés pour vues orthogonales et patrons de cube.
- Renforcement des conversions de volume, de la perspective cavalière et des problèmes en plusieurs étapes.

## Version 10.3.0 — Graphiques et traitement de données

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

## Version 9.5.0 — Taxonomie pédagogique et étiquettes filtrables

- Mise en place d'un référentiel de taxonomie versionné (`DATA.taxonomy`) avec huit dimensions : matière, domaine, thème, niveau, priorité CE1D, type d'exercice, type de théorie et étape pédagogique.
- Ajout de métadonnées structurées sur les 24 chapitres, les 366 questions et les sections détaillées de théorie.
- Classification des exercices par compétence, thèmes, difficulté et format de réponse (QCM, numérique, réponse construite, choix multiples, tableau, etc.).
- Classification des contenus théoriques par nature pédagogique : notion/vocabulaire, explication, règle/propriété, méthode, exemple guidé, erreur fréquente et élément à mémoriser.
- Ajout de pastilles colorées sur les cartes de chapitres, les bandeaux de leçon, les sections de théorie et les questions.
- Chaque pastille porte `data-filter-dimension` et `data-filter-value` : les futurs filtres pourront exploiter directement ces identifiants stables, sans analyser les libellés affichés.
- Les priorités CE1D restent renseignées pour les modules mathématiques selon la classification existante ; les autres matières portent la valeur `unrated` plutôt qu'une priorité inventée.
- Aucun filtre interactif n'est activé dans cette version : le modèle de données et les marqueurs d'interface sont préparés pour leur ajout ultérieur.

# Cap CE1D 2027

## Version 9.4.0 — Refonte des tuiles et leçons de mathématiques

- Correction de la structure de la page Matières : le conteneur `#chapters` ne réutilise plus la grille des cartes, ce qui supprimait le placement accidentel des domaines en colonnes imbriquées.
- Mise en page responsive des neuf modules : colonnes `minmax(0, 1fr)`, cartes à largeur contrainte, contenu autorisé à revenir à la ligne et bascule en une colonne sur petit écran.
- Refonte de l’en-tête de chaque leçon : nomenclature explicite MATH-01 à MATH-09, numéro de leçon, titre, notions-clés en pastilles colorées et repère de priorité CE1D.
- Enrichissement des neuf cours avec des explications pas à pas, exemples guidés, erreurs fréquentes, conseils de méthode et mini-vérifications interactives.
- Les nouveaux contenus sont également repris dans les fiches imprimables/PDF.
- Aucun changement aux 141 questions de mathématiques de la V9.3.0 dans cette livraison : l'enrichissement des exercices constitue l'étape suivante.
- Mise à jour de `VERSION.txt`, `README.md`, `CHANGELOG.md` et du cache du service worker.

### Mise à jour
1. Décompresser l’archive et remplacer les fichiers de l’application.
2. Conserver votre `supabase-config.js` propre à votre installation si sa configuration diffère.
3. Déployer le contenu du dossier `CE1D-main` sur la branche publiée (par exemple `main` pour GitHub Pages).
4. Recharger l’application. Le cache du service worker est renouvelé par la version 9.4.0.
5. Aucune migration SQL Supabase n’est requise.

---

## Version 9.3.0 — Mathématiques : tableaux interactifs et repères visuels

- Ajout de 6 exercices de type « tableau à compléter » dans les modules MATH-04, MATH-06 et MATH-08 : transformations et coordonnées, angles, proportionnalité, pourcentages, statistiques et fréquences.
- Les exercices utilisent des champs numériques indépendants, une validation automatique des cellules et une tolérance d'arrondi pour les résultats décimaux.
- Ajout de schémas SVG intégrés à certains énoncés (repère cartésien et diagramme en bâtons).
- Le nouveau format est pris en charge dans les entraînements et les examens chronométrés, avec affichage des réponses attendues dans le corrigé.
- Le parcours de mathématiques compte désormais 141 questions réparties dans les 9 chapitres MATH-01 à MATH-09.
- Mise à jour du numéro de version, du journal des modifications et du cache du service worker afin que les navigateurs récupèrent la nouvelle version.

### Mise à jour
1. Remplacer les fichiers de l'application par ceux de cette archive en conservant le fichier `supabase-config.js` propre à votre installation.
2. Déployer le contenu du dossier `CE1D-main` sur la branche publiée (par exemple `main` pour GitHub Pages).
3. Recharger l'application. Le cache du service worker est renouvelé par la version 9.3.0.
4. Aucune migration SQL Supabase n'est requise pour cette évolution pédagogique.

## V8.3.2 — Navigation et notifications des groupes
- Sous-menu « Mes groupes » / « Messages » avec badge du nombre de messages non lus.
- Compteur par groupe et actualisation automatique toutes les 30 secondes lorsque l'application est ouverte et visible.
- Le compteur est remis à jour à l'ouverture du groupe et à l'actualisation de la conversation.
- Les dates de dernière lecture sont conservées dans le stockage local du navigateur, par profil et par groupe. Il ne s'agit donc pas encore d'un état de lecture synchronisé entre plusieurs appareils.

## V8.3.0 — Correctifs parent et ressources officielles

- Le tableau de bord parent se met à jour immédiatement lorsque le profil élève sélectionné change.
- Le parent peut réinitialiser le PIN d’un accès élève existant.
- La navigation parent/enfant est explicite et le profil consulté depuis l’espace parent est en lecture seule.
- Le tableau de bord présente des résultats officiels agrégés pour 2023 et 2024, les repères de compétences de l’application et les dates CE1D 2027 déjà confirmées.
- Les dates non confirmées ne sont pas estimées.

# Cap CE1D 2027

## V8.3.1
La page « Mes réussites » présente désormais une collection de badges plus complète, avec conditions d’obtention et objectifs à débloquer.
 — Version 8.3.0

## V8.1.1 — Messagerie de groupe réellement intégrée

- Messagerie textuelle intégrée dans l'écran de détail de chaque groupe privé.
- Envoi, actualisation et affichage des 100 derniers messages.
- Réactions prédéfinies (👍 👏 💪 ⭐ 😊).
- Signalement d'un message, masquage individuel des messages d'un membre.
- Modération par le responsable : consultation des signalements, retrait de messages et retrait de membres.
- Réglage parental indépendant pour autoriser ou désactiver la messagerie.
- Contrôle d'accès aux noms d'affichage limité aux membres actifs du même groupe privé.
- Correction de la politique RLS de lecture des messages pour respecter le réglage du profil connecté.
- Conservation de la progression, des comptes, des groupes et des défis existants.

## Installation V8.1.1

1. Dans Supabase > SQL Editor, exécuter à nouveau `supabase-v8.1-communication.sql`. Le script est conçu pour être rejouable : il met à jour les fonctions et politiques de sécurité sans réinitialiser les données.
2. Déployer les fichiers du dossier `CE1D-main` sur la branche `main` de GitHub Pages.
3. Conserver le `supabase-config.js` déjà présent dans le dépôt (la configuration publique propre au projet).
4. Vider/actualiser le cache du site si l'ancienne interface reste affichée.

La messagerie est limitée aux membres actifs des groupes. Les liens, adresses e-mail et numéros de téléphone sont refusés côté base de données. Il n'y a ni recherche publique d'élèves, ni messages privés individuels, ni pièces jointes. Les signalements sont traités par le responsable du groupe ; cette version ne prétend pas effectuer une modération automatique par IA.

---

# Cap CE1D 2027 — Version 8.3.1

## Nouveautés de la V7.5.0

- Illustrations vectorielles pédagogiques dans les fiches de chapitre.
- Fiches PDF enrichies avec théorie, objectifs, exercices et corrigés.
- Ajustements de lisibilité et de confort mobile.

## Nouveautés de la V7.4.0

- Évaluations chronométrées par matière et examen blanc complet multi-matières.
- Bilans de résultats par matière et par compétence, avec corrigé détaillé imprimable.
- Résultats ajoutés à l’historique de progression.

## Nouveautés de la V7.3.0

- Banque de 300 exercices : 15 exercices pour chacun des 20 chapitres.
- 220 nouvelles questions avec contextualisation, raisonnement, indices et corrections détaillées.
- Aucune modification du schéma Supabase ni des comptes existants.

## Nouveautés de la V7.2.0

- Entraînement adaptatif avec ajustement du niveau de difficulté après chaque réponse.
- Sélection prioritaire des chapitres à découvrir ou à renforcer.
- Historique enrichi des réponses et des niveaux de difficulté.
- Corrections avec explication, réponse attendue et rappel méthodologique.
- Tableau parent de suivi des compétences par chapitre.
- Aucune migration Supabase requise.

## Présentation

Cap CE1D 2027 est une application web de préparation au CE1D. La V7.0 inaugure une refonte de l'organisation pédagogique, tout en conservant la base technique et les comptes de la V6.4.4.

## Nouveautés pédagogiques de la V7.0

- Organisation explicite des quatre matières en domaines, puis en chapitres.
- Chaque chapitre présente désormais un objectif d'apprentissage, les compétences travaillées, une durée indicative et un conseil de méthode.
- Parcours de chapitre rendu visible : découvrir, comprendre, s'entraîner, vérifier.
- Les chapitres sont regroupés sous des domaines pédagogiques avec une courte description.
- Le suivi distingue désormais un chapitre simplement essayé d'un chapitre maîtrisé : le seuil de maîtrise affiché est fixé à 80 %.
- Les corrections immédiates existantes sont conservées ; les résultats et les tentatives continuent d'être enregistrés dans le parcours individuel.
- Les identifiants historiques des matières et chapitres ainsi que les clés de progression sont conservés pour préserver les données locales et synchronisées.

### Structure pédagogique actuelle

| Matière | Domaines | Chapitres |
|---|---:|---:|
| Français | 3 | 5 |
| Mathématiques | 3 | 5 |
| Sciences | 3 | 5 |
| Néerlandais | 3 | 5 |
| **Total** | **12** | **20** |

Chaque chapitre de cette base contient actuellement 4 questions, soit 80 questions au total. Les contenus existants ont été conservés et mieux structurés ; ils constituent une première base de travail et doivent encore être enrichis et vérifiés par rapport au référentiel CE1D applicable et aux apprentissages effectivement vus en classe.

## Fonctionnalités conservées

- Inscription autonome des parents par adresse e-mail et mot de passe, sans confirmation par e-mail si l'option correspondante est désactivée dans Supabase.
- Un compte parent par famille et plusieurs profils élèves par famille.
- Progression et temps de travail distincts pour chaque élève.
- Accès individuel élève activable par le parent avec code élève et PIN.
- PIN haché côté serveur ; aucun PIN en clair dans la base.
- Utilisateur Supabase Auth distinct pour chaque accès élève et politiques RLS.
- Avatar prédéfini ou photo personnalisée.
- Gestion parentale des profils, des accès élèves et de la réinitialisation du parcours.
- Examens blancs, statistiques, historique des exercices et export imprimable des fiches.

## Installation / mise à jour depuis la V6.4.4

1. Télécharger et décompresser l'archive V7.0.0.
2. Publier le contenu du dossier `CE1D-main` à la racine du dépôt GitHub Pages.
3. **Conserver le fichier `supabase-config.js` actuellement configuré** : il contient l'URL de ton projet Supabase et sa clé publishable.
4. Ne pas supprimer ni recréer les tables Supabase.
5. Aucune migration SQL n'est nécessaire pour la V7.0.0.
6. Aucun redéploiement de la fonction Edge `student-access` n'est nécessaire.
7. Après publication, ouvrir le site et effectuer un rechargement forcé. Le nom du cache du service worker a été changé pour forcer le renouvellement des fichiers statiques.

### Vérifications recommandées après publication

- Se connecter avec un compte parent existant.
- Vérifier que les profils élèves sont présents.
- Ouvrir chacune des quatre matières et vérifier les domaines et les chapitres.
- Ouvrir un chapitre, lire le cours et effectuer les quatre questions.
- Vérifier qu'un score inférieur à 80 % indique « à consolider » et qu'un score d'au moins 80 % indique « maîtrisé ».
- Vérifier la synchronisation avec un autre appareil et avec un accès élève.
- Vérifier qu'un ancien historique d'exercices reste visible.

## Configuration Supabase

La configuration Supabase existante de la V6.4.4 reste valable. Pour les détails de l'inscription parentale, de l'accès élève, des URL autorisées et du déploiement initial, consulter `SUPABASE_SETUP.md`.

**Important :** ne remplace pas `supabase-config.js` par un exemple et ne publie jamais une clé `service_role` ou une clé secrète dans GitHub ou dans le navigateur.

## Limites connues et étapes suivantes

La V7.0 pose la structure pédagogique et le suivi de maîtrise. Elle ne prétend pas encore fournir un moteur adaptatif complet : les questions ne sont pas encore sélectionnées dynamiquement à partir d'un diagnostic fin des compétences. La banque de questions doit aussi être étoffée, avec des niveaux gradués, des exercices variés, des textes et documents supports, des corrections plus approfondies et des examens blancs couvrant le référentiel.

- **V7.1 envisagée :** banque d'exercices enrichie, niveaux de difficulté, diagnostic par compétence et entraînement adaptatif.
- **V7.2 envisagée :** cours illustrés, schémas, documents sources et corrections pas à pas.
- **V7.3 envisagée :** examens blancs complets, barèmes, bilans de compétences et recommandations de révision.
- **V7.4 envisagée :** fiches de synthèse PDF améliorées et finitions du suivi parent/élève.

## Fichiers principaux

- `index.html` : application web, contenus et interface.
- `README.md` : présentation et procédure de mise à jour.
- `CHANGELOG.md` : historique des versions documentées.
- `SUPABASE_SETUP.md` : configuration Supabase.
- `supabase-config.js` : URL Supabase et clé publishable.
- `supabase-v6-migration.sql` et `supabase-v6.1-student-access.sql` : migrations historiques.
- `supabase/functions/student-access/index.ts` : fonction Edge d'accès élève.
- `service-worker.js` : cache de l'application.

## Sécurité et confidentialité

La désactivation de la confirmation par e-mail signifie que Supabase ne vérifie pas que le parent contrôle l'adresse saisie. Les familles doivent utiliser un mot de passe unique. La clé `service_role` reste exclusivement côté serveur. L'accès élève par code et PIN est conçu pour un usage familial/scolaire et ne remplace pas une authentification forte.


## V7.2.0 — Entraînement adaptatif et compétences

Le parcours personnalisé sélectionne en priorité les chapitres non travaillés ou ceux dont les résultats récents sont les plus fragiles. Pendant un entraînement, le niveau de difficulté évolue selon les réponses : une réussite augmente le niveau cible, une erreur le diminue. Chaque tentative conserve les réponses, la difficulté et le score.

Le suivi des compétences est actuellement effectué au niveau de chaque chapitre. Une compétence est considérée comme maîtrisée après au moins deux tentatives et une moyenne d'au moins 80 % sur les trois dernières tentatives. Le parent retrouve ces informations dans « Suivi des compétences ».

**Aucune migration Supabase n'est requise pour la V7.2.0.** Les données supplémentaires sont enregistrées dans le champ de progression déjà synchronisé. Conserver impérativement `supabase-config.js` et la fonction Edge `student-access` de l'installation existante.

**Limite actuelle :** le moteur utilise les questions déjà présentes dans la V7.0. Il ne génère pas automatiquement de nouvelles questions. Le suivi fin par sous-compétence nécessitera l'ajout de tags pédagogiques sur chaque question dans une prochaine version.


## Nouveautés V7.2.0 – Suivi des compétences
Chaque chapitre et chaque question est associé à une compétence identifiée. L'élève peut consulter un indice avant de répondre. En cas d'erreur, la correction propose une piste de remédiation. Le bilan conserve les résultats par compétence, en plus du score général et des niveaux de difficulté.

Les données détaillées sont ajoutées aux tentatives de progression existantes. Aucune migration SQL n'est nécessaire : elles sont enregistrées dans le champ `progress` déjà utilisé par l'application.


## Version 8.0.0

Pour activer les groupes privés et les défis, exécuter `supabase-v8.0-social.sql` dans le SQL Editor Supabase après les migrations V6/V6.1. Voir `SUPABASE_SETUP.md` pour les étapes détaillées.


## Version 8.0.1

Refonte de l'espace élève avec navigation hybride : menu latéral sur ordinateur et barre de navigation inférieure sur mobile. Les matières, examens, progrès, réussites et groupes disposent maintenant de pages dédiées. Aucun changement de schéma Supabase n'est requis pour cette version.


## Version 8.0.2

Finitions responsive et navigation pédagogique précédent/suivant entre chapitres. Les transitions respectent le réglage de réduction des animations du système. Aucun nouveau script SQL n'est requis.


## Version 8.0.3

Affiche la progression réelle en comptant les questions différentes déjà traitées, globalement et par matière, séparément du taux de réussite. Aucune migration SQL n'est nécessaire.


## Version 8.1.0 — Communication encadrée
Après avoir appliqué `supabase-v8.1-communication.sql` dans Supabase, les membres actifs des groupes peuvent échanger des messages textuels courts et réagir avec des émojis prédéfinis. Les liens et coordonnées personnelles sont refusés. Les messages peuvent être signalés ou masqués par blocage individuel. Le responsable du groupe dispose d'outils de modération. Le parent peut désactiver la messagerie séparément des groupes et défis.


**Important V8.1 :** la messagerie nécessite l'exécution préalable du script `supabase-v8.1-communication.sql` dans le SQL Editor Supabase. Sans cette migration, les groupes et défis restent disponibles mais la messagerie ne fonctionnera pas.


## V8.3.0

- Menu structuré dans l’espace parent, mise en page responsive des profils, seuil de réussite à 60 % mis en évidence et calendrier CE1D 2027 complet.


## V9.0.0 — Première livraison Mathématiques

La matière Mathématiques a été reconstruite autour de neuf chapitres correspondant aux neuf modules pédagogiques. Cette livraison comprend des cours détaillés et 108 questions d’entraînement corrigées. Les trois autres matières conservent leur contenu existant à ce stade. L’évaluation Mathématiques couvre les neuf chapitres ; l’examen blanc multi-matières est passé à 48 questions afin de conserver deux questions par chapitre.


## Version 10.3.0 — Renforcement géométrie
- 10 nouveaux exercices : constructions contraintes, triangles, quadrilatères, diagonales, inégalité triangulaire et Pythagore.
- Métadonnées Socles conservées sur chaque nouvel exercice.


## V10.5.0 — Réponses rédigées

Les exercices de type « réponse rédigée » demandent à l’élève de présenter sa démarche. Après rédaction, l’élève compare son travail au corrigé détaillé et coche les critères effectivement réussis. Chaque critère vaut un nombre de points défini ; les points partiels sont comptabilisés dans le score. Cette auto-évaluation accompagne l’apprentissage et ne remplace pas une correction externe en situation d’examen.


Correctif V10.5.1 : cette livraison corrige le chargement du script principal, rétablit les accès élève et parent depuis l’écran d’accueil et synchronise la version affichée. Après déploiement, recharger l’application sans cache si elle était déjà installée.


Correctif V10.5.2 : l'accès au portail parent est maintenant raccordé après la déclaration de sa fonction, afin d'éviter une interruption du script principal. La connexion élève affiche aussi l'erreur de synchronisation précise si Supabase refuse le chargement du profil.


## Enrichissement des problèmes rédigés — V10.8.0

Neuf nouveaux problèmes contextualisés couvrent les neuf modules : numération et partage, calculs en chaîne, modélisation algébrique, aire d’une zone intérieure, volume et conversion, partage proportionnel, fractions successives, moyenne et pourcentage à partir d’effectifs, probabilités de tirages avec remise. Chaque correction détaille les étapes et chaque barème explicite les points partiels. Ces exercices sont des créations pédagogiques originales inspirées des formes de tâches observées dans les sessions officielles 2022–2026 ; ils ne sont pas présentés comme des reproductions d’items officiels.


## Ajouts V10.9.0

Six exercices originaux complètent les chapitres de géométrie plane et de statistiques. Les constructions exploitent le repère interactif déjà présent dans l’application ; les exercices statistiques utilisent le tableau à cases de réponse. Les nouveaux contenus sont des exercices d’entraînement originaux, non des reproductions de questions officielles.


## Ajouts V10.9.0

Six exercices originaux complètent les chapitres de géométrie plane et de statistiques. Les constructions exploitent le repère interactif déjà présent dans l’application ; les exercices statistiques utilisent le tableau à cases de réponse. Les nouveaux contenus sont des exercices d’entraînement originaux, non des reproductions de questions officielles.


## Ajouts V10.9.0

Six exercices originaux complètent les chapitres de géométrie plane et de statistiques. Les constructions exploitent le repère interactif déjà présent dans l’application ; les exercices statistiques utilisent le tableau à cases de réponse. Les nouveaux contenus sont des exercices d’entraînement originaux, non des reproductions de questions officielles.
