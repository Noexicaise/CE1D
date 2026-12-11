## V17.40.0 — Reportage radiophonique pour la compréhension à l’écoute
- Ajout d’un reportage original sur le réaménagement d’une cour de collège (environ 350 mots).
- Six QCM et une synthèse rédigée sur 4 points ; compétences : compréhension globale, prélèvement, chronologie, causalité, point de vue, inférence et synthèse.
- Lecture vocale française via la synthèse vocale du navigateur ; deux écoutes maximum et script révélé après les écoutes en mode entraînement.
- Limite explicitée : voix et prosodie variables selon l’appareil ; ce support n’est pas un enregistrement audio officiel standardisé.

## V17.39.0 — Récit de fiction long français
- Ajout du récit original « La maison des heures perdues » (1682 mots), avec progression narrative en six parties.
- Sept questions de compréhension et d’interprétation, sur 30 points au total, avec barèmes détaillés.
- Évaluation de la chronologie, des inférences, des motivations, de la narration, du symbolisme et de la synthèse.
- Contenu original ; aucun extrait d’épreuve officielle reproduit.

## V17.38.0 – Dossier documentaire long français
- Ajout d’un dossier original de six documents, environ 1309 mots.
- Sept questions construites sur 12 points avec barème analytique.
- Entraînement à la lecture sélective, au croisement de sources et à l’interprétation de données.

# CHANGELOG

## V17.37.0 — Production écrite alignée sur la grille CE1D 2026
- Ajout d’un courriel critique de lecture original, 150 mots minimum, avec trois arguments développés en référence au récit.
- Barème de 35 points structuré selon les quatre catégories du guide de correction 2026 : lisibilité (1), respect du genre et de l’intention (14), cohérence textuelle (6), langue (14).
- Les critères détaillés totalisent exactement 35 points. La grille est une adaptation pédagogique, non une correction officielle.
- Aucun contenu officiel n’est reproduit ; le récit-support et la consigne sont originaux.

## V17.36.0 — Approfondissement du français
- Ajout de cinq tâches originales de niveau 3 : confrontation de documents, inférence littéraire justifiée, synthèse après écoute, courriel argumenté et récit narratif.
- Barèmes détaillés : 5, 4, 5, 15 et 15 points ; total des rubriques vérifié pour chaque tâche.
- Supports d’écoute et documents intégrés aux consignes ; consignes de travail en français.
- Aucun contenu officiel reproduit ; exercices originaux de préparation.

# V17.35.0 – Approfondissement du néerlandais

- Ajout de cinq tâches originales de niveau 3 : lecture croisée de deux documents, compréhension d’un message oral avec deux changements, courriel de proposition (70–90 mots), récit oral d’une expérience et interaction dans une maison de jeunes.
- Consignes et attentes rédigées en français ; supports et productions cibles conservés en néerlandais.
- Rubriques des productions écrites/orales totalisant exactement les points annoncés.
- Aucun contenu officiel reproduit ; les exercices sont originaux et leur alignement externe reste à vérifier avec les documents officiels.
- Banque néerlandaise : 226 → 231 questions.

## 17.34.0 — 2026-12-11
- Ajout du parcours guidé en trois étapes dans le coach quotidien : théorie, cinq exercices, défi adaptatif.
- Réutilisation des fonctions existantes `openChapter` et `startQuiz`.
- Maintien des garde-fous de disponibilité et de validation déclarative.

## V17.33.0 — Coach adaptatif et disponibilités
- L’élève peut définir ses jours disponibles ; le programme hebdomadaire répartit les séances sur ces jours, dans la limite de quatre propositions.
- Ajout d’un réglage d’énergie du jour (en forme, un peu fatigué, très fatigué) qui réduit la durée indicative de la séance sans modifier les scores.
- Si le jour courant n’est pas disponible, le coach indique le prochain jour choisi et désactive le démarrage/validation d’une séance ce jour-là.
- Les séances manquées ne sont pas cumulées : le programme reprend au prochain jour disponible pour éviter une surcharge.
- Réglages conservés dans les propriétés existantes de progression ; aucune migration Supabase.
- Contrôles statiques uniquement ; tests navigateur, mobile et synchronisation à effectuer.

