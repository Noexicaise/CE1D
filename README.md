# Cap-CE1D 2027 — V15.53.0

## V15.54.0 — Revue approfondie des défis de transfert mathématiques

- Revue des neuf défis, calculs et corrigés ; alternatives de résolution explicitées dans le rapport.
- Correction de la consigne du défi des solides : les deux cartons accueillent les 24 boîtes, mais un seul évite les emplacements inutilisés.
- Précision de l'arrondi au centième pour le calcul de la rampe.
- Consigne de calculatrice spécifique à chaque défi, visible avant la réponse.
- Réserves de programme explicites pour le PGCD et l'espérance probabiliste, à confirmer au regard des attendus CE1D 2027.
- Les défis ne sont toujours pas notés et ne déclenchent aucun appel IA. Les 858 questions restent inchangées.

## V15.53.0 — Défis de transfert en mathématiques

- Neuf défis originaux, un par chapitre de mathématiques, avec situations inédites, réponse libre, correction indicative et critères d'auto-vérification.
- Les réponses ne sont pas notées et n'alimentent pas les réussites ; les banques de questions et barèmes existants restent inchangés.
- Rapport : `AUDIT_DEFIS_TRANSFERT_MATHS_V15.53.0.md` ; contrôle : `scripts/audit-math-transfer-v15.53.0.py`.

## V15.52.0 — Parcours pédagogique des mathématiques en cinq étapes
- Ajout d’un parcours guidé dédié aux chapitres de mathématiques : Découvrir, Comprendre, S’entraîner, Vérifier et Transférer.
- Découvrir conduit à l’illustration et aux repères initiaux ; Comprendre conduit au cours et à l’exemple guidé.
- S’entraîner conserve le choix des sessions habituelles ; Vérifier propose une courte session de 5 questions tirées de la banque existante.
- Transférer était affiché comme étape en préparation, sans faux exercice ni validation artificielle ; les défis dédiés sont désormais ajoutés en V15.53.0.
- Aucun contenu de question, corrigé, barème, seuil de réussite, mécanisme de correction IA ou historique de progression n’était modifié.

## V15.51.0 — Audit de la classification pédagogique des mathématiques
- Revue individuelle des 281 questions mathématiques dans les 9 chapitres : consignes, réponses, difficulté, formats, aides et remédiations.
- Aucun reclassement arbitraire : les 281 items restent `practice`. L’étape d’une question ne peut pas être déduite de sa difficulté, de son format ou de son habillage ; elle dépend aussi du scénario d’activité (guidage, autonomie, conditions de vérification, nouveauté réelle).
- Recommandation : porter les étapes pédagogiques au niveau de l’activité/session, en conservant la compatibilité des métadonnées actuelles.
- Ajout du rapport, de la matrice exhaustive CSV et du script de contrôle.
- Aucun changement des questions, réponses, barèmes, seuils de réussite ou correction IA.
- Aucun appel API OpenAI/Supabase ; audit statique uniquement.

## V15.50.0
- Ajout de l’étape pédagogique « Transférer » dans la taxonomie et les parcours de chapitres.
- Pas de reclassement automatique des exercices : classification à confirmer individuellement.
- Schéma de taxonomie V1.1 et audit de progression pédagogique.

## V15.49.0 — Audit de la variété cognitive

- Analyse transversale des 858 questions et 79 compétences des quatre matières.
- 76 compétences sur 79 présentent plusieurs niveaux déclarés ; 12 compétences n’ont qu’un seul format technique déclaré.
- Les 858 questions sont étiquetées `practice` : la taxonomie ne distingue pas encore découverte, entraînement, réinvestissement et transfert.
- 24 paires de consignes lexicalement proches sont isolées pour revue humaine ; ce signal ne prouve pas qu’elles évaluent le même raisonnement.
- Priorités : enrichir les deux compétences mathématiques à deux questions, diversifier les tâches de justification/transfert et clarifier les étapes d’apprentissage.
- Aucun exercice, corrigé, barème ou compétence n’a été modifié.
- Rapport : `AUDIT_DIVERSITE_COGNITIVE_V15.49.0.md`.
- Profils par compétence : `validation/audit-diversite-cognitive-v15.49.0.csv`.
- Paires à examiner : `validation/paires-proches-v15.49.0.csv`.
- Contrôle : `scripts/audit-cognitive-diversity-v15.49.0.py`.
- Aucun appel API OpenAI/Supabase ; audit statique uniquement.

## V15.48.0 — Audit transversal des compétences et de la maîtrise

- Audit des quatre matières : 858 questions, 35 chapitres, 79 identifiants de compétence.
- Aucun identifiant de question manquant ou dupliqué, aucun singleton, aucune répétition exacte de prompt au sein d’une même compétence.
- Correction : le contrôle des deux questions distinctes porte maintenant sur les trois tentatives les plus récentes, la même fenêtre que la moyenne de maîtrise.
- Seuils internes inchangés : 75/85 % et 2/3 tentatives. Aucun contenu d’exercice ou barème modifié.
- Rapport : `AUDIT_TRANSVERSAL_COMPETENCES_REUSSITES_V15.48.0.md`.
- Matrice : `validation/audit-transversal-competences-v15.48.0.csv`.
- Contrôle : `scripts/audit-transversal-competencies-v15.48.0.py`.
- Aucun appel API OpenAI/Supabase ; audit statique uniquement.

## V15.47.0 — Correspondance des compétences de sciences

- Audit de 152 questions, 8 chapitres et 18 identifiants de compétence.
- Matrice de correspondance fonctionnelle avec les six domaines des Socles et les familles Appréhender, Investiguer et Structurer.
- Déséquilibres de couverture signalés, sans fusion automatique des compétences.
- Aucun contenu d'exercice, barème ou critère IA modifié.
- Rapport : `AUDIT_CORRESPONDANCE_COMPETENCES_SCIENCES_V15.47.0.md`.
- Matrice : `validation/correspondance-competences-sciences-v15.47.0.csv`.
- Contrôle : `scripts/audit-science-competency-crosswalk-v15.47.0.py`.

## V15.47.0 — Correspondance des compétences de français

- Audit de la taxonomie de français : 199 questions, 8 chapitres et 25 identifiants de compétence.
- Matrice de correspondance fonctionnelle avec les familles officielles lecture, écoute et écriture.
- Aucun singleton ; les compétences de grammaire et d'orthographe restent trop larges pour un suivi fin et sont signalées sans migration risquée.
- Aucun exercice, réponse, barème ou critère IA modifié.
- Rapport : `AUDIT_CORRESPONDANCE_COMPETENCES_FRANCAIS_V15.46.0.md`.
- Matrice : `validation/correspondance-competences-francais-v15.46.0.csv`.
- Contrôle : `scripts/audit-french-competency-crosswalk-v15.46.0.py`.

## Nouveautés V15.46.0
- Les 25 compétences mathématiques internes sont rapprochées des rubriques du Socle (N1/N2/N3, FS1/FS2/FS3, G1/G2, T).
- Sept sous-compétences auparavant isolées sont regroupées dans leur compétence parente, tout en conservant leur libellé spécifique par question.
- Les probabilités restent à confirmer par les consignes officielles applicables au CE1D 2027.
- Aucune question, réponse ni aucun barème n'a été modifié.

## Nouveautés V15.44.0
- Une compétence exige au moins deux questions distinctes et plusieurs tentatives pour être confirmée.
- Les identifiants de question sont conservés dans les réponses afin de contrôler la diversité des preuves.
- Les compétences dont la banque ne contient qu’une question sont signalées comme non certifiables automatiquement.
- L’alignement exact aux référentiels officiels reste à valider avec les documents de référence.

## Nouveautés V15.43.0
- Les réussites comptent désormais les questions réellement terminées (une séance peut en contenir plusieurs).
- Les moyennes de badges sont pondérées par les points possibles et obtenus ; les points partiels de correction IA sont inclus.
- Les critères de maîtrise des compétences restent distincts des badges de motivation et ne reposent pas sur l’autoévaluation.

## Nouveautés V15.42.0
- Renforcement du prompt de correction IA des réponses rédigées en français : anti-double pénalisation, séparation contenu/langue, réponses alternatives et neutralité sur la longueur si le barème ne la note pas.
- Audit statique du traitement serveur : critères inconnus/dupliqués, critères omis, plafonds et recalcul du score.
- Ajout de six scénarios de référence non exécutés sur le modèle.
- Aucun changement des questions, réponses de référence ou barèmes.
- Aucun appel API OpenAI/Supabase.

