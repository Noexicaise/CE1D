## V15.12.0 — Fiabilisation de l’évaluation IA et du générateur de mathématiques

- Correction du parcours des examens blancs : les réponses construites ne peuvent plus obtenir de points par simple coche de critères.
- L’auto-évaluation critériée reste disponible comme outil réflexif, mais elle n’influence jamais le score.
- L’analyse IA est obligatoire avant de passer à la question suivante ; son estimation plafonnée au barème est utilisée dans le résultat. Une modification ultérieure de la réponse invalide l’estimation et impose une nouvelle analyse.
- Les scores IA sont conservés dans le brouillon local de l’examen pour permettre une reprise cohérente. Les réponses et indices de question sont capturés au lancement de l’appel afin qu’une réponse tardive ne soit jamais attribuée à une autre question ou à un texte modifié. En cas d’indisponibilité de Supabase/OpenAI, la question ne peut pas être validée.
- Rectification de taxonomie : les 22 questions du chapitre Fractions sont classées dans « Grandeurs » (G2), conformément aux guides officiels de correction 2025 et 2026, et non dans « Nombres ».
- Ajout d’un calcul rédigé original de 2 points, sans calculatrice, avec étapes visibles, imposé dans le livret 1 de l’examen long.
- Livret 1 limité aux chapitres Nombres et Calcul, avec 5 questions, sans calculatrice et sous le plafond de 15 % du barème de l’examen.
- La sélection des 36 autres questions utilise les cibles officielles pondérées par points ; la fonction de sélection a été corrigée pour ne pas soustraire deux fois le barème initial du livret 1.
- Ajout d’une pénalité de sélection pour les modèles de consignes redondants (normalisation des nombres et de la ponctuation) afin d’éviter deux variantes quasi identiques dans un même examen.
- Banque : 835 exercices, dont 258 en mathématiques. Rapport : `AUDIT_GENERATEUR_MATHS_ET_EVALUATION_IA_V15.12.0.md`.

## V15.11.0 — Générateur d’examens blancs de mathématiques conforme au format 2024–2026

- Structuration du format long en 3 livrets de 5, 16 et 20 questions.
- Livret 1 réservé au domaine Nombres, calculatrice interdite, plafond de 15 % du barème prévisionnel.
- Livrets 2 et 3 : calculatrice autorisée et sélection pondérée par points selon les proportions officielles 2025–2026 : Nombres 40,8 %, Solides et figures 30 %, Grandeurs 13,8 %, Traitement de données 15,4 %.
- Ajout d’une normalisation de la taxonomie pour les questions dont le domaine officiel n’est renseigné que dans les champs historiques.
- Priorité de sélection légère aux sources récentes selon la pondération 2026 > 2025 > 2024 > 2023 > 2022, sans sacrifier la représentativité par domaine.
- Mise à jour de la consigne de l’examen blanc et conservation des historiques complets.

## V15.9.0 — Analyse IA comme estimation des réponses construites

- L’ancienne « auto-correction guidée » devient une auto-évaluation informative : cocher un critère ne rapporte plus de point.
- Pour les questions `written`, l’analyse IA est obligatoire avant validation et l’estimation produite est celle enregistrée dans le résultat de l’exercice.
- En cas d’indisponibilité de Supabase/OpenAI ou d’absence de session parent, aucun point n’est attribué à la question ; l’élève peut réessayer.
- Le score calculé côté serveur correspond à la somme des points attribués aux critères, chacun plafonné à son maximum ; tout critère omis est ramené à zéro.
- Les questions à correction déterministe ne sont pas modifiées. Les productions écrites déjà corrigées par IA conservent leur flux dédié.
- Aucune banque de questions, réponse attendue, barème ou progression historique n’est supprimé.

## V15.8.0 — Audit pondéré des mathématiques et produits remarquables