## V17.32.0 — Coach quotidien
- Ajout d’une séance quotidienne proposée dans « Mon objectif CE1D », à partir de la matière présentant le résultat pondéré le plus faible ou non encore évaluée.
- Proposition d’un chapitre de cette matière moins travaillé dans les résultats d’exercices disponibles.
- Accès direct au chapitre depuis le coach et validation déclarative de la séance du jour.
- Enregistrement de la date, de la matière et du chapitre dans la progression existante ; aucune migration Supabase.
- La validation d’une séance ne modifie pas artificiellement les scores ni le statut de maîtrise d’une compétence.

## V17.31.0 — Objectif CE1D et programme hebdomadaire
- Ajout dans « Mes progrès » d'un objectif hebdomadaire configurable (60 à 180 minutes).
- Proposition d'un programme réparti sur quatre séances, orienté vers la matière présentant le résultat le plus faible ou non encore évaluée.
- Affichage des échéances de préparation CE1D 2027 et d'un compte à rebours avant la première épreuve écrite.
- Enregistrement du réglage dans la progression existante ; aucune migration Supabase.
- Les scores et le seuil de 60 % restent des repères descriptifs, sans prédiction de réussite.

## V17.30.0 — Bilan intelligent des examens blancs
- Ajout d’une comparaison des deux dernières simulations dans « Mes progrès » : tendance globale et écarts par matière lorsque les deux résultats existent.
- Ajout d’une suggestion de révision descriptive, sans présenter deux examens comme une prédiction.
- Aucun changement du schéma Supabase ou des données historiques.
- Contrôles statiques et archive à vérifier ; tests navigateur/Supabase/IA non réalisés.

## V17.29.0 — Tableau de bord des examens blancs côté élève
- Ajout dans « Mes progrès » d’un bilan des examens blancs, distinct des exercices quotidiens : nombre d’examens, dernier résultat, résultats cumulés par matière et huit dernières simulations.
- Affichage explicite du repère de préparation de 60 %, sans présenter les simulations comme une prédiction du résultat officiel.
- Les résultats sont calculés à partir des tentatives d’examen déjà enregistrées ; aucune migration Supabase ni modification de données historiques n’est nécessaire.
- Contrôles : syntaxe JavaScript intégrée et intégrité ZIP. Tests navigateur, synchronisation Supabase et correcteur IA non effectués.

## V17.28.0 — Révisions espacées Sciences
- Ajout d’un calendrier indicatif de révision par compétence Sciences, calculé depuis le dernier résultat de l’élève : 1, 3, 7 ou 14 jours selon le score.
- Ajout du tableau parent « Révisions espacées · Sciences », avec échéances, compétences à revoir et action de révision ciblée.
- Une révision lancée propose jusqu’à cinq questions associées à la compétence enregistrée ; les résultats rejoignent l’historique habituel.
- Les échéances sont recalculées depuis les tentatives conservées : aucune donnée de progression existante n’est supprimée ni migration Supabase requise.
- Contrôles : syntaxe JavaScript intégrée et intégrité ZIP. Tests navigateur, Supabase et correcteur IA non effectués.

## V17.27.0 — Deuxième chance ciblée
- Après une réponse incorrecte à une question à correction automatique, l’élève peut lancer immédiatement une question différente associée au même savoir-faire dans le chapitre courant.
- La question déjà traitée est exclue du nouveau tirage ; si aucune alternative n’existe, l’application explique pourquoi la reprise n’est pas proposée.
- La nouvelle tentative suit le parcours adaptatif et l’historique habituel. Les questions et les examens officiels ne sont pas modifiés.
- Contrôles : syntaxe JavaScript et intégrité ZIP. Tests navigateur, Supabase et IA non effectués.

## V17.26.0 — Remédiation adaptative ciblée en Sciences