## Nouveautés V15.41.0
- Audit des 24 questions françaises à réponse construite et de leurs 106 critères (153 points).
- Revue des 35 exercices de compréhension de lecture.
- Trois consignes de production avec longueur chiffrée signalées : la longueur n'est pas explicitement isolée dans leur barème ; arbitrage enseignant requis avant toute modification.
- Ajout du rapport d'audit et de la matrice détaillée de validation humaine.
- Aucun changement des points ni des réponses de référence ; aucun appel API OpenAI/Supabase.


## Nouveautés V15.36.0

## Nouveautés V15.37.0

## Nouveautés V15.38.0

## Nouveautés V15.39.0

## Nouveautés V15.40.0
- Audit approfondi des 39 questions de sciences à réponse construite et de leurs 170 critères.
- Précision du critère d'explication d'un biais expérimental dans `demarche-var07`.
- Précision du critère de croisement entre données de phosphates et comptage des larves dans `environnement-var03`.
- Ajout de `scripts/science-rubric-audit.py`, de la matrice `validation/audit-detaille-baremes-sciences-v15.40.0.csv` et du rapport `AUDIT_BAREMES_SCIENCES_V15.40.0.md`.
- Aucun appel API OpenAI/Supabase ; aucun test navigateur ou E2E.

- Audit approfondi des 44 questions de mathématiques à réponse construite et de leurs 156 critères.
- Précision du critère de vérification du dosage sirop/eau : contrôle de la somme et du rapport 3/8.
- Remplacement du critère vague d'interprétation statistique par les résultats et le contexte attendus.
- Ajout de `scripts/math-rubric-audit.py` et de la matrice détaillée `validation/audit-detaille-baremes-mathematiques-v15.39.0.csv`.
- Rapport : `AUDIT_BAREMES_MATHEMATIQUES_V15.39.0.md`.
- Aucun appel API OpenAI/Supabase ; aucun test navigateur ou E2E.

- Audit ciblé des 175 barèmes à réponse construite : 626 critères, sommes des points conformes aux totaux des questions.
- Précision de 15 critères génériques de production orale en néerlandais, pour expliciter l'information attendue selon chaque question.
- Acceptation explicite des formulations équivalentes et tolérance aux erreurs mineures qui ne gênent pas la compréhension ; aucune exigence de formulation exacte.
- Ajout de `scripts/rubric-quality-audit.py` (62/62 contrôles) et du rapport `AUDIT_QUALITE_BAREMES_REPONSES_CONSTRUITES_V15.38.0.md` couvrant les 175 barèmes et 626 critères.
- Aucun appel API OpenAI/Supabase ; aucune correction réelle ni test E2E.

- Pré-audit pédagogique des 14 cas de référence au regard des critères exacts.
- Trois propositions de notation rendues plus prudentes ; les critères composites ambigus restent à arbitrer.
- Grille humaine et synthèse d'audit actualisées.
- Bilan : 7 cas conformes, 4 conformes sous réserve, 3 à arbitrer.
- Aucun appel API OpenAI/Supabase.

- Extension à 14 cas du corpus de réponses de référence proposé, couvrant les quatre matières.
- Ajout d'une grille de validation humaine par critère et d'un guide de revue.
- Les annotations restent des propositions non validées ; elles ne modifient pas les notes en production.
- Aucun appel API OpenAI/Supabase.

La V15.34.0 ajoute un jeu de six réponses de référence proposées pour éprouver la correction IA sans appel API. Les annotations restent à valider par un enseignant.

## Nouveautés V15.35.0

- Grille de validation humaine `validation/grille-validation-humaine-correction-IA-v15.35.0.csv` : une ligne par critère, avec proposition, décision, note finale et commentaire enseignant.
- Guide `validation/GRILLE-VALIDATION-HUMAINE-V15.35.0.md` : consignes de revue et points de vigilance sur les critères composites.
- Les annotations sont des propositions non validées ; elles ne modifient pas les barèmes ni les notes attribuées par l'application.
- Aucun appel API effectué.

## Nouveautés V15.34.0

- Jeu de six réponses fictives alignées sur deux barèmes réels : PGCD et protocole scientifique d'isolation thermique.
- Cas couverts : méthode alternative, réponse partielle, résultat sans démarche, protocole alternatif, conditions expérimentales incomplètes et mots-clés sans raisonnement.
- Validation structurelle automatisée des maxima, totaux, critères et correspondances avec la banque.
- Annotations explicitement signalées comme propositions non encore validées par un enseignant.
- Aucun appel API effectué.

## Nouveautés V15.33.0

- Audit local des cas limites de notation IA : crédit partiel, critères omis, plafonds, doublons et identifiants inconnus.
- Scénarios fictifs adossés à des barèmes réels de mathématiques et de sciences.
- 22 contrôles statiques réussis ; aucun appel API effectué.
- La justesse sémantique du modèle n'est pas certifiée par cet audit.

## Nouveautés V15.32.0

- Renforcement du prompt de correction IA pour les réponses partielles, les méthodes alternatives et les raisonnements en plusieurs étapes.
- Prise en compte conditionnelle des unités et de la précision ; distinction entre résultat, démarche et justification.
- Maintien des consignes linguistiques A2- en néerlandais et des plafonds de points côté serveur.
- Audit statique uniquement : aucun crédit API consommé.

## Nouveautés V15.31.0

- Correction d'un défaut du prompt IA en mode `rubric` : les consignes linguistiques spécifiques à la matière étaient définies mais n'étaient pas intégrées au prompt système de ce mode.
- Le néerlandais bénéficie désormais explicitement du niveau CE1D A2- : retour pédagogique en français, exemples corrigés en néerlandais et absence d'exigences supérieures au niveau attendu.
- Ajout de `scripts/rubric-language-instruction-audit.py` pour vérifier que les consignes linguistiques sont effectivement injectées dans le prompt utilisé.
- Aucun énoncé, corrigé ni barème n'a été modifié.

## Nouveautés V15.30.0

- Correction d’un défaut dans les examens blancs : l’appel IA transmettait le barème et la réponse de l’élève, mais omettait le corrigé attendu et l’explication pédagogique.
- Alignement du parcours d’examen sur celui de l’entraînement : mode `rubric`, consigne, réponse, barème, maximum, matière, corrigé, explication et langue.
- Conservation du routage néerlandais (`nl`) et des plafonds de points par critère.
- Ajout de `scripts/written-ai-contract-audit.py` pour contrôler les champs transmis, leur consommation par le backend et les identifiants de critères.
- Aucun énoncé, corrigé ou barème de la banque n’a été modifié.

## Nouveautés V15.29.0

- Correction d’un défaut dans le parcours des examens blancs : la langue transmise au correcteur IA dépend désormais de la matière de la question (`nl` pour le néerlandais, `fr` pour les autres matières).
- Audit de 175 réponses construites : 24 en français, 44 en mathématiques, 39 en sciences et 68 en néerlandais.
- Vérification des 626 critères : aucun barème absent, aucun total de critères incohérent avec le maximum de la question, aucune description de critère vide et aucun point négatif.
- Ajout du script reproductible `scripts/written-rubric-audit.py`.
- Les réponses, barèmes et critères pédagogiques ne sont pas modifiés.

## Nouveautés V15.28.0


## Nouveautés V15.28.0

- Audit des familles d’exercices et des consignes répétitives sur les 858 questions.
- Clarification de quatre consignes néerlandaises : deux formulations génériques (« Kies de juiste zin ») et deux formulations identiques autour de « morgen » ont été rendues plus précises.
- Les exercices partageant une compétence restent conservés lorsqu’ils entraînent des contextes, des supports ou des réponses différents ; aucune suppression automatique sur la seule base d’une compétence commune.

## Nouveautés V15.27.0

- Pondération de sélection ajustée à 40 % pour l'équilibre des domaines et 60 % pour les profils de tâches.
- Audit statistique sur 500 simulations du format long de mathématiques.
- Répartition des tâches complexes et des justifications rapprochée des cibles du guide de référence, sans dégrader sensiblement les proportions par domaine.

## Nouveautés V15.26.0

- Exclusion des exercices `practice-only` dans les examens courts, les examens blancs complets et les sélections communes.
- Correction du mécanisme de secours, qui pouvait réintroduire des questions réservées à l'entraînement.
- Conservation de tous les exercices dans la banque d'entraînement.
- Audit du format long de mathématiques et confirmation de la correction IA obligatoire pour les réponses construites.

## Nouveautés V15.25.0

- Correction de 21 marqueurs `practice-only` manquants dans les métadonnées réellement lues par le générateur d'examens blancs.
- Les exercices originaux restent disponibles dans l'entraînement, mais sont exclus de la sélection des examens blancs.
- Aucun contenu, barème ou seuil de réussite modifié.