- Confrontation des sujets et guides de passation/correction 2023–2026, avec pondération dégressive des sessions.
- Confirmation par les guides 2025 et 2026 de la répartition officielle des points : Nombres 53/130 (40,8 %), Solides et figures 39/130 (30 %), Grandeurs 18/130 (13,8 %), Traitement de données 20/130 (15,4 %).
- Audit quantifié de la banque existante par domaine, sur la base des points d'exercices.
- Ajout de deux exercices originaux sur les produits remarquables, notion explicitement évaluée dans le CE1D 2026, livret 2, question 17.
- Mise à jour du contrôle qualité pour 834 exercices au total, dont 257 en mathématiques.
- Le générateur d'examen long n'est pas encore rééquilibré ; ce chantier est explicitement documenté pour la suite.
- Aucun autre exercice, profil ou historique de progression n'est modifié.

## V15.7.0 — Pondération temporelle des épreuves officielles

- Formalise une pondération dégressive commune aux audits pédagogiques : 2026 = 40 %, 2025 = 30 %, 2024 = 15 %, 2023 = 10 %, 2022 = 5 %.
- Le référentiel officiel applicable à 2027 demeure la source normative prioritaire ; la pondération des sujets mesure la pertinence et la récurrence observées, sans déclarer obsolète une notion absente d’une session.
- Distingue l’évolution des notions, des formats de passation, des consignes et des critères de correction.
- Documente la transition en mathématiques : deux blocs de 100 minutes en 2022–2023 ; trois blocs de 15, 85 et 100 minutes en 2024–2026, avec un premier livret « Nombres » représentant au maximum 15 % des points et sans calculatrice.
- Requalifie la conclusion « identités remarquables » de V15.6.0 en signal historique à vérifier dans les sujets récents et le référentiel avant d’ajouter des exercices.
- Aucun exercice, corrigé, barème, profil ou historique de progression n’est modifié.

## V15.6.0 — Confrontation au corrigé officiel de mathématiques 2022

- Analyse du guide officiel de passation et des grilles de correction 2022 (notamment pp. 7–8 et 20–31).
- Clarification documentaire : le format 2022 comporte deux blocs de 100 minutes (calculatrice interdite au bloc 1, autorisée au bloc 2) ; il est distinct du format 2026 à trois livrets.
- Cartographie des attendus 2022 vers les neuf chapitres de mathématiques de la banque.
- Identification d'une lacune pédagogique prioritaire : les identités remarquables (carré d'une somme/différence et différence de deux carrés) ne sont pas explicitement entraînées dans la banque actuelle.
- Formalisation des exigences de correction : méthodes équivalentes, crédits partiels, démarche distincte du résultat, constructions évaluées sur le concept et erreurs non pénalisées en cascade.
- Ajout du rapport `AUDIT_CE1D_MATH_2022_CONFRONTATION_V15.6.0.md`.
- Aucun exercice, corrigé, barème, profil ou historique de progression n'est modifié dans cette version d'audit.

# Journal des modifications — Cap-CE1D 2027

## V15.10.0 — Suppression du quota quotidien IA
- Suppression du plafond applicatif de 10 analyses IA par jour et par compte.
- Retrait de l’appel RPC PostgreSQL `consume_correct_writing_quota` et de la dépendance à `SUPABASE_SERVICE_ROLE_KEY`.
- Conservation de l’authentification parent Supabase, du CORS strict et de la clé OpenAI côté serveur.
- Les limites d’utilisation et la facturation relèvent désormais du compte OpenAI.
- La migration SQL historique du quota reste archivée mais n’est plus requise ni appelée.


## V15.5.0 — Fiabilisation des QCM, examens et correction IA

- Mélange des propositions QCM à l’affichage en conservant les indices sources pour la correction ; exceptions explicites pour les options composées de lettres et les propositions « Elles sont égales » / « Aucune de ces réponses ».
- Correction des deux QCM ambigus sur la simplification de 12/18 et le produit 2/3 × 3/5, avec consigne de donner le résultat irréductible.
- Normalisation des réponses textuelles renforcée et tolérance lexicale prudente pour les explications longues, en complément des réponses alternatives déjà déclarées.
- Sauvegarde locale de l’examen en cours par profil, restauration de l’épreuve, des réponses et des critères d’auto-évaluation ; avertissement avant de quitter la page et confirmation avant d’écraser un brouillon.
- Enregistrement du service worker sur HTTPS et versionnement du cache PWA.
- Renforcement de `correct-writing` : CORS strict via `APP_ORIGIN`, quota journalier atomique par utilisateur, identifiants stables des critères dans les sorties structurées.
- Ajout de la migration SQL de quota et du script automatisé de contrôle qualité pré-livraison.
- Aucun reset de progression ni changement des données de profil ; banque maintenue à 832 exercices.