- Ajout dans le rapport parent d’un accès direct à une courte séance de remédiation Sciences.
- Le moteur sélectionne le chapitre Sciences prioritaire à partir des résultats de compétences déjà suivis : compétences non encore évaluées d’abord, puis résultats les plus fragiles, avec prise en compte de la priorité pédagogique du chapitre.
- La séance propose jusqu’à cinq questions adaptatives du chapitre ciblé, sans modifier les examens blancs, les banques de questions ni les résultats historiques.
- Si aucun chapitre Sciences prioritaire n’est identifié, l’application affiche un message et ne lance pas de séance artificiellement.
- La sélection repose sur les compétences de chapitre suivies par l’application ; elle ne prétend pas diagnostiquer officiellement les codes C1–C17.
- Contrôles : syntaxe JavaScript des scripts intégrés et intégrité ZIP vérifiées. Pas de test navigateur, Supabase ou correcteur IA ; aucun déploiement GitHub Pages.

## V17.25.0 — Suivi des savoir-faire Sciences dans les examens blancs

- Enrichissement de l’historique des examens : chaque détail de question conserve désormais l’identifiant et le libellé de compétence disponibles dans les métadonnées, ainsi que le chapitre et le score obtenu. Les anciennes tentatives restent compatibles.
- Ajout au rapport parent d’un tableau Sciences qui rapproche les compétences présentes dans la banque des résultats réellement rencontrés dans les examens blancs terminés.
- Pour chaque savoir-faire reconnu : nombre de questions disponibles dans la banque, nombre de questions rencontrées, résultat pondéré par points et indication pédagogique (« À entraîner », « À renforcer » ou « En cours de consolidation »).
- Une compétence jamais rencontrée est explicitement indiquée « Pas encore évaluée » ; elle n’est pas assimilée à un échec ni à une maîtrise.
- L’analyse porte sur les examens blancs Sciences enregistrés à partir de cette version pour les détails par question. Les résultats agrégés déjà stockés dans les anciennes tentatives restent exploitables lorsqu’ils contiennent les identifiants de compétence.
- Contrôles : 197 questions Sciences, 34 identifiants de compétences distincts reconnus dans la banque, syntaxe des trois scripts intégrés vérifiée. Pas de test navigateur, Supabase, correcteur IA ni déploiement GitHub Pages.

## V17.25.0 — Suivi des savoir-faire Sciences dans les examens blancs

- Enrichissement de l’historique des examens : chaque détail de question conserve désormais l’identifiant et le libellé de compétence disponibles dans les métadonnées, ainsi que le chapitre et le score obtenu. Les anciennes tentatives restent compatibles.
- Ajout au rapport parent d’un tableau Sciences qui rapproche les compétences présentes dans la banque des résultats réellement rencontrés dans les examens blancs terminés.
- Pour chaque savoir-faire reconnu : nombre de questions disponibles dans la banque, nombre de questions rencontrées, résultat pondéré par points et indication pédagogique (« À entraîner », « À renforcer » ou « En cours de consolidation »).
- Une compétence jamais rencontrée est explicitement indiquée « Pas encore évaluée » ; elle n’est pas assimilée à un échec ni à une maîtrise.
- L’analyse porte sur les examens blancs Sciences enregistrés à partir de cette version pour les détails par question. Les résultats agrégés déjà stockés dans les anciennes tentatives restent exploitables lorsqu’ils contiennent les identifiants de compétence.
- Contrôles : 197 questions Sciences, 34 identifiants de compétences distincts reconnus dans la banque, syntaxe des trois scripts intégrés vérifiée. Pas de test navigateur, Supabase, correcteur IA ni déploiement GitHub Pages.

## V17.24.0 — Correction de l’inclusion des missions documentaires et audit de couverture Sciences

- Audit du contenu réel de la banque : les cinq missions de V17.22.0 étaient bien présentes (banque à 197 questions), mais elles ne portaient pas le préfixe `sci-mission-` utilisé par le filtre du générateur. Elles étaient donc absentes du tirage garanti de V17.23.0 malgré le compte rendu précédent.
- Correction : ajout d’un indicateur `taxonomy.missionDocumentary` aux cinq missions V17.22.0 et détection par cet indicateur ou par l’identifiant historique. Le générateur sélectionne désormais parmi les 15 missions originales V17.20–V17.22 et en intègre exactement une par simulation longue.
- Les cinq correspondances C1–C17 ajoutées aux métadonnées sont explicitement pédagogiques et indicatives ; elles ne sont pas présentées comme des codages officiels item par item.
- Audit comparatif : les quotas des quatre domaines scientifiques principaux (vivant + corps, énergie, matière, air-eau-sol) restent proches de la distribution des 65 questions des guides officiels 2022–2026. Environnement, démarche et histoire constituent des compléments du générateur, sans être artificiellement assimilés aux quatre domaines du tableau officiel.
- Simulation séquentielle de 20 000 examens : 15 missions disponibles, anti-répétition sur les deux examens précédents, une mission par examen et quotas par chapitre inchangés.
- Contrôles : 197 questions Sciences, 15 missions repérées, identifiants `taxonomy.id` présents, syntaxe JavaScript des trois scripts intégrés et intégrité ZIP vérifiées. Pas de test navigateur, Supabase, correcteur IA ni déploiement distant.