## Nouveautés V15.24.0

- Suivi détaillé des compétences désormais activé dans les 35 chapitres des quatre matières.
- Harmonisation du périmètre des réussites sans modifier les seuils ni les barèmes.
- Les chapitres avec une compétence globale restent suivis globalement ; aucune fausse granularité n'est créée.

## Nouveautés V15.23.0

- Audit transversal des compétences et réussites dans les quatre matières.
- Correction du calcul des réussites par compétence : pondération par points obtenus/possibles.
- Recalcul des anciennes tentatives à partir des réponses détaillées lorsqu'elles sont disponibles.
- Seuils et règles de validation conservés.

## Nouveautés V15.22.0

- Médiane : méthode explicite pour les séries de cardinal impair et pair.
- Comparaison moyenne/médiane et influence d'une valeur élevée.
- Distinction entre fréquence expérimentale et probabilité théorique.
- Trois exercices rédigés originaux avec barèmes critériés et correction IA.
- Exercices d'entraînement exclus de la sélection automatique des examens blancs.

## Nouveautés V15.21.0

- Équation avec parenthèses : transformation, résolution et vérification.
- Analyse d’une erreur fréquente de signe dans le développement de −2(3x − 5).
- Modélisation d’un énoncé qui impose de respecter l’ordre des opérations.
- Barèmes critériés, corrigés détaillés et profils de nature de tâche.
- Correction IA prévue pour les réponses rédigées ; auto-évaluation informative, sans attribution autonome de points.
- Aucun numéro de compétence des Socles n’est inventé lorsque le rattachement direct n’a pas été vérifié.
- Mise à jour du numéro de version, du pied de page, du manifeste et du cache du service worker.

## Nouveautés V15.17.0
- Audit des répétitions en géométrie plane, des constructions sur repère et des calculs de volumes.
- `solides-q029` devient une réponse construite : retrouver la hauteur d’eau à partir de 45 L et d’une base de 60 × 30 cm.
- Barème critérié de 3 points et analyse IA obligatoire via le parcours de réponses construites.
- Rapport : `AUDIT_GEOMETRIE_SOLIDES_GRANDEURS_V15.17.0.md`.

## Nouveautés V15.16.0
- Atelier A4 : triangle isocèle, parallélogramme, trapèze isocèle, aire/périmètre d’une allée et volume d’un prisme triangulaire.
- Corrigé adulte séparé avec étapes de construction, critères et calculs détaillés.
- Accès intégré aux chapitres Géométrie, Solides, Grandeurs et Fractions.
- Rapport : `AUDIT_CONSTRUCTIONS_MESURES_MATHS_V15.16.0.md`.

La V15.15.0 renforce les exercices de géométrie et de grandeurs à partir des tâches observées dans le guide officiel 2026. Deux réponses construites originales sont ajoutées : un raisonnement sur les angles formés par deux parallèles et une sécante, et une comparaison de deux offres à réductions successives. La question sur le théorème de Pythagore reste disponible comme approfondissement, mais n’entre plus dans les examens blancs, car cette notion n’est pas explicitement reprise dans la matrice des compétences CE1D 2026 consultée. La banque compte 841 exercices, dont 264 en mathématiques.

## Nouveautés V15.15.0
- Deux exercices originaux de 5 points avec critères explicites et analyse IA obligatoire.
- Renforcement du raisonnement géométrique et de la comparaison de prix après réductions.
- Exclusion des examens blancs du seul exercice Pythagore identifié comme approfondissement non explicite dans la matrice 2026, tout en le conservant en entraînement.
- Rapport : `AUDIT_GEOMETRIE_GRANDEURS_MATHS_V15.15.0.md`.


La V15.14.0 renforce la justification et l’argumentation en mathématiques. Quatre réponses construites originales (une par domaine) ont été ajoutées, avec barème critérié et analyse IA obligatoire. Elles enrichissent le stock de tâches de justification sans confondre nature pédagogique et format technique. La banque compte désormais 839 exercices, dont 262 en mathématiques.

## Nouveautés V15.14.0
- Ajout de quatre questions originales de justification, une par domaine mathématique.
- Barème critérié de 2 points par question ; profil CE1D entièrement affecté à la justification/argumentation.
- Les questions passent par le parcours IA obligatoire ; l’auto-évaluation informative ne contribue pas au score.
- Rapport : `AUDIT_JUSTIFICATION_ARGUMENTATION_MATHS_V15.14.0.md`.


La V15.13.0 cartographie les 258 questions de mathématiques selon les quatre natures de tâches du guide officiel 2026 : ressources, tâches simples, tâches complexes et justification/argumentation. Le générateur d’examens blancs tient compte de cette ventilation par points, indépendamment du format technique des questions.

## Nouveautés V15.13.0
- Profils de tâches ventilés par points, une question pouvant combiner plusieurs catégories.
- Pondération du générateur par domaine mathématique et nature de tâche.
- Simulation de 1 000 examens et rapport détaillé : `AUDIT_NATURE_TACHES_MATHEMATIQUES_V15.13.0.md`.
- Banque : 835 exercices, dont 258 en mathématiques.

La V15.12.0 sécurise l’évaluation des réponses construites dans les examens blancs : l’auto-évaluation reste informative, l’analyse IA est obligatoire et son estimation plafonnée est utilisée dans le résultat. Toute modification de la réponse invalide l’estimation précédente. Les scores IA sont conservés dans le brouillon et les réponses sont verrouillées logiquement contre les retours tardifs d’analyse sur une question modifiée. Le générateur de mathématiques a également été fiabilisé : reclassement des fractions en Grandeurs (G2), calcul rédigé de 2 points dans le livret 1, restriction de ce livret aux chapitres Nombres et Calcul, correction de la pondération et réduction des questions quasi identiques. La banque compte désormais 835 exercices, dont 258 en mathématiques.

## Nouveautés V15.12.0
- Analyse IA obligatoire dans les examens blancs pour les réponses construites ; la grille d’auto-évaluation n’influence jamais la note.
- Le score IA est enregistré dans le résultat et invalidé si la réponse change.
- Reclassification des 22 exercices du chapitre Fractions dans le domaine Grandeurs (G2).
- Livret 1 : cinq questions Nombres issues des chapitres Nombres et Calcul, dont un calcul rédigé de 2 points sans calculatrice ; maximum 15 % du barème.
- Pondération corrigée sur les points et limitation des modèles de questions redondants.
- Rapport détaillé : `AUDIT_GENERATEUR_MATHS_ET_EVALUATION_IA_V15.12.0.md`.

La V15.11.0 refond la sélection de l’examen blanc long de mathématiques : les trois livrets sont explicitement structurés (5 + 16 + 20 questions), le premier est strictement réservé au domaine Nombres sans calculatrice et son barème est plafonné à 15 % du total prévisionnel. Les 36 questions suivantes sont sélectionnées en fonction de la pondération officielle par points des quatre domaines (Nombres 40,8 %, Solides et figures 30 %, Grandeurs 13,8 %, Traitement de données 15,4 %), au lieu d’un simple équilibrage par chapitre. La règle de calculatrice et les durées sont affichées pour chaque livret.


La V15.10.0 supprime le quota applicatif quotidien des analyses IA. La fonction Edge ne dépend plus de la clé service-role ni de la fonction SQL de quota ; les appels restent authentifiés via la session parent Supabase et protégés par la clé OpenAI conservée côté serveur. Les limites d’utilisation et la facturation sont désormais celles du compte OpenAI. La V15.9.0 modifie le calcul des résultats pour les questions à réponse construite (`written`) : l’analyse IA est désormais obligatoire pour obtenir l’estimation de points utilisée dans le résultat de l’exercice. La grille précédemment appelée « auto-correction guidée » devient une **auto-évaluation informative** ; les cases cochées par l’élève ne sont jamais comptabilisées. Si le service IA est indisponible ou si la session parent n’est pas authentifiée, aucun point n’est attribué à cette question et l’élève peut relancer l’analyse. Les questions à correction déterministe conservent leur auto-correction habituelle.

## Nouveautés V15.10.0
- Suppression du quota applicatif de 10 analyses IA par jour et par compte.
- Suppression de la dépendance à `SUPABASE_SERVICE_ROLE_KEY`, à `CORRECT_WRITING_DAILY_LIMIT` et à la RPC PostgreSQL `consume_correct_writing_quota`.
- Conservation de l’authentification parent Supabase, du contrôle CORS par `APP_ORIGIN` et de la clé `OPENAI_API_KEY` côté serveur.
- Les limites et coûts relèvent désormais du compte OpenAI ; aucun plafond quotidien n’est appliqué par Cap-CE1D.
- La migration SQL historique du quota est conservée à titre d’historique, mais n’est plus requise pour le fonctionnement courant. Si elle a déjà été appliquée, la fonction SQL/table éventuellement créée restent simplement inutilisées.