## V15.4.0 — Affinage qualitatif des correspondances par compétence

- Revue qualitative des 202 questions qui utilisaient encore une correspondance générique par compétence dans la V15.3.0 ; 23 cibles ont été affinées et 179 conservées.
- Ajout de 23 exceptions éditoriales ciblées dans la compréhension de lecture, la conjugaison, la rédaction, l’organisation des textes, la proportionnalité et la matière.
- Corrections notables : accords du participe passé vers la section dédiée, passé composé vers les temps composés, séparation des mélanges vers les techniques de séparation, et questions documentaires vers les sections consacrées aux supports.
- Les correspondances restantes par compétence sont conservées lorsqu’elles correspondent bien à la notion évaluée ; elles ne sont pas transformées artificiellement en règles individuelles.
- Aucun énoncé, choix de réponse, corrigé, réponse attendue, barème, identifiant, profil, donnée Supabase ou donnée de progression n’est modifié.
- README, pied de page, VERSION.txt, manifeste et cache du service worker alignés sur 15.4.0.
- Rapport : `AUDIT_QUALITATIF_COMPETENCES_V15.4.0.md`.


## V15.3.0 — Audit transversal des liens de remédiation et alignement GPT-6 Luna

- Audit exécuté sur les 832 exercices des 35 chapitres : chaque question obtient une cible de section valide ; aucun index hors limites et aucun repli générique vers la première section ne subsistent.
- Ajout de 66 corrections éditoriales question par question : 54 correspondances par compétence affinées, 9 anciens retours par défaut corrigés et 3 règles contextuelles remplacées.
- Conservation des 222 correspondances explicites et des règles contextuelles existantes, sauf les exceptions documentées.
- Modèle OpenAI par défaut de `correct-writing` aligné sur `gpt-6-luna`, avec surcharge possible par `OPENAI_MODEL`.
- Ajout du réglage facultatif `OPENAI_REASONING_EFFORT` (défaut `medium`). Pour GPT-6, la requête Responses utilise `reasoning.effort` et n'envoie pas `temperature` ; les autres modèles configurés conservent le réglage historique.
- Aucune consigne, réponse attendue, correction, grille, barème, identifiant, donnée Supabase ou donnée de progression n'est modifié.
- Contrôles statiques des correspondances, des index et des métadonnées de version. Déploiement Supabase et test navigateur réel encore requis.
- Rapport : `AUDIT_TRANSVERSAL_CARTOGRAPHIE_V15.3.0.md`.


## V15.2.0 — Migration IA vers OpenAI et cartographie éditoriale ciblée

- Migration réelle de la fonction Supabase `correct-writing` de Gemini vers l’API OpenAI Responses ; clé serveur `OPENAI_API_KEY`, modèle configurable `OPENAI_MODEL` (défaut `gpt-4.1-mini`).
- Sortie JSON structurée avec schéma strict ; contrôles de session parent conservés, clé API maintenue côté serveur, absence de stockage de la réponse côté API (`store: false`).
- Mise à jour des avertissements de consentement dans l’application : fournisseur OpenAI, rôle de Supabase, absence d’utilisation par défaut pour l’entraînement et information sur la rétention standard possible des journaux de contrôle des abus.
- Mise à jour du guide Supabase : secret `OPENAI_API_KEY`, déploiement de la fonction Edge et suppression possible de l’ancien secret Gemini après validation.
- Revue éditoriale question par question et correspondances explicites pour les 24 exercices de calcul numérique, 22 exercices de fractions, 30 exercices d’écoute et 30 exercices d’interaction en néerlandais.
- Les 832 exercices, les corrigés, les barèmes, les profils et la progression sont conservés ; aucune migration SQL ni réinitialisation de données.
- Contrôles statiques et tests de cohérence effectués ; le déploiement Supabase et les essais API réels restent à effectuer dans le projet du propriétaire.