## V17.23.0 — Audit et fiabilisation du générateur de simulations Sciences

- Audit du générateur long Sciences : 30 questions par simulation, réparties selon les quotas fixes suivants : vivant 6, corps 5, énergie 9, matière 4, air-eau-sol 3, environnement 1, démarche scientifique 1 et histoire 1.
- Constat : l'équilibrage générique des formats et la pénalité de difficulté conduisaient à une probabilité pratiquement nulle de sélectionner les dix nouvelles missions documentaires V17.20–V17.22.
- Correction : chaque simulation Sciences longue inclut désormais exactement une mission documentaire originale choisie parmi les dix, en évitant autant que possible les missions présentes dans les deux examens précédents. Une question du même chapitre est remplacée, sans modifier le nombre de questions ni les quotas par chapitre.
- Simulation de contrôle sur 20 000 examens synthétiques : chaque mission a été sélectionnée dans environ 9,6 à 10,3 % des examens ; les quotas par chapitre restent inchangés. Cette simulation vérifie la logique de tirage, pas le rendu navigateur.
- Contrôles : 197 questions Sciences et 197 identifiants utilisés par examQuestionId ; syntaxe JavaScript et intégrité ZIP vérifiées. Pas de test navigateur, Supabase, correcteur IA ni déploiement distant.

## V17.22.0 — Troisième série de missions documentaires Sciences

- Ajout de cinq missions originales : séparation d’un mélange sable–sel–eau, chaînes alimentaires et sécheresse, calcul de consommation électrique, analyse de résultats expérimentaux sur la croissance végétale, et réduction/valorisation des déchets.
- Les cinq missions totalisent 29 points (5 + 6 + 6 + 6 + 6) et disposent chacune d’un barème détaillé.
- Banque Sciences : 192 → 197 questions. Les sujets officiels 2022–2026 restent séparés et inchangés.
- Contrôles : identifiants uniques, cohérence des barèmes, syntaxe JavaScript et intégrité ZIP. Pas de test navigateur, Supabase, correcteur IA ni déploiement distant.

## V17.21.0 — Deuxième série de missions documentaires Sciences

- Ajout de cinq tâches originales à réponse construite avec barèmes détaillés : conception d’un protocole expérimental, interprétation d’un tableau de chauffage, échanges gazeux pendant l’effort, infiltration de l’eau dans les sols et inventaire de biodiversité.
- Les cinq rubriques totalisent exactement le nombre de points annoncé (6 points chacune, soit 30 points).
- Les tâches sont intégrées aux chapitres Sciences existants et restent distinctes des épreuves officielles reproduites dans leurs modes dédiés.
- Les correspondances C2/C9/C11/C17 sont des associations pédagogiques indicatives, pas une attribution officielle de la Fédération Wallonie-Bruxelles.
- Contrôles effectués : structure JSON, unicité des identifiants, cohérence des barèmes, syntaxe JavaScript et intégrité ZIP. Pas de test navigateur, Supabase, correcteur IA ni déploiement distant.

## V17.20.0 — Première série de missions documentaires Sciences
- Ajout de cinq tâches originales multi-items, à réponses construites et barèmes totalisant 28 points : organigramme de tri, vecteur de force à l’échelle, diagnostic d’un circuit électrique, cycle de vie avec métamorphose et tableau de transformations énergétiques.
- Chaque tâche est rattachée à un chapitre Sciences, à des compétences et à des codes de savoir-faire des Socles à titre de correspondance pédagogique.
- Ces exercices sont des créations Cap CE1D, et non des questions officielles. Les sujets officiels 2022–2026 et leurs barèmes restent séparés et inchangés.
- Les cinq tâches entrent dans la banque d’entraînement et peuvent être sélectionnées par les examens blancs selon les règles de sélection existantes.
- Limite : les réponses construites sont évaluées par l’IA via le mécanisme existant; l’estimation reste indicative. Les vecteurs et organigrammes sont décrits textuellement, sans tracé interactif.