## Nouveautés V15.9.0
- Séparation explicite entre auto-évaluation formative et attribution des points.
- Estimation IA utilisée comme score de la question construite, avec maintien du détail critère par critère.
- Calcul serveur du score à partir de la somme des critères plafonnés ; un critère omis par le modèle est conservé à zéro.
- L’analyse IA est requise pour valider la question ; en cas d’échec, l’élève peut réessayer sans recevoir de points par défaut.
- Consentement et avertissement de confidentialité affichés avant transmission ; session parent Supabase conservée.
- Le score IA reste une estimation pédagogique, et non une note officielle.
- **Déploiement requis :** redéployer la fonction Supabase avec `supabase functions deploy correct-writing` pour appliquer le calcul serveur du score à partir des critères.
- Le générateur d’examen blanc mathématique aligné sur les trois livrets 2024–2026 reste le prochain chantier.

# Cap-CE1D 2027 — V15.8.0

La V15.7.0 formalise une pondération dégressive des épreuves officielles 2022–2026 pour tous les audits pédagogiques : 2026 (40 %), 2025 (30 %), 2024 (15 %), 2023 (10 %) et 2022 (5 %). Le référentiel officiel applicable à 2027 reste prioritaire sur la fréquence historique. La conclusion V15.6.0 sur les identités remarquables est traitée comme un signal historique à confronter aux sessions récentes avant toute modification de la banque. Aucun exercice ni aucune donnée de progression n'est modifié.

## Nouveautés V15.8.0
- Audit de confrontation mathématiques 2023–2026 appliquant la pondération 2026 (40 %), 2025 (30 %), 2024 (15 %), 2023 (10 %), 2022 (5 %).
- Répartition officielle des points confirmée en 2025 et 2026 : Nombres 40,8 %, Solides et figures 30 %, Grandeurs 13,8 %, Traitement de données 15,4 %.
- Diagnostic de la couverture actuelle de la banque par domaine et en points d'exercices.
- Ajout de deux exercices sur les produits remarquables, directement attestés dans le sujet 2026 (Q17) : carré d'une différence et produit de deux conjugués.
- Banque de mathématiques : 257 exercices ; banque totale : 834 exercices.
- Le rééquilibrage du générateur d'examen blanc par domaines officiels est identifié comme prochain correctif, mais n'est pas encore appliqué.
- Rapport : `AUDIT_MATHEMATIQUES_PONDERATION_2023_2026_V15.8.0.md`.

## Nouveautés V15.7.0
- Pondération commune des sessions officielles pour les audits de toutes les matières : 2026 = 40 %, 2025 = 30 %, 2024 = 15 %, 2023 = 10 %, 2022 = 5 %.
- Le référentiel officiel applicable à 2027 prévaut toujours sur la fréquence observée dans les sujets.
- Distinction entre fréquence d'apparition, pertinence au regard du référentiel, évolution des formats et évolution des consignes.
- Formalisation de la rupture de format en mathématiques : deux blocs en 2022–2023 ; trois blocs en 2024–2026.
- La lacune « identités remarquables » signalée en V15.6.0 reste à confirmer au regard des sujets 2023–2026 et du référentiel avant toute modification des exercices.
- Rapport : `METHODOLOGIE_PONDERATION_EPREUVES_CE1D_V15.7.0.md`.
- Aucun exercice, corrigé, barème ou historique de progression n'est modifié.

## Nouveautés V15.6.0
- Audit du guide de passation et des grilles officielles 2022.
- Cartographie thématique vers les neuf chapitres de mathématiques.
- Priorité de consolidation identifiée : identités remarquables.
- Rappel des principes officiels : méthodes équivalentes, crédits partiels, maîtrise du concept en construction et absence de pénalisation en cascade.
- Rapport : `AUDIT_CE1D_MATH_2022_CONFRONTATION_V15.6.0.md`.


## Nouveautés V15.5.0
- Les propositions des QCM sont mélangées à chaque nouvelle session et dans les examens ; les réponses sont enregistrées avec leur index source, de sorte que la correction reste exacte. Les choix constitués de lettres et les options « Elles sont égales » / « Aucune de ces réponses » conservent leur ordre.
- Correction du QCM « Simplifie 12/18 » : demande explicite d’une fraction irréductible et suppression du distracteur équivalent 6/9.
- Correction du QCM « 2/3 × 3/5 » : demande explicite du résultat irréductible ; seule la forme 2/5 est désormais attendue.
- Normalisation textuelle renforcée et tolérance lexicale prudente pour les réponses textuelles explicatives courtes ou les justifications ; les formulations alternatives exactes restent acceptées.
- Brouillon d’examen sauvegardé localement par profil, avec questions sélectionnées, choix mélangés, réponses, critères cochés, question courante et échéance du chronomètre. Reprise disponible depuis la page Examens ; confirmation avant remplacement et avertissement avant fermeture/actualisation.
- Enregistrement explicite du service worker sur les origines HTTPS ; cache PWA versionné V15.5.0.
- `correct-writing` : CORS limité à `APP_ORIGIN`, authentification parent Supabase, sans quota applicatif, et critères de correction reliés par identifiants stables.
- Ajout de `supabase/migrations/20261206_correct_writing_quota.sql` et du script `scripts/quality-check.py`.
- Aucun effacement de progression, aucune migration de données élèves et aucun changement des 832 questions hors des deux QCM signalés.

## Contrôle qualité avant livraison

Depuis la racine du projet, lancer `python scripts/quality-check.py`. Le script vérifie les volumes par matière, les identifiants, les indices de bonnes réponses, les doublons/options fractionnaires équivalentes, la simulation des positions QCM et la cohérence des versions.

## Configuration Supabase actuelle
- Configurer `APP_ORIGIN` (origine HTTPS exacte de l’application, sans slash final) et `OPENAI_API_KEY` côté serveur.
- Conserver les secrets Supabase standards `SUPABASE_URL` et `SUPABASE_ANON_KEY`, ainsi que `OPENAI_MODEL` et `OPENAI_REASONING_EFFORT` si utilisés.
- Aucun secret `SUPABASE_SERVICE_ROLE_KEY` ni `CORRECT_WRITING_DAILY_LIMIT` n’est requis par `correct-writing`.
- Redéployer la fonction : `supabase functions deploy correct-writing`.

## Nouveautés V15.4.0
- Revue des 202 questions qui utilisaient encore un ciblage générique par compétence en V15.3.0 : 23 cibles affinées et 179 conservées.
- 23 corrections éditoriales ciblées ; les autres correspondances restent en place lorsqu’elles sont pédagogiquement cohérentes.
- Ciblage plus précis des temps composés et accords du participe passé, des supports documentaires, de la planification rédactionnelle, de la proportionnalité et de la séparation des mélanges.
- Aucun changement des énoncés, corrigés, barèmes, profils ou historiques de progression.
- Rapport : `AUDIT_QUALITATIF_COMPETENCES_V15.4.0.md` (avec deux points de vigilance sur le périmètre du conditionnel et une question du chapitre néerlandais « Schrijven »).

## Nouveautés V15.3.0
- Audit transversal exécuté sur les 832 exercices et les 35 chapitres : toutes les questions pointent vers une section de cours existante.
- 66 corrections éditoriales question par question ; aucun exercice ne retombe désormais sur une section générique par défaut.
- 54 correspondances par compétence affinées, 9 anciens retours par défaut corrigés et 3 règles contextuelles remplacées.
- Modèle OpenAI par défaut aligné sur `gpt-6-luna`, avec `reasoning.effort` réglable par secret Supabase `OPENAI_REASONING_EFFORT`.
- Pour GPT-6, suppression du paramètre `temperature` incompatible avec le mode de raisonnement utilisé ; la sortie JSON structurée, la session parent et `store: false` sont conservés.
- Aucun énoncé, corrigé, réponse attendue, barème, profil ou historique de progression n'est modifié.
- Rapport : `AUDIT_TRANSVERSAL_CARTOGRAPHIE_V15.3.0.md`.