## V15.1.0 — Affinage de la cartographie mathématiques et néerlandais

- Ajout de règles de ciblage par sous-notion dans les neuf chapitres de mathématiques : numération, calcul, algèbre, géométrie, solides, grandeurs, fractions, statistiques et probabilités.
- Renforcement du ciblage dans les dix chapitres de néerlandais : conjugaison, vocabulaire, ordre des mots, lecture, écriture, écoute, documents du quotidien, production écrite, expression orale et interaction.
- Les règles de chapitre sont évaluées avant le repli sur la compétence, afin de choisir une section de cours plus proche de la consigne.
- Contrôle automatisé : 210/255 questions de mathématiques (82,4 %) et 172/226 questions de néerlandais (76,1 %) sont reconnues directement par les règles de sous-notion ; les autres utilisent leur correspondance de compétence existante.
- Contrôle de toutes les cibles calculées : aucun index négatif ou supérieur au nombre de sections du cours.
- Aucun énoncé, réponse, barème, profil ou historique de progression n'est modifié.

## V15.0.0 — Cartographie pédagogique affinée
- Ajout de 116 correspondances explicites question → section de cours pour les chapitres de grammaire et d’orthographe en français, ainsi que pour le vivant, l’énergie et le corps humain en sciences.
- Les correspondances sont établies à partir du contenu réel des consignes et des sections disponibles, plutôt que d’une compétence trop large partagée par plusieurs sous-notions.
- Les règles de cartographie existantes restent actives pour les autres 716 questions ; aucune question, réponse attendue, grille ou barème n’est modifié.
- Ajout d’un rapport d’audit listant les choix de section et les limites à contrôler en situation.
- Conservation des indices progressifs, de l’analyse IA des grilles d’auto-correction, de la correction IA des productions écrites, des cartes de réussite et du correctif de navigation V14.8.1.


## V14.9.0 — Audit approfondi des indices et cartographie des notions

- Refonte des indices génériques : conseils différenciés par matière, type d’exercice et compétence.
- Ajout d’un deuxième niveau d’indice progressif, affiché à la demande et conçu pour guider sans donner la réponse.
- Cartographie des compétences vers les sections précises des leçons ; le bouton de remédiation cible désormais une section stable plutôt qu’un simple rapprochement lexical.
- Ajout d’ancres de section dans le rendu du cours pour fiabiliser le défilement et la mise en évidence.
- Conservation de l’analyse IA des grilles d’auto-correction, de la correction IA des écrits et des correctifs de navigation V14.8.1.
- Aucun changement des réponses attendues, barèmes, profils, tentatives ou réussites.


## V14.8.1 — Correction du fil d’Ariane
- Corrige le changement de matière depuis le fil d’Ariane : la vue activité est masquée avant de réactiver le portail des matières, évitant la réactivation involontaire de la page activité et l’écran blanc.
- Corrige le bouton « Toutes les matières » pour revenir explicitement au portail des matières.
- Le retour aux chapitres utilise désormais le même parcours de navigation sécurisé.


## V14.8.0 — Analyse IA des réponses, indices et cartes de réussite
- Ajout d'une analyse IA facultative aux 153 exercices de production/réponse construite disposant déjà d'une grille d'auto-correction (français, mathématiques, sciences et néerlandais). L'IA examine chaque critère, cite les éléments observés dans la réponse et propose une estimation indicative ; elle ne coche pas la grille à la place de l'élève.
- Extension du service Supabase `correct-writing` avec un mode d'analyse de barème, sans créer de fonction parallèle. Authentification parent, consentement explicite, avertissement de confidentialité et maintien de l'IA de correction des productions écrites conservés.
- Amélioration du repérage des indices génériques : les formulations trop générales identifiées dans la banque sont remplacées à l'affichage par des aides adaptées au type de question et à la matière. Les indices éditorialisés et déjà spécifiques restent prioritaires.
- Amélioration du lien exercice-cours : le retour vers la leçon tente désormais de faire défiler directement vers une section correspondant à la compétence de la question, avec mise en évidence visuelle ; à défaut de correspondance, la leçon du chapitre reste accessible.
- Harmonisation des cartes « Mes réussites » : hauteur minimale cohérente, grille étirée, contenu flexible, retours à la ligne maîtrisés et adaptation mobile.
- Banque de 832 exercices conservée ; aucune donnée de progression ni aucun profil n'est réinitialisé.
- Contrôles statiques effectués ; le déploiement de la fonction Supabase mise à jour reste nécessaire pour activer l'analyse IA sur l'environnement distant.