## V17.17.0 — CE1D Sciences officiel 2022
- Ajout du sujet officiel Sciences 2022 : 14 questions, 100 points, réparties en deux livrets (64 + 36 points ; 100 + 50 minutes).
- Intégration des pages originales du questionnaire (pages PDF 4–27 et 32–43) et des critères de correction du guide officiel.
- Conservation des sujets officiels 2023, 2024, 2025 et 2026 et des chapitres d’entraînement existants.
- Signalement explicite des deux supports vidéo annoncés en 2022 mais absents des PDF transmis (questions 3 et 12).

## V17.16.0 — CE1D Sciences officiel 2023

- Ajout du sujet officiel Sciences 2023 : 11 questions, 70 points, livret 1 (52 points, 100 min) et livret 2 (18 points, 50 min).
- Intégration des pages originales du questionnaire pour les questions 1 à 11 et des barèmes détaillés du guide officiel de correction.
- Conservation des sujets officiels 2024, 2025 et 2026 et des chapitres existants.
- Limite : la vidéo d’expérience mentionnée dans le guide de passation 2023 n’est pas fournie avec les PDF et n’est pas intégrée.

## V17.15.0 — Sujet officiel CE1D Sciences 2024

- Intégration du sujet officiel 2024 : 11 questions, 70 points, livret 1 (49 points, 100 min) et livret 2 (21 points, 50 min).
- Reproduction des pages officielles et intégration des critères détaillés du guide de correction fourni.
- Sujet 2024 indépendant des sujets officiels 2025 et 2026 et des chapitres Sciences préexistants.
- Correction IA indicative ; les graphiques, schémas et tableaux doivent être décrits dans la réponse textuelle.

## V17.14.0 — Sujet officiel CE1D Sciences 2025

- Intégration du sujet officiel 2025 : 14 questions, 92 points, deux livrets (100 min + 50 min).
- Reproduction des pages officielles avec les questions et intégration des critères détaillés du guide de correction.
- Sujet 2025 indépendant du sujet officiel 2026 et des chapitres de sciences existants.
- Les réponses construites sont évaluées par l’IA : score pédagogique indicatif, non officiel. Les schémas/graphes doivent être décrits textuellement.

## V17.13.0 — Sujet officiel CE1D Sciences 2026
- Ajout d’un mode dédié reproduisant les 15 questions officielles des deux livrets de Sciences 2026, dans l’ordre du sujet.
- Barème officiel respecté : 62 points au livret 1, 26 points au livret 2, soit 88 points.
- Intégration des pages originales du questionnaire (visuels, tableaux, schémas et graphiques) dans les questions correspondantes.
- Barèmes et critères du guide de correction repris question par question ; les réponses construites utilisent l’analyse IA existante, avec score indicatif et validation parentale requise.
- Passation chronométrée : 100 minutes pour le livret 1, pause non comptabilisée, 50 minutes pour le livret 2.
- Le générateur d’examens blancs originaux et les huit chapitres Sciences existants sont conservés sans modification de leur banque.
- Aucun changement au login, Supabase, comptes, badges ou progression.
- Rapport : `AUDIT_INTEGRATION_CE1D_SCIENCES_2026_V17.13.0.md`.

## V17.12.0 — Rééquilibrage du générateur mathématique
- Le score de domaine utilise désormais un déficit signé : une catégorie au-dessus de sa cible reçoit une pénalité au lieu de simplement perdre son bonus de déficit.
- Pondération ajustée à 55 % pour les domaines et 45 % pour les profils de tâches.
- Simulation déterministe de 40 examens : livret 1 complet dans les 40 tirages ; les répartitions par domaine restent perfectibles et sont documentées sans masquer les écarts.
- Aucun changement au login, Supabase, comptes, badges ou progressions.
- Rapport : `AUDIT_GENERATEUR_EXAMENS_MATHS_V17.12.0.md`.