## Nouveautés V15.2.0
- Migration de la fonction Edge `correct-writing` vers l’API OpenAI Responses avec sortie JSON structurée ; secret `OPENAI_API_KEY`, modèle configurable `OPENAI_MODEL`.
- Le navigateur n’accède jamais à la clé API ; l’appel reste protégé par une session parent Supabase et une confirmation explicite.
- Avertissement de confidentialité actualisé : les données API ne sont pas utilisées par défaut pour entraîner les modèles, mais une rétention standard limitée des journaux de contrôle des abus reste possible.
- Cartographie éditoriale question par question de 106 exercices répartis entre calcul numérique, fractions, compréhension à l’audition et interaction en néerlandais.
- Les 832 exercices, les réponses, les barèmes et les données de progression sont conservés.
- Déploiement Supabase requis : `supabase functions deploy correct-writing` après configuration du secret `OPENAI_API_KEY`.

## Nouveautés V15.1.0
- Affinage du ciblage des sections de cours dans les neuf chapitres de mathématiques et les dix chapitres de néerlandais.
- Règles de sous-notion reconnues directement : 210/255 questions de mathématiques (82,4 %) et 172/226 questions de néerlandais (76,1 %). Les autres questions utilisent leur correspondance de compétence existante.
- Contrôle automatisé des 481 cibles mathématiques et néerlandaises : aucune cible ne dépasse le nombre de sections disponibles.
- Aucun énoncé, corrigé, réponse, barème ou donnée de progression n’est modifié.
- Métadonnées de version alignées : pied de page, VERSION.txt, manifeste et cache du service worker.

## Nouveautés V15.0.0
- Cartographie explicite de 116 questions vers leur section précise : grammaire, orthographe, vivant, énergie et corps humain.
- Les 716 autres questions continuent d’utiliser les règles de compétence et de chapitre déjà présentes en V14.9.0.
- Aucun énoncé, réponse attendue, barème, profil ou historique de progression n’est modifié.
- Métadonnées de version alignées : pied de page, VERSION.txt, manifeste et cache du service worker.

## Nouveautés V14.9.0
- Indices retravaillés par matière, type d’exercice et compétence ; second indice disponible à la demande.
- Liens exercice-cours reposant sur une cartographie de compétences et des ancres stables de sections.
- Banque de 832 questions conservée ; aucune réponse ni barème modifié.
- Métadonnées de version alignées : pied de page, VERSION.txt, manifeste et cache du service worker.

## Version 14.8.1 — Correctif du fil d’Ariane

La V14.8.1 corrige la navigation depuis une leçon : le changement de matière et le bouton « Toutes les matières » ramènent explicitement au portail des matières. Le retour aux chapitres partage désormais cette logique. Le problème venait de l’ordre des opérations : la protection de navigation réactivait la page activité tant que celle-ci était encore visible. La vue activité est maintenant masquée avant le changement de page.


## Version 14.8.0 — Analyse IA et amélioration de l’accompagnement

La V14.8.0 ajoute une analyse IA facultative aux réponses construites qui disposent déjà d’un barème d’auto-correction, améliore le ciblage des indices et l’accès aux notions du cours, et harmonise les cartes de réussite. La correction IA des productions écrites existante est conservée. Le service `correct-writing` étendu doit être redéployé dans Supabase pour rendre la nouvelle analyse disponible en ligne.

### Nouveautés V14.8.0

- 153 exercices avec grille d’auto-correction peuvent désormais demander une analyse IA, dans les quatre matières. Le retour détaille les critères, les preuves repérées et une estimation indicative ; l’élève garde la main sur sa grille.
- L’analyse IA réutilise la fonction Supabase `correct-writing`, avec session parent authentifiée et confirmation explicite avant transmission. Les avertissements de confidentialité sont affichés.
- Les indices identifiés comme génériques sont remplacés à l’affichage par une aide contextualisée selon le type de question et la matière ; les indices spécifiques existants sont conservés.
- Depuis un exercice, l’accès au cours tente de rejoindre la section dont le titre correspond à la compétence évaluée et la met en évidence. Si aucun rapprochement n’est trouvé, le cours du chapitre reste ouvert.
- Les cartes de réussite ont une hauteur et une structure plus régulières, avec adaptation aux textes longs et aux écrans mobiles.
- Les 832 exercices, les profils et les données de progression sont conservés.

Contrôles : données JSON, syntaxe JavaScript intégrée, cohérence des versions, structure de l’archive et fonction Edge vérifiées statiquement. Le test réel de l’appel OpenAI et de la session parent doit être effectué après redéploiement Supabase.

---

## Historique récent

### V14.7.0 — Temps actif, indices et navigation

- Comptabilisation du temps limitée aux espaces d’apprentissage et aux examens blancs, avec détection de l’inactivité et exclusion des onglets masqués.
- Ajout du fil d’Ariane matière/chapitre et de la sauvegarde de session lors de l’ouverture du cours depuis un exercice.
- Consignes néerlandaises adaptées et aides méthodologiques contextualisées pour les types de questions.
- Audit des six exercices de mise en ordre ; aucune inversion certaine identifiée.

### V14.6.0 — Audit fonctionnel et restauration du socle

- Restauration du chargement et de la sauvegarde des tentatives, des profils élèves, de l’identité active, du temps de session et des statistiques.
- Conservation de la synchronisation Supabase et correction du libellé de la matière Sciences dans les badges.

## Historique des versions précédentes — V14.5.0 et antérieures

### Audit transversal des réussites et restauration du moteur

- Restauration des constantes transversales `SUBJECT_KEYS`, `LABELS` et `ICONS`.
- Restauration de `defaultAchievementCriteria()`, `getAchievementCriteria()` et `renderStudentFeatures()` à partir de la dernière version complète connue (V14.2.0), en conservant le moteur de compétences plus récent de V14.4.0.
- Correction de la terminaison du littéral `DATA` et suppression d'un fragment de fonction orphelin qui empêchait l'analyse du script principal.
- Les réussites détaillées déjà activées en mathématiques, français, sciences et lecture A2 en néerlandais sont conservées.
- Les badges de chapitres maîtrisés, de régularité hebdomadaire et les critères de réussite V14.2.0 sont conservés.
- Aucune donnée de progression ni donnée Supabase n'a été supprimée.

# Cap CE1D 2027 – Version 14.4.0

Application de préparation au CE1D couvrant le français, les mathématiques, les sciences et le néerlandais.

## État de la version 14.4.0

### V14.3.0 – Réussites détaillées en sciences

- 152 exercices audités dans les huit chapitres de sciences.
- Suivi par compétence activé dans cinq chapitres, réparti en 15 compétences (4 à 14 questions chacune).
- Trois chapitres restent suivis globalement lorsque le volume ou la cohérence des sous-domaines ne permet pas un suivi fiable.
- Les anciennes tentatives restent dans l'historique mais ne sont pas artificiellement ventilées entre les nouvelles compétences.
- Aucun seuil, badge global, profil, donnée Supabase ou historique n'a été supprimé.
- Rapport : `AUDIT_GRANULARITE_SCIENCES_V14.3.0.md`.

### V14.4.0 – Audit des réussites en néerlandais

- 226 exercices audités dans les dix chapitres de néerlandais.
- Suivi détaillé activé dans `lezen-a2` : deux compétences de 15 et 21 questions.
- Les neuf autres chapitres restent suivis globalement, notamment lorsque l'évaluation orale nécessite une validation humaine.
- Identifiants précédents conservés ; aucune redistribution artificielle des anciennes tentatives.
- Rapport : `AUDIT_GRANULARITE_NEERLANDAIS_V14.4.0.md`.

## Historique des versions précédentes

### V14.2.0 – Corrections des badges

- Les deux badges de maîtrise comptent désormais des chapitres, et non un mélange de compétences et de chapitres.
- Un chapitre suivi par compétence n'est compté que si toutes ses compétences sont confirmées.
- « Sprint de révision » remplacé par « Régularité hebdomadaire » : quatre jours actifs dans une même semaine.
- Aucun changement des seuils, tentatives, validations humaines ou données.
- Rapport : `AUDIT_CORRECTIONS_BADGES_V14.2.0.md`.


### V14.1.0 – Audit transversal des réussites

- Audit des 832 exercices et 35 chapitres des quatre matières.
- Vérification des seuils 75/85 %, des deux/trois tentatives et de la pondération 1-2-3.
- Analyse des 41 badges : les badges de maîtrise comptent actuellement des unités de granularité différente selon les matières ; le badge « Sprint de révision » privilégie le volume journalier.
- Recommandations pour les petits groupes de compétences, les productions écrites et la granularité sciences/néerlandais.
- Aucun changement fonctionnel ou de données.
- Rapport : `AUDIT_TRANSVERSAL_REUSSITES_QUATRE_MATIERES_V14.1.0.md`.


### V14.0.0 – Audit transversal du français