## V14.7.0 — Temps actif, indices et navigation
- Refonte du calcul du temps de révision : seules les pages « Mes matières » (leçon/exercice) et « Examens blancs » sont comptabilisées ; les menus et l'accueil sont exclus.
- Détection de l'inactivité après 90 secondes sans interaction et exclusion des périodes où l'onglet est masqué.
- Réinitialisation transparente des anciens compteurs de temps, qui mélangeaient navigation et activité pédagogique et ne pouvaient pas être ventilés rétroactivement.
- Ajout d'un fil d'Ariane avec sélection directe de matière et de chapitre dans les leçons et exercices.
- Ajout d'un accès au cours lié à l'exercice, avec sauvegarde de la session pour permettre la reprise.
- Aides méthodologiques rendues plus précises selon le type de question et la matière lorsque l'indice enregistré était générique.
- Consignes supplémentaires pour les exercices de néerlandais et libellés de réponse adaptés à la langue et au type de tâche.
- Audit des six questions de mise en ordre : toutes les séquences du référentiel sont cohérentes ; aucune inversion certaine identifiée dans les données V14.6.0.
- Conservation de la banque de 832 exercices et du moteur de réussites.


## V14.6.0 — Audit fonctionnel et restauration du socle de progression
- Correction critique : restauration des fonctions de chargement/sauvegarde de progression, profils élèves, identité, temps de session et statistiques qui étaient absentes de V14.5.0.
- Conservation du moteur de synchronisation Supabase et des parcours d'authentification parent/élève.
- Correction de l'identifiant de matière utilisé dans le résumé des badges élève : `sci` pour Sciences.
- Vérification statique des trois scripts JavaScript, des fonctions essentielles et des métadonnées de version.
- Aucun historique ni aucune donnée Supabase supprimé.


## V14.5.0 — Audit transversal des réussites et restauration du moteur

- Audit transversal des quatre matières, des 35 chapitres et des 832 exercices.
- Détection et correction d'une régression technique dans le script principal héritée de l'archive V14.4.0 : littéral `DATA` non terminé, fragment de fonction orphelin et fonctions/constantes transversales absentes.
- Restauration des constantes `SUBJECT_KEYS`, `LABELS`, `ICONS` et des fonctions `defaultAchievementCriteria()`, `getAchievementCriteria()` et `renderStudentFeatures()`.
- Conservation du moteur actuel de suivi par compétence, des critères personnalisables, des validations humaines et des badges V14.2.0.
- Correction du compteur de l'audit parent : les unités suivies (compétences ou chapitres globaux) sont désormais distinguées du nombre de chapitres désactivés ; le compteur ne pouvait plus devenir négatif.
- Aucun changement des seuils de réussite (75 % / 85 %), du nombre minimal de tentatives (2 / 3), de la pondération ou de la logique de validation humaine.
- Aucune suppression de progression ni de données Supabase.
- Vérification syntaxique des trois scripts JavaScript intégrés, parsing de la banque de données, effectifs et intégrité de l'archive.

# V14.4.0 – Audit des réussites en néerlandais

- Audit des 226 exercices répartis dans les dix chapitres de néerlandais.
- Activation du suivi par compétence dans `lezen-a2` : compréhension de documents et prélèvement d'informations (15 questions) ; vocabulaire et repères fonctionnels (21 questions).
- Les neuf autres chapitres restent suivis globalement : effectifs trop réduits, compétences insuffisamment séparables ou évaluation orale nécessitant une validation humaine.
- Conservation de la validation humaine pour la production écrite et les compétences orales.
- Identifiants de compétence d'origine conservés dans `competencySourceId` ; anciennes tentatives génériques conservées sans répartition artificielle.
- Seuils, pondérations, minima de tentatives, badges et données Supabase inchangés.
- README, pied de page, manifeste, cache du service worker et VERSION.txt mis à jour.
- Rapport : `AUDIT_GRANULARITE_NEERLANDAIS_V14.4.0.md`.