## V17.11.0 — Générateur d’examens blancs : fiabilisation du livret 1
- Corrige les tirages où le livret 1 ne comportait que quatre questions à cause du plafond estimé et de l’ordre de priorité des critères.
- Priorise les questions de faible barème, puis le rang annuel, tout en maintenant la diversité des chapitres.
- Restreint le pool sans calculatrice aux métadonnées `mental`, `forbidden` et `not-authorized`.
- Simulation déterministe de 40 examens : cinq questions au livret 1 dans les 40 tirages ; aucun dépassement du plafond de 15 % dans cette simulation.
- Répartition moyenne des profils de tâches proche des cibles du guide 2026 ; les écarts de domaines restent identifiés pour une optimisation ultérieure.
- Pieds de page des carnets et bilans imprimables synchronisés en 17.11.0.
- Aucun changement au login, Supabase, comptes, badges ou progressions.
- Rapport : `AUDIT_GENERATEUR_EXAMENS_MATHS_V17.11.0.md`.

## V17.10.0 — Profils de tâches des questions officielles
- Ajout d'un profil `ce1dTaskProfile` à 183 questions officielles de mathématiques auparavant non classées.
- Ajout d'une matrice de traçabilité CSV et d'un rapport précisant la méthode et ses limites.
- Les profils totalisent exactement le barème de chaque question.
- Aucun changement aux comptes, login, Supabase, badges ou progressions.

## V17.9.0 — Exclusions et profils de tâches
- Correction du pool de secours du livret 1 : il utilise désormais le pool filtré par l'historique.
- Audit des profils : 183/489 questions sans `ce1dTaskProfile` explicite ; leur classification par défaut en ressources est signalée comme provisoire.
- Aucun changement au login, Supabase, comptes, badges ou progressions.

## V17.8.0 — Historique des examens et livret 1\n- La question imposée du livret 1 est maintenant choisie depuis le pool tenant compte des exclusions récentes.\n- Évite qu'une question réapparaisse malgré son exclusion par l'historique.\n- Les contraintes Nombres, calculatrice interdite et plafond de points restent inchangées.\n- Aucun changement au login, Supabase, comptes, badges ou progressions.\n\n## V17.7.0 — Simulation et rééquilibrage des examens blancs
- Simulation de 100 examens longs de mathématiques avec le moteur JavaScript réel.
- Ajout d'une cible de représentation par année/source pour éviter l'éviction des sessions 2022 et 2023.
- Répartition cible sur 41 questions : 21 originales/non datées, puis 1 (2022), 3 (2023), 4 (2024), 5 (2025), 7 (2026).
- Maintien de l'équilibrage des domaines, des tâches, des chapitres et des modèles.
- Aucun changement au login, à Supabase, aux comptes, badges ou progressions.
- Rapport : `AUDIT_SIMULATION_GENERATEUR_MATHS_V17.7.0.md`.

## V17.6.0 — Fiabilisation de la pondération des sources
- Priorité annuelle limitée aux questions dont la provenance officielle est attestée (`sourceType`, `officialSource` ou ID officiel).
- Évite qu'un contenu pédagogique général avec `sourcePeriod: 2022-2026` reçoive artificiellement le rang CE1D 2022.
- Inventaire actuel : 204 enregistrements officiels identifiés (2026: 9, 2025: 19, 2024: 72, 2023: 78, 2022: 26).
- Aucun changement au moteur de connexion, à Supabase, aux comptes, badges ou progressions.
- Rapport : `AUDIT_PONDERATION_SOURCES_OFFICIELLES_V17.6.0.md`.

## V17.5.0 — Correctif de classification des domaines officiels dans les examens blancs
- Correction de `mathSocleDomain()` : prise en compte de l’identifiant du chapitre pour classer les questions officielles 2022–2023 et les autres questions sans `socleDomain` explicite.
- Les 199 questions officielles 2022–2026 présentes dans la banque sont reconnues par les quatre domaines du générateur.
- Maintien de l’exclusion `practice-only`. Aucun changement du login, Supabase, des badges ou des progressions.
- Audit : `AUDIT_GENERATEUR_MATHS_DOMAINES_OFFICIELS_V17.5.0.md`.