- Consolidation des huit chapitres et des 199 exercices : 23 compétences suivies dans six chapitres ; grammaire et orthographe conservent un suivi global.
- Points de vigilance : compétences de production écrite parfois mesurées par QCM, écoute sans audio natif, recoupements entre chapitres.
- Le moteur applique les seuils 75/85 %, deux ou trois tentatives et une pondération 1-2-3 sur les trois dernières tentatives contenant la compétence.
- La correction IA reste formative : son score indicatif n'est pas enregistré dans les tentatives ni dans les réussites.
- Aucun changement fonctionnel ou de données.
- Rapport : `AUDIT_TRANSVERSAL_FRANCAIS_V14.0.0.md`.


### V13.9.0 – Audit du chapitre orthographe

- Audit des 23 exercices : 9 homophones grammaticaux, 6 exercices d'accords, 5 exercices d'orthographe lexicale/formation des mots/outils, 1 exercice de ponctuation et 1 exercice de négation.
- Suivi par compétence non activé : ponctuation et négation sont trop peu représentées pour un suivi fiable.
- Suivi global conservé ; aucun exercice ni historique de progression modifié.
- Rapport : `AUDIT_GRANULARITE_ORTHOGRAPHE_FRANCAIS_V13.9.0.md`.


### V13.8.0 – Réussites par compétence en conjugaison et accords

- 23 exercices répartis en trois compétences (9 / 6 / 8) : construction des formes verbales, valeurs et chronologie des temps, accords.
- Activation du suivi par compétence pour le chapitre français « Conjugaison, accords et système des temps ».
- Ancien identifiant conservé dans `competencySourceId` ; historique non réattribué artificiellement.
- Correction IA inchangée : son score indicatif reste distinct du score des tentatives.
- Rapport détaillé : `AUDIT_GRANULARITE_CONJUGAISON_FRANCAIS_V13.8.0.md`.


### V13.7.0 – Audit du chapitre grammaire

- Audit des 23 exercices : 21 QCM, 1 réponse courte et 1 réponse construite.
- Suivi par compétence non activé : les sous-domaines fonctions, structure de phrase et ponctuation sont trop peu représentés pour être suivis séparément de manière fiable.
- Suivi global du chapitre conservé ; aucune question ni donnée historique modifiée.
- Rapport : `AUDIT_GRANULARITE_GRAMMAIRE_FRANCAIS_V13.7.0.md`.

### V13.6.0 – Réussites par compétence en vocabulaire et lexique

- 15 exercices répartis en trois compétences (6 / 4 / 5) : sens en contexte, formation des mots/outils lexicaux, valeur des mots/registre/intention.
- Activation du suivi par compétence pour le chapitre français « Vocabulaire, lexique et intention des textes ».
- Frontières pédagogiques précisées avec lecture, organisation et production écrite.
- Le module de correction IA existant est documenté et conservé sans modification ; son score indicatif n'est pas intégré automatiquement aux tentatives.
- Rapport détaillé : `AUDIT_GRANULARITE_VOCABULAIRE_FRANCAIS_V13.6.0.md`.


### V13.5.0 – Réussites par compétence en organisation des textes

- 15 exercices répartis en trois compétences cohérentes (5 / 6 / 4).
- Activation du suivi par compétence pour le chapitre français « Organisation et cohérence des textes ».
- Précision de l'articulation entre lecture, organisation et production écrite.
- Le module IA de correction des écrits est bien disponible : retour formatif et score indicatif. Ce score n'est toutefois pas automatiquement enregistré ni intégré au calcul des réussites ; la grille critériée alimente actuellement le score de tentative.
- Rapport détaillé : `AUDIT_GRANULARITE_ORGANISATION_FRANCAIS_V13.5.0.md`.

### V13.4.0 – Réussites par compétence en production écrite

- 35 exercices audités : 21 QCM et 14 productions écrites critériées.
- Cinq compétences suivies individuellement, avec au moins quatre exercices chacune.
- Validation par un adulte conservée comme condition de confirmation de la réussite du chapitre.
- Rapport détaillé : `AUDIT_GRANULARITE_PRODUCTION_ECRITE_V13.4.0.md`.


- Consolidation du suivi mathématique : 23 compétences cohérentes remplacent les 48 catégories trop fragmentées de la V13.0.0.
- Les 255 questions mathématiques des neuf chapitres sont affectées à une compétence principale ; les identifiants sources restent conservés pour la traçabilité.
- Aucune compétence n'est alimentée par une seule question.
- Les résultats restent calculés à partir des trois dernières tentatives où la compétence a réellement été évaluée ; les examens blancs sont exclus.
- Les pondérations récentes 1, 2 et 3, les seuils 75 % / 85 % et les minima 2 / 3 tentatives sont conservés. Les paramètres restent configurables au niveau du chapitre.
- Un chapitre mathématique n'est confirmé que lorsque toutes ses compétences sont confirmées.
- Le suivi par compétence couvre désormais les mathématiques et les chapitres français « lecture », « écoute », « production écrite », « organisation des textes » et « vocabulaire ». La production écrite conserve une validation adulte obligatoire. Sciences, néerlandais et les autres chapitres de français conservent le suivi par chapitre.

## Historique des versions publiées

### V13.7.0 – Audit du chapitre grammaire

- Audit des 23 exercices : 21 QCM, 1 réponse courte et 1 réponse construite.
- Suivi par compétence non activé : les sous-domaines fonctions, structure de phrase et ponctuation sont trop peu représentés pour être suivis séparément de manière fiable.
- Suivi global du chapitre conservé ; aucune question ni donnée historique modifiée.
- Rapport : `AUDIT_GRANULARITE_GRAMMAIRE_FRANCAIS_V13.7.0.md`.

### V13.6.0 – Réussites par compétence en vocabulaire et lexique
- Activation du suivi granulaire sur les 15 exercices du chapitre vocabulaire (trois compétences).
- Correction IA documentée et conservée sans modification du service.


### V13.5.0 – Réussites par compétence en organisation des textes
- Activation du suivi granulaire sur les 15 exercices du chapitre « Organisation et cohérence des textes » (trois compétences).
- Clarification du rôle et des limites d’intégration de la correction IA des écrits.


### V13.3.0 – Réussites par compétence en compréhension à l’écoute
- Répartition des 30 questions du chapitre d’écoute en quatre compétences cohérentes (15 / 5 / 5 / 5).
- Activation du suivi granulaire pour le français – compréhension à l’écoute.
- Limite maintenue et explicitée : les scripts sont lus par un tiers ou par la synthèse vocale de l’appareil ; aucune piste audio native n’est intégrée à ce stade.
- Ajout du rapport `AUDIT_GRANULARITE_ECOUTE_FRANCAIS_V13.3.0.md`.

### V13.2.0 – Réussites par compétence en compréhension de lecture
- Découpage des 35 questions du chapitre de lecture en 5 compétences cohérentes (4 à 10 questions par compétence).
- Activation du suivi granulaire pour le français – compréhension de lecture, sur le même moteur que les mathématiques.
- Conservation de l'identifiant générique initial pour la traçabilité.
- Ajout du rapport `AUDIT_GRANULARITE_LECTURE_FRANCAIS_V13.2.0.md`.


### V13.1.0 – Consolidation des compétences mathématiques
- Réduction de 48 catégories trop fines à 23 compétences plus représentatives.
- Fusion des notions proches et suppression des compétences à question unique.
- Conservation de l'identifiant source pour audit et traçabilité.
- README enrichi avec l'historique documentaire complet du projet.

### V13.0.0 – Réussites par compétence en mathématiques
- Première version du suivi mathématique par compétence à partir des résultats détaillés des tentatives.
- Présentation des compétences confirmées dans les espaces parent et élève.
- Le chapitre n'est confirmé que lorsque toutes ses compétences sont confirmées.

### V12.9.0 – Audit de granularité des réussites
- Audit des 35 chapitres et des identifiants de compétence.
- Identification de l'écart entre les résultats par question/compétence et le calcul des réussites par chapitre.

### V12.8.0 – Correctifs du système de réussites
- Clarification des badges de moyenne et de préparation à l'examen blanc.
- Correction du tri chronologique des tentatives pour les réussites comparatives.
- Clarification de certains intitulés de compétences en langues.

### V12.7.0 – Audit transversal des réussites
- Examen des 41 badges, des 35 chapitres, des seuils, du nombre minimal de tentatives et des validations humaines.

### V12.6.0 – Audit élimination et protection
- Réexamen de la couverture pédagogique autour de l'élimination et des mécanismes de protection.

