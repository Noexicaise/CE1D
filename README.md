# Cap CE1D 2027

## V17.40.0
Ajout d’un reportage radiophonique original pour la compréhension à l’écoute : six QCM et une synthèse rédigée, avec lecture vocale française du navigateur et script masqué pendant l’exercice. La voix dépend de l’appareil et ne constitue pas un enregistrement officiel standardisé.

## V17.39.0 – Récit de fiction long français
Ajout d’un récit original de 1682 mots, accompagné de sept questions construites sur 30 points et de barèmes analytiques.

## V17.38.0 – Dossier documentaire long français
Ajout d’un dossier original de six documents (environ 1309 mots), accompagné de sept questions construites sur 12 points et d’un barème détaillé.


## V17.37.0
Ajout d’une tâche de production écrite longue de 35 points, alignée sur la structure de la grille CE1D Français 2026 : lisibilité, respect du genre et de l’intention, trois arguments développés, cohérence textuelle et maitrise de la langue.

## V17.36.0
Approfondissement du français : cinq nouvelles tâches de niveau 3 portant sur la lecture de dossiers, l’inférence, l’écoute, le courriel argumenté et le récit.

# V17.35.0 – Approfondissement du néerlandais

- Ajout de cinq tâches originales de niveau 3 : lecture croisée de deux documents, compréhension d’un message oral avec deux changements, courriel de proposition (70–90 mots), récit oral d’une expérience et interaction dans une maison de jeunes.
- Consignes et attentes rédigées en français ; supports et productions cibles conservés en néerlandais.
- Rubriques des productions écrites/orales totalisant exactement les points annoncés.
- Aucun contenu officiel reproduit ; les exercices sont originaux et leur alignement externe reste à vérifier avec les documents officiels.
- Banque néerlandaise : 226 → 231 questions.

## V17.34.0 — Parcours guidé du coach pédagogique
- Le coach quotidien propose trois étapes : réviser la théorie, réaliser cinq exercices et terminer par un défi adaptatif.
- Les actions réutilisent l'ouverture de leçon et le moteur d'exercices existants ; les séances courtes respectent le nombre de questions disponibles.
- Les actions restent indisponibles les jours non sélectionnés et après validation déclarative de la séance.
- Aucun score n'est ajouté par la validation ; aucun contenu officiel ni schéma Supabase n'est modifié.
- Contrôles statiques uniquement ; tests navigateur, mobile et synchronisation à effectuer.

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
- Nouveau tableau « Mon objectif CE1D » dans Mes progrès.
- Choix d'un volume hebdomadaire de 60 à 180 minutes et proposition de quatre séances réparties entre les matières.
- Priorisation indicative selon les résultats disponibles, avec repère de préparation de 60 %.
- Dates CE1D 2027 affichées comme calendrier de préparation à confirmer officiellement.
- Aucun changement de schéma Supabase ; tests navigateur et synchronisation à effectuer.

## V17.30.0 — Bilan intelligent des examens blancs
- Ajout dans « Mes progrès » d’une comparaison descriptive des deux dernières simulations, globalement et par matière lorsque les données sont comparables.
- Affichage d’une piste de révision à partir de la matière dont le résultat baisse le plus, sans inférer une compétence précise.
- Aucun changement du schéma Supabase ni des tentatives historiques.
- Tests navigateur, Supabase et correcteur IA à effectuer.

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


## Version 17.17.0
Intégration du sujet officiel CE1D Sciences 2022 : 14 questions, 100 points, deux livrets (64 et 36 points). Les supports originaux et critères du guide de correction sont inclus. Les vidéos des expériences annoncées pour les questions 3 et 12 ne figurent pas dans les PDF fournis.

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

## V17.13.0 — 10 décembre 2026
Intégration d’un mode d’examen officiel CE1D Sciences 2026 : 15 questions, deux livrets, 88 points, reproduction des pages originales du questionnaire, critères du guide de correction et évaluation IA des réponses construites. Les questions officielles sont isolées de la banque d’exercices originaux ; le générateur de simulations existant n’est pas modifié. Voir `AUDIT_INTEGRATION_CE1D_SCIENCES_2026_V17.13.0.md`.

## V17.12.0 — 10 décembre 2026
Ajustement du score du générateur long de mathématiques : le déficit de domaine est désormais signé, ce qui pénalise aussi les domaines déjà au-dessus de leur cible. Pondération revue à 55 % pour l'équilibre des domaines et 45 % pour les profils de tâches. Une simulation reproductible de 40 tirages confirme la stabilité du livret 1 ; elle montre toutefois que les écarts de domaines ne sont pas entièrement résolus. Voir `AUDIT_GENERATEUR_EXAMENS_MATHS_V17.12.0.md`.

## V17.11.0 — 10 décembre 2026
Correctif du livret 1 des examens blancs de mathématiques : sélection de cinq questions de Nombres sans calculatrice, avec priorité aux barèmes plus légers et filtre strict des politiques de calculatrice. Simulation déterministe de 40 examens ; profils de tâches proches des cibles 2026. Pieds de page imprimables synchronisés. Voir `AUDIT_GENERATEUR_EXAMENS_MATHS_V17.11.0.md`.

## V17.10.0 — 10 décembre 2026
Classification initiale et traçable des profils de tâches pour les 183 questions officielles de mathématiques qui n'en avaient pas. La méthode est fondée sur les consignes et verbes d'action ; elle est explicitement signalée comme une première classification à relire pédagogiquement. Voir `AUDIT_PROFILS_TACHES_MATHS_V17.10.0.md` et la matrice CSV.

## V17.9.0 — 10 décembre 2026
Le pool de secours du livret 1 respecte maintenant lui aussi les exclusions de l'historique. Audit des profils de tâches : 183 questions sur 489 n'ont pas encore de profil explicite et restent classées par défaut en « ressources » jusqu'à revue pédagogique. Voir `AUDIT_SELECTION_PROFILS_TACHES_MATHS_V17.9.0.md`.

## V17.8.0 — 10 décembre 2026\nCorrection d'une répétition possible dans le livret 1 : la question de calcul imposée est désormais soumise aux exclusions de l'historique des deux examens précédents. Rapport : `AUDIT_PASSATION_REPETITIONS_MATHS_V17.8.0.md`.\n\n## V17.7.0 — 10 décembre 2026
Simulation de 100 examens longs et rééquilibrage de la sélection par provenance officielle : cible de composition 2026 ×7, 2025 ×5, 2024 ×4, 2023 ×3, 2022 ×1, complétée par 21 questions originales/non datées. Voir `AUDIT_SIMULATION_GENERATEUR_MATHS_V17.7.0.md`.

## V17.6.0 — 10 décembre 2026
Fiabilisation de la pondération des sources officielles dans le générateur long de mathématiques : les métadonnées de période pédagogique ne suffisent plus à attribuer un rang annuel. Seules les questions dont la provenance officielle est attestée reçoivent la priorité 2026 ×5, 2025 ×4, 2024 ×3, 2023 ×2, 2022 ×1. Voir `AUDIT_PONDERATION_SOURCES_OFFICIELLES_V17.6.0.md`.

## V17.5.0 — 10 décembre 2026
Correctif du classement des questions officielles dans le générateur d’examens blancs de mathématiques. Les questions 2022–2023 utilisent des identifiants de chapitres plutôt que le libellé de domaine Socles attendu par le moteur ; une correspondance explicite évite leur exclusion silencieuse. Les 199 questions officielles 2022–2026 présentes dans la banque sont reconnues. Voir `AUDIT_GENERATEUR_MATHS_DOMAINES_OFFICIELS_V17.5.0.md`.