# V14.2.0 – Harmonisation des badges de maîtrise et régularité

- Les badges « Connaisseur des chapitres » et « Maîtrise confirmée » comptent désormais des chapitres maîtrisés dans toutes les matières ; un chapitre à suivi par compétence compte uniquement si toutes ses compétences sont confirmées.
- Le badge « Sprint de révision » est remplacé par « Régularité hebdomadaire » : au moins quatre jours actifs dans une même semaine (du lundi au dimanche).
- Seuils, tentatives, pondération, validations humaines, progression, Supabase et correction IA inchangés.
- Rapport : `AUDIT_CORRECTIONS_BADGES_V14.2.0.md`.

# V14.1.0 – Audit transversal des réussites des quatre matières

- Audit du moteur de réussites sur 832 exercices et 35 chapitres.
- Vérification des seuils 75/85 %, des tentatives 2/3 et de la pondération 1-2-3.
- Audit des 41 badges intégrés : identification d'une sémantique imprécise pour les badges de maîtrise, de limites liées aux petits groupes et d'un badge de volume à revoir.
- Vérification des validations humaines et de la place formative de la correction IA.
- Aucune modification fonctionnelle, aucun seuil ou badge modifié, aucune donnée supprimée.
- Rapport : `AUDIT_TRANSVERSAL_REUSSITES_QUATRE_MATIERES_V14.1.0.md`.

# V14.0.0 – Audit transversal des compétences de français

- Consolidation des huit chapitres français et des 199 exercices.
- Confirmation de 23 compétences suivies dans six chapitres ; grammaire et orthographe restent suivies globalement.
- Mise en évidence des limites de mesure de la production écrite (cohésion et révision notamment) et de l'écoute sans audio natif.
- Clarification du fonctionnement des seuils, des tentatives pondérées et de la validation humaine.
- Confirmation : la correction IA est formative et son score indicatif n'est pas intégré au moteur des réussites.
- Aucun changement des exercices, critères, seuils, données ou intégrations.
- Rapport : `AUDIT_TRANSVERSAL_FRANCAIS_V14.0.0.md`.

# V13.9.0 – Audit de granularité du chapitre orthographe

- Audit des 23 exercices du chapitre français « Orthographe grammaticale, lexicale et ponctuation ».
- Décision de conserver le suivi global : les 21 exercices regroupables ne couvrent pas suffisamment la ponctuation et la négation, qui ne disposent chacune que d'un exercice.
- Aucun exercice, identifiant, réponse, barème ou historique de progression modifié.
- Module de correction IA, Supabase et chapitres déjà consolidés inchangés.
- Rapport : `AUDIT_GRANULARITE_ORTHOGRAPHE_FRANCAIS_V13.9.0.md`.

# V13.8.0 – Réussites par compétence en conjugaison et accords

- Audit des 23 exercices du chapitre français « Conjugaison, accords et système des temps ».
- Activation de trois compétences cohérentes (9 / 6 / 8 exercices) : formes verbales, valeurs/chronologie des temps, accords.
- Conservation de l'ancien identifiant de compétence dans `competencySourceId` ; aucune tentative historique générique n'est réattribuée artificiellement.
- Aucun changement au module de correction IA, à Supabase ou aux données de progression.
- Rapport : `AUDIT_GRANULARITE_CONJUGAISON_FRANCAIS_V13.8.0.md`.

# V13.7.0 – Audit de granularité du chapitre grammaire

- Audit des 23 exercices du chapitre français « Grammaire, classes et fonctions » (21 QCM, 1 réponse courte, 1 réponse construite).
- Décision de conserver le suivi global du chapitre : les sous-domaines fonctions, structure de phrase et ponctuation sont trop peu représentés pour une granularité fiable.
- Aucun exercice, identifiant, réponse, barème ou historique de progression supprimé ou déplacé.
- Aucun changement au module de correction IA ni aux chapitres déjà consolidés.
- Rapport : `AUDIT_GRANULARITE_GRAMMAIRE_FRANCAIS_V13.7.0.md`.