### V12.5.0 – Absorption intestinale et circulation sanguine
- Transformation de `corps-q003` en réponse construite sur le trajet des nutriments.
- Ajout d'un schéma vectoriel et d'un barème critérié.

### V12.4.0 – Système locomoteur
- Transformation de `corps-q014` en activité construite sur la flexion et l'extension du coude.
- Ajout d'un schéma vectoriel et d'un barème critérié.

### V12.3.0 – Dossier expérimental sur la digestion
- Transformation de `corps-var07` en activité de démarche scientifique sur la digestion de l'amidon.
- Ajout d'un dossier expérimental, de résultats observables et de critères de correction.

### V12.2.0 – Audit historique « Corps humain et santé »
- Audit des 23 activités au regard des Socles et des épreuves CE1D historiques.

### V12.1.0 – Audit historique « Énergie »
- Audit des 23 activités au regard des Socles et des épreuves CE1D historiques.

### V12.0.0 – Réalignement de notions scientifiques
- Réexamen des notions de masse, poids, pression et lumière.

Les versions antérieures V10.x et V11.x ont donné lieu à de nombreux audits, matrices, corrections et transformations pédagogiques. Les rapports antérieurs sont conservés et indexés ci-dessous ; les rapports de granularité de lecture V13.2.0 et d’écoute V13.3.0 y sont également ajoutés. Le `CHANGELOG.md` constitue le journal synthétique des principales versions ; le présent README fournit le catalogue historique détaillé des rapports disponibles dans l'archive.

## Catalogue historique des audits et transformations

- `AUDIT_GRANULARITE_ORGANISATION_FRANCAIS_V13.5.0.md`
- `AUDIT_GRANULARITE_PRODUCTION_ECRITE_V13.4.0.md`
- `AUDIT_GRANULARITE_ECOUTE_FRANCAIS_V13.3.0.md`
- `AUDIT_GRANULARITE_LECTURE_FRANCAIS_V13.2.0.md`

### Fondations et premières consolidations (V10.19 à V10.32)

- `AUDIT_PEDAGOGIQUE_APPROFONDI_V10.27.0.md`
- `AUDIT_PEDAGOGIQUE_APPROFONDI_V10.29.0.md`
- `AUDIT_PEDAGOGIQUE_APPROFONDI_V10.30.0.md`
- `AUDIT_PEDAGOGIQUE_GLOBAL_V10.23.0.md`
- `AUDIT_PEDAGOGIQUE_SCIENCES_V10.31.0.md`
- `AUDIT_PEDAGOGIQUE_THEORIE_V10.21.0.md`
- `AUDIT_PRIORITES_CE1D_V10.25.0.md`
- `AUDIT_TRANSVERSAL_V10.32.0.md`
- `AUDIT_VISUELS_THEORIE_V10.22.0.md`
- `AUDIT_VISUELS_THEORIE_V10.24.0.md`
- `AUDIT_VISUELS_THEORIE_V10.26.0.md`
- `AUDIT_VISUELS_THEORIE_V10.28.0.md`
- `COURS_THEORIE_V10.21.0.md`
- `GEMINI_MIGRATION_V10.19.2.md`

### Critères, audits transversaux et matrices Socles (V10.33 à V10.72)

- `AUDIT_AIDES_NEERLANDAIS_V10.58.0.md`
- `AUDIT_COMPREHENSION_ECOUTE_V10.45.0.md`
- `AUDIT_COMPREHENSION_LECTURE_V10.48.0.md`
- `AUDIT_CONFORMITE_CE1D_2027_V10.60.0.md`
- `AUDIT_CORRIGES_MATHEMATIQUES_V10.38.0.md`
- `AUDIT_CRITERES_REUSSITE_V10.33.0.md`
- `AUDIT_EXAMENS_BLANCS_V10.35.0.md`
- `AUDIT_EXAMENS_BLANCS_V10.36.0.md`
- `AUDIT_FRANCAIS_GRAMMAIRE_CONJUGAISON_ORTHOGRAPHE_V10.46.0.md`
- `AUDIT_INDIVIDUEL_COMPETENCES_SCIENCES_C12_C17_V10.71.0.md`
- `AUDIT_INDIVIDUEL_DEMARCHE_SCIENTIFIQUE_V10.69.0.md`
- `AUDIT_INDIVIDUEL_LECTURE_FRANCAIS_V10.64.0.md`
- `AUDIT_INDIVIDUEL_SUPPORTS_DOCUMENTAIRES_VISUELS_V10.70.0.md`
- `AUDIT_MATHEMATIQUES_ALGEBRE_GEOMETRIE_PROBLEMES_V10.41.0.md`
- `AUDIT_MATHEMATIQUES_FRACTIONS_DONNEES_V10.40.0.md`
- `AUDIT_MATHEMATIQUES_GEOMETRIE_PROBLEMES_V10.39.0.md`
- `AUDIT_PEDAGOGIQUE_FRANCAIS_V10.44.0.md`
- `AUDIT_PEDAGOGIQUE_MATHEMATIQUES_V10.37.0.md`
- `AUDIT_PEDAGOGIQUE_SCIENCES_V10.50.0.md`
- `AUDIT_PRIORISATION_QUALITATIVE_V10.68.0.md`
- `AUDIT_PRIORITES_CE1D_V10.59.0.md`
- `AUDIT_PRODUCTIONS_ECRITES_FRANCAIS_V10.49.0.md`
- `AUDIT_RECONCILIATION_BANQUE_FRANCAIS_V10.63.0.md`
- `AUDIT_SCIENCES_AIR_EAU_SOL_V10.54.0.md`
- `AUDIT_SCIENCES_ENERGIE_V10.53.0.md`
- `AUDIT_SCIENCES_ENVIRONNEMENT_V10.55.0.md`
- `AUDIT_SCIENCES_HISTOIRE_V10.56.0.md`
- `AUDIT_SCIENCES_MATIERE_TRANSFORMATIONS_V10.52.0.md`
- `AUDIT_SCIENCES_VIVANT_CORPS_HUMAIN_V10.51.0.md`
- `AUDIT_SYNTHESE_FINALE_SCIENCES_V10.72.0.md`
- `AUDIT_TRANSVERSAL_QUATRE_MATIERES_V10.57.0.md`
- `AUDIT_TRANSVERSAL_QUATRE_MATIERES_V10.67.0.md`
- `AUDIT_VALIDATION_HUMAINE_V10.34.0.md`
- `CORRECTIF_ACCES_MATHEMATIQUES_V10.42.0.md`
- `CORRECTIF_COHERENCE_GRAPHIQUE_EXAMENS_V10.43.0.md`
- `CORRECTIF_TUILE_SCIENCES_DOUBLE_V10.47.0.md`
- `MATRICE_SOCLES_FRANCAIS_V10.63.0.md`
- `MATRICE_SOCLES_MATHEMATIQUES_V10.61.0.md`
- `MATRICE_SOCLES_NEERLANDAIS_V10.66.0.md`
- `MATRICE_SOCLES_SCIENCES_V10.65.0.md`

### Enrichissements et transformations pédagogiques (V10.73 à V11.9)