# V13.6.0 – Réussites par compétence en vocabulaire et lexique

- Audit des 15 exercices du chapitre français « Vocabulaire, lexique et intention des textes ».
- Répartition en trois compétences cohérentes (6 / 4 / 5 exercices) et activation du suivi granulaire.
- Clarification des frontières avec la lecture, l'organisation des textes et la production écrite.
- Correction IA existante documentée ; aucun changement apporté à son endpoint, à ses conditions d'accès ou au traitement des données.
- Tentatives génériques historiques conservées sans réattribution artificielle.
- Rapport : `AUDIT_GRANULARITE_VOCABULAIRE_FRANCAIS_V13.6.0.md`.

# V13.5.0 – Réussites par compétence en organisation des textes

- Audit des 15 exercices du chapitre français « Organisation et cohérence des textes ».
- Création de trois compétences cohérentes (5 / 6 / 4 exercices) et activation du suivi granulaire.
- Conservation des identifiants d'origine et des tentatives historiques.
- Précision documentaire sur la correction IA des écrits : score indicatif non intégré automatiquement aux tentatives ni aux réussites par compétence.
- Rapport : `AUDIT_GRANULARITE_ORGANISATION_FRANCAIS_V13.5.0.md`.

# V13.4.0 – Réussites par compétence en production écrite

- Audit des 35 exercices du chapitre de production écrite : 21 QCM et 14 productions avec barème critérié.
- Regroupement en cinq compétences rédactionnelles cohérentes (4 à 10 exercices par groupe).
- Activation du suivi des réussites par compétence, sur le même moteur que les autres chapitres déjà concernés.
- Conservation de la validation adulte obligatoire pour confirmer la réussite en production écrite.
- Conservation des anciennes tentatives génériques sans réattribution artificielle.
- Rapport : `AUDIT_GRANULARITE_PRODUCTION_ECRITE_V13.4.0.md`.

# V13.3.0 – Réussites par compétence en compréhension à l’écoute

- Audit des 30 questions du chapitre français « Compréhension à l’écoute ».
- Répartition en quatre compétences : prélèvement explicite (15), compréhension globale/intention (5), inférence/interprétation (5), stratégies et reformulation (5).
- Activation du suivi des réussites par compétence pour le chapitre `ecoute`.
- Limite documentée : les supports sont des scripts à faire lire, sans piste audio native intégrée.
- Identifiants génériques antérieurs conservés dans `competencySourceId` ; aucune conversion artificielle de l’historique.
- Aucun progrès, profil ou donnée Supabase supprimé.
- Rapport : `AUDIT_GRANULARITE_ECOUTE_FRANCAIS_V13.3.0.md`.

# V13.2.0 – Réussites par compétence en compréhension de lecture

- Audit du chapitre français « Comprendre un récit et un dossier documentaire » : 35 questions réparties en 5 compétences.
- Compétences suivies : informations explicites, inférences, justification par indices, cohérence du récit, analyse croisée de documents.
- Extension du moteur de réussites granulaires de mathématiques à la compréhension de lecture.
- Conservation des identifiants génériques d'origine dans `competencySourceId`.
- Les tentatives anciennes ne sont pas converties artificiellement ; aucun progrès ni profil n'a été supprimé.
- README enrichi : historique des versions et index des rapports conservés.
- Rapport : `AUDIT_GRANULARITE_LECTURE_FRANCAIS_V13.2.0.md`.

# V13.1.0 – Consolidation des réussites mathématiques

- Audit de la granularité V13.0.0 : plusieurs compétences étaient trop fragmentées, parfois limitées à une seule question.
- Regroupement des 255 questions des neuf chapitres en 23 compétences plus cohérentes ; aucune compétence ne repose sur une seule question.
- Conservation de l'identifiant source dans `competencySourceId` pour permettre la traçabilité des affectations.
- Maintien du calcul sur les trois dernières tentatives où la compétence est présente, avec pondérations 1, 2, 3 ; examens blancs exclus.
- Seuils 75 % / 85 %, minima 2 / 3 tentatives et réglages par chapitre conservés.
- Les résultats V13.0.0 ne sont pas convertis automatiquement vers les nouveaux groupes ; l'historique est conservé.
- Aucun historique, profil, progrès ou donnée Supabase supprimé.
- README enrichi avec l'historique des versions et le catalogue des 109 rapports antérieurs.
- Rapport : `AUDIT_CONSOLIDATION_COMPETENCES_MATHS_V13.1.0.md`.

# V13.0.0 – Réussites par compétence en mathématiques

- Les 255 activités de mathématiques sont désormais affectées à une compétence principale issue de leur taxonomie thématique.
- Les résultats d’entraînement sont suivis séparément par compétence, sur les trois dernières tentatives où cette compétence a réellement été évaluée.
- Les pondérations récentes 1, 2 et 3, le seuil 75/85 % et le minimum 2/3 tentatives sont conservés ; les paramètres restent réglables au niveau du chapitre et s’appliquent à ses compétences.
- Un chapitre de mathématiques n’est confirmé que lorsque toutes ses compétences sont confirmées. Les compétences non suffisamment évaluées restent « À confirmer ».
- L’audit parental affiche le détail des compétences mathématiques et l’espace élève liste les réussites individuelles.
- Les autres matières conservent le suivi actuel par chapitre.
- Les anciennes tentatives qui utilisent les identifiants génériques antérieurs ne sont pas artificiellement converties ; les nouvelles réussites se construisent avec les nouveaux entraînements.
- Aucun historique ni donnée Supabase n’a été supprimé ou réinitialisé.
- Rapport : `TRANSFORMATION_REUSSITES_MATHEMATIQUES_V13.0.0.md`.

# V12.9.0 – Audit de granularité des réussites

- Audit des 35 chapitres et des identifiants de compétence affectés aux questions.
- Mise en évidence de l’écart entre les résultats détaillés déjà enregistrés par `competencyId` et le calcul des réussites, encore agrégé au niveau du chapitre.
- Priorité de transformation : mathématiques, où plusieurs compétences distinctes existent déjà au sein d’un même chapitre ; puis français (lecture, écoute, rédaction) et démarche scientifique.
- Aucun exercice, seuil, badge, résultat, historique ou donnée Supabase modifié.
- Rapport : `AUDIT_GRANULARITE_REUSSITES_V12.9.0.md`.

# V12.5.0 – Absorption intestinale et circulation sanguine

- Transformation de `corps-q003` : le QCM générique sur le rôle du sang devient une réponse construite sur le trajet des nutriments.
- Ajout d'un schéma vectoriel de villosité intestinale, paroi et capillaire sanguin.
- Barème critérié de 4 points : digestion, absorption, entrée dans le sang, distribution aux cellules.
- Enrichissement des sections théoriques « Digestion et absorption » et « Respiration et circulation ».
- 23 activités conservées ; identifiant conservé ; aucune modification Supabase ni des autres matières.

# V12.4.0 – Système locomoteur et lecture de schéma

- Transformation de `corps-q014` : le QCM de restitution sur le squelette devient une réponse construite sur la flexion et l’extension du coude.
- Ajout d’un schéma vectoriel comparatif avec os, articulation, biceps et triceps.
- Barème critérié de 5 points couvrant articulation, muscles antagonistes, traction sur les os et commande nerveuse.
- Enrichissement de la théorie du système locomoteur.
- 23 activités conservées ; identifiant conservé ; aucune modification Supabase ni des autres matières.

# V12.3.0 – Dossier expérimental sur la digestion

- Transformation de `corps-var07` en activité construite de démarche scientifique sur la digestion de l’amidon.
- Dossier original avec trois tubes, un témoin sans amylase, des résultats observables et six critères de correction partielle.
- Ajout d’une méthode d’analyse d’expérience dans la théorie « Digestion et absorption ».
- 23 activités conservées ; identifiant `corps-var07` préservé.
- Aucun changement aux autres matières, chapitres ou données Supabase.