- `AUDIT_CONSOLIDE_ENVIRONNEMENT_V10.91.0.md`
- `AUDIT_DETAILLE_ENERGIE_V11.2.0.md`
- `AUDIT_DETAILLE_MATIERE_V10.93.0.md`
- `AUDIT_ENERGIE_CINETIQUE_FORCES_RECIPROQUES_V11.8.0.md`
- `AUDIT_FINAL_MATIERE_V11.1.0.md`
- `AUDIT_TRANSVERSAL_ENERGIE_V11.9.0.md`
- `AUDIT_TRANSVERSAL_MATIERE_V10.98.0.md`
- `AUDIT_TRANSVERSAL_SCIENCES_V10.92.0.md`
- `BILAN_ENERGETIQUE_LAMPE_V11.6.0.md`
- `BIODIVERSITE_RELEVES_ECOSYSTEME_V10.87.0.md`
- `CHAINE_ENERGETIQUE_HYDROELECTRIQUE_V11.5.0.md`
- `CLARIFICATION_MOUVEMENT_VITESSE_V11.7.0.md`
- `CLASSER_MELANGES_OBSERVATIONS_V10.83.0.md`
- `CLASSIFICATION_ANIMAUX_V10.84.0.md`
- `COMMUNIQUER_RESULTAT_SCIENTIFIQUE_V10.82.0.md`
- `COMPARAISON_TRANSFERTS_THERMIQUES_V11.4.0.md`
- `COMPARER_DEUX_HYPOTHESES_V10.81.0.md`
- `CORRECTION_FILTRATION_MATIERE_V10.95.0.md`
- `COURBE_CHANGEMENT_ETAT_V10.99.0.md`
- `CROISEMENT_DOCUMENTS_TABLEAU_GRAPHIQUE_V10.79.0.md`
- `DECHETS_PREVENTION_REEMPLOI_RECYCLAGE_V10.90.0.md`
- `DIAGNOSTIC_CIRCUIT_ELECTRIQUE_V11.3.0.md`
- `ENRICHISSEMENT_THEORIE_MATIERE_V10.94.0.md`
- `FIABILITE_DOCUMENT_SCIENTIFIQUE_V10.80.0.md`
- `POLLUTION_RESEAU_ALIMENTAIRE_V10.89.0.md`
- `RELATIONS_ESPECE_HABITAT_V10.85.0.md`
- `RESEAU_ALIMENTAIRE_MATIERE_ENERGIE_V10.86.0.md`
- `RESSOURCES_RENOUVELABLES_SUREXPLOITATION_V10.88.0.md`
- `SEPARATION_MELANGE_COMPLEXE_V11.0.0.md`
- `TRANSFORMATIONS_CHIMIQUES_ANALYSE_EXPERIMENTALE_V10.97.0.md`
- `TRANSFORMATION_DEMARCHE_SCIENTIFIQUE_V10.73.0.md`
- `TRANSFORMATION_GRAPHIQUE_REFROIDISSEMENT_V10.77.0.md`
- `TRANSFORMATION_ISOLATION_THERMIQUE_V10.75.0.md`
- `TRANSFORMATION_LECTURE_GRAPHIQUE_PERMEABILITE_V10.78.0.md`
- `TRANSFORMATION_MASSE_VOLUMIQUE_MATIERE_V10.96.0.md`
- `TRANSFORMATION_PROTOCOLE_EXPERIMENTAL_V10.74.0.md`
- `TRANSFORMATION_RESULTAT_INATTENDU_V10.76.0.md`

### Audits et évolutions récentes (V12.0 à V13.1)

- `AUDIT_ELIMINATION_PROTECTION_V12.6.0.md`
- `AUDIT_GRANULARITE_REUSSITES_V12.9.0.md`
- `AUDIT_HISTORIQUE_23_ACTIVITES_CORPS_HUMAIN_V12.2.0.md`
- `AUDIT_HISTORIQUE_23_ACTIVITES_ENERGIE_V12.1.0.md`
- `AUDIT_REUSSITES_TRANSVERSAL_V12.7.0.md`
- `CORRECTIFS_REUSSITES_V12.8.0.md`
- `REALIGNEMENT_MASSE_POIDS_PRESSION_LUMIERE_V12.0.0.md`
- `TRANSFORMATION_REUSSITES_MATHEMATIQUES_V13.0.0.md`
- `V12.3.0_TRANSFORMATION_CORPS_VAR07_DIGESTION_EXPERIMENTALE.md`
- `V12.4.0_TRANSFORMATION_CORPS_Q014_LOCOMOTION.md`
- `V12.5.0_TRANSFORMATION_CORPS_Q003_ABSORPTION.md`

### Audits transversaux et réussites récentes (V13.2 à V14.4)

- `AUDIT_GRANULARITE_NEERLANDAIS_V14.4.0.md`
- `AUDIT_GRANULARITE_SCIENCES_V14.3.0.md`
- `AUDIT_CORRECTIONS_BADGES_V14.2.0.md`
- `AUDIT_TRANSVERSAL_REUSSITES_QUATRE_MATIERES_V14.1.0.md`
- `AUDIT_TRANSVERSAL_FRANCAIS_V14.0.0.md`
- `AUDIT_GRANULARITE_ORTHOGRAPHE_FRANCAIS_V13.9.0.md`
- `AUDIT_GRANULARITE_CONJUGAISON_FRANCAIS_V13.8.0.md`
- `AUDIT_GRANULARITE_GRAMMAIRE_FRANCAIS_V13.7.0.md`
- `AUDIT_GRANULARITE_VOCABULAIRE_FRANCAIS_V13.6.0.md`
- `AUDIT_GRANULARITE_ORGANISATION_FRANCAIS_V13.5.0.md`
- `AUDIT_GRANULARITE_PRODUCTION_ECRITE_V13.4.0.md`
- `AUDIT_GRANULARITE_ECOUTE_FRANCAIS_V13.3.0.md`

### Documents de référence sans numéro de version

- `AUDIT_COUVERTURE_MATHEMATIQUES.md`
- `AUDIT_CRITERES_REUSSITE_GLOBAUX.md`
- `AUDIT_PEDAGOGIQUE_FRANCAIS.md`
- `AUDIT_PEDAGOGIQUE_LANGUES_MODERNES.md`
- `AUDIT_PEDAGOGIQUE_SCIENCES.md`
- `AUDIT_REUSSITES_TRANSVERSAL.md`
- `SUPABASE_SETUP.md`

## Architecture et fonctionnement

- Application web autonome servie depuis `index.html`.
- Banque pédagogique et métadonnées intégrées dans l'application.
- Profils et progression synchronisables avec Supabase selon la configuration locale.
- Les examens blancs sont distingués des entraînements.
- Certaines productions écrites et orales nécessitent une validation humaine.
- Le service worker met en cache les ressources applicatives ; les réponses Auth et Data API de Supabase ne sont pas mises en cache.

## Données et compatibilité

Les tentatives du chapitre néerlandais `lezen-a2` antérieures à la V14.4.0 restent dans l'historique mais ne sont pas redistribuées artificiellement entre les deux nouvelles compétences ; seules les nouvelles tentatives alimentent le suivi détaillé. Les autres chapitres de néerlandais conservent le suivi global. Les tentatives mathématiques antérieures à la V13.1.0 restent dans l'historique. Les tentatives de sciences antérieures à la V14.3.0 restent également dans l'historique, mais ne sont pas redistribuées artificiellement entre les nouvelles compétences : seules les nouvelles tentatives alimentent le suivi détaillé. Les résultats V13.0.0 qui utilisent les anciennes catégories trop fines ne sont pas automatiquement redistribués dans les nouvelles compétences : une telle conversion ne serait pas suffisamment fiable. Les nouvelles tentatives alimentent les compétences consolidées. Aucune progression ni donnée Supabase n'a été supprimée par cette évolution.

## Documents de la version courante
- `AUDIT_DEFIS_TRANSFERT_MATHS_V15.54.0.md` : revue approfondie des neuf défis, calculs, ambiguïtés, consignes calculatrice et réserves de programme.
- `scripts/audit-math-transfer-v15.54.0.py` : contrôles arithmétiques et structurels des défis.
- `AUDIT_DEFIS_TRANSFERT_MATHS_V15.53.0.md` : conception, corrigés indicatifs et critères d’auto-vérification des neuf défis de transfert mathématiques.
- `scripts/audit-math-transfer-v15.53.0.py` : contrôle de présence des neuf défis et de leur intégration sans notation.
- `AUDIT_PARCOURS_PEDAGOGIQUE_MATHS_V15.52.0.md` : conception et limites du parcours en cinq étapes.
- `scripts/audit-math-learning-route-v15.52.0.py` : contrôles statiques des étapes, actions et chapitres.

- `AUDIT_CLASSIFICATION_PEDAGOGIQUE_MATHS_V15.51.0.md` : revue des 281 questions mathématiques et justification du maintien prudent à `practice`.
- `validation/classification-pedagogique-maths-v15.51.0.csv` : matrice exhaustive, une ligne par question.
- `scripts/audit-math-learning-stages-v15.51.0.py` : contrôle de cohérence et d’exhaustivité.
- `AUDIT_GRANULARITE_NEERLANDAIS_V14.4.0.md` : audit des dix chapitres de néerlandais et justification du suivi détaillé de `lezen-a2`.
- `CHANGELOG.md` : journal synthétique des évolutions.
- `AUDIT_GRANULARITE_NEERLANDAIS_V14.4.0.md`
- `AUDIT_GRANULARITE_SCIENCES_V14.3.0.md` : audit des huit chapitres de sciences et justification des 15 compétences suivies.
- `AUDIT_CORRECTIONS_BADGES_V14.2.0.md` : corrections de cohérence des badges.
- `AUDIT_CONSOLIDATION_COMPETENCES_MATHS_V13.1.0.md` : justification et détail du regroupement.
- `VERSION.txt` : version courante.

## Installation

Ouvrir `index.html` depuis un serveur web statique ou déployer le contenu de l'archive sur l'hébergement prévu. Renseigner la configuration Supabase dans `supabase-config.js` avant d'activer les fonctions nécessitant une connexion.
