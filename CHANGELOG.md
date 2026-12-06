# Changelog
## V15.54.0 — Revue approfondie des défis de transfert mathématiques

- Revue manuelle et calculatoire des neuf défis : exactitude des résultats, cohérence des consignes, stratégies alternatives et critères de vérification.
- Correction de l'ambiguïté du défi « Choisir un emballage » : les deux cartons conviennent, mais seul le premier évite les emplacements inutilisés ; la question demande désormais explicitement de comparer les deux.
- Précision du défi de rampe : calcul au centième de mètre pour ne pas masquer le dépassement par un arrondi trop grossier.
- Ajout d'une consigne de calculatrice propre à chaque défi, avec indication explicite lorsqu'elle est recommandée ou autorisée.
- Ajout d'un audit détaillé et d'un script de contrôle mathématique. Les défis restent hors notation, hors réussites et sans appel IA.
- Réserves documentées sur l'alignement normatif à confirmer pour le PGCD et l'espérance probabiliste ; ces défis ne sont pas présentés comme des items officiels CE1D.
- Banque de 858 questions et 281 questions mathématiques inchangées. Aucun appel OpenAI/Supabase et aucun test navigateur réel.

## V15.53.0 — Défis de transfert en mathématiques

- Création de neuf situations de transfert dédiées, une par chapitre de mathématiques : nombres, calcul, algèbre, géométrie, solides, proportionnalité, fractions, données et probabilités.
- Chaque défi impose un contexte inédit, une sélection de stratégie et une justification ; les situations ne sont pas de simples changements de nombres appliqués aux exercices existants.
- Ajout d'une zone de réponse libre, d'une correction indicative et d'une liste de critères d'auto-vérification.
- Les défis restent hors notation et hors calcul des réussites : aucune attribution automatique de points ni appel au correcteur IA.
- Les 281 questions existantes, leurs réponses, explications, barèmes, règles de calculatrice et seuils de maîtrise restent inchangés.
- Validation statique des neuf activités, de leur présence dans l'interface et de la syntaxe JavaScript. Aucun test navigateur réel, appel OpenAI ou appel Supabase.


## V15.52.0 — Parcours pédagogique des mathématiques en cinq étapes
- Ajout d’un parcours guidé dédié aux chapitres de mathématiques : Découvrir, Comprendre, S’entraîner, Vérifier et Transférer.
- Découvrir conduit à l’illustration et aux repères initiaux ; Comprendre conduit au cours et à l’exemple guidé.
- S’entraîner conserve le choix des sessions habituelles ; Vérifier propose une courte session de 5 questions tirées de la banque existante.
- Transférer est affiché comme étape en préparation, sans faux exercice ni validation artificielle : les situations réellement nouvelles restent à concevoir et à vérifier.
- Aucun contenu de question, corrigé, barème, seuil de réussite, mécanisme de correction IA ou historique de progression n’est modifié.
- Aucun appel API OpenAI/Supabase ; contrôles statiques uniquement.


## V15.51.0 — Audit de classification pédagogique des mathématiques
- Revue des 281 questions mathématiques et des 9 chapitres, avec extraction des consignes, réponses attendues, niveaux, formats, aides et remédiations.
- Maintien des 281 questions à `practice` : aucun item ne prouve à lui seul une fonction d’introduction, de vérification autonome ou de transfert réel. La difficulté et le format ne constituent pas des critères suffisants.
- Identification d’une limite du modèle : les étapes pédagogiques décrivent surtout le rôle d’une activité dans une séquence ; recommandation de les porter au niveau activité/session.
- Ajout du rapport `AUDIT_CLASSIFICATION_PEDAGOGIQUE_MATHS_V15.51.0.md`, de la matrice exhaustive `validation/classification-pedagogique-maths-v15.51.0.csv` et du contrôle `scripts/audit-math-learning-stages-v15.51.0.py`.
- Aucun exercice, corrigé, barème, seuil de réussite ou mécanisme de correction IA modifié.
- Aucun appel API OpenAI/Supabase ; aucun test navigateur ou correction IA en direct.

## V15.50.0 — Progression pédagogique : étape de transfert
- Extension de la taxonomie pédagogique à une cinquième étape explicite : `transfer` (Transférer).
- Les parcours des chapitres déclarent désormais la possibilité d'aller jusqu'au transfert, en plus de découvrir, comprendre, s'entraîner et vérifier.
- Aucun des 858 exercices n'a été automatiquement reclassé : les questions restent `practice` tant qu'une revue pédagogique individuelle n'a pas confirmé qu'elles exigent un véritable transfert.
- Version du schéma de taxonomie portée à 1.1.
- Ajout d'un audit et d'un contrat de classification pour éviter de confondre difficulté, format technique et transfert cognitif.
- Aucun appel API OpenAI/Supabase ; aucun test navigateur ou correction IA en direct.


## V15.49.0 — Audit de la variété cognitive

- Analyse des 858 questions et 79 compétences : niveaux déclarés, formats d’exercice et étapes pédagogiques.
- 76/79 compétences présentent plusieurs niveaux ; 12/79 ne déclarent qu’un seul format technique.
- Constat transversal : les 858 questions sont toutes marquées `practice`, ce qui ne permet pas de distinguer découverte, entraînement, réinvestissement et transfert.
- Détection heuristique de 24 paires de consignes lexicalement proches à examiner manuellement ; aucune n’est déclarée doublon certain.
- Signalement des deux compétences mathématiques à deux questions et des pistes de diversification en justification et transfert.
- Aucun exercice, corrigé, barème ou identifiant n’a été modifié.
- Ajout du rapport, de deux matrices CSV et du script d’audit.
- Aucun appel API OpenAI/Supabase ; aucun test navigateur.

## V15.48.0 — Audit transversal des compétences et de la maîtrise

- Audit des 858 questions des quatre matières : français (199), mathématiques (281), sciences (152) et néerlandais (226), réparties dans 35 chapitres.
- Vérification des identifiants : aucun identifiant manquant ou dupliqué, aucun groupe de compétence singleton, aucune répétition exacte de prompt au sein d’une même compétence.
- Correction du critère de diversité de la maîtrise : les deux questions distinctes doivent désormais être présentes dans les trois tentatives les plus récentes, comme la moyenne de maîtrise.
- Les seuils internes restent configurables à 75/85 % et 2/3 tentatives ; aucun contenu pédagogique, barème ou identifiant de question n’a été modifié.
- Ajout du rapport transversal, de la matrice CSV et du script de contrôle automatisé.
- Aucun appel API OpenAI/Supabase et aucun test navigateur.


## V15.47.0 — Correspondance des compétences de sciences

- Audit de 152 questions de sciences réparties en 8 chapitres et 18 identifiants de compétence.
- Ajout d'une matrice de correspondance fonctionnelle avec les six domaines des Socles et les familles de savoir-faire Appréhender, Investiguer et Structurer.
- Signalement des déséquilibres de couverture en énergie, matière, classification, air/eau/sol et histoire des sciences.
- Aucun exercice, barème, rubrique ou identifiant historique modifié.
- Ajout du rapport, du CSV de validation et du script d'audit automatisé.
- Aucun appel API OpenAI/Supabase.


## V15.46.0 — Correspondance des compétences de français

- Audit de 199 questions de français réparties en 8 chapitres et 25 compétences.
- Ajout d'une matrice de correspondance fonctionnelle avec les familles officielles lecture, écoute et écriture.
- Signalement de la granularité trop large en grammaire et orthographe et des recouvrements entre cohésion, organisation et lecture.
- Aucun contenu de question, barème ou identifiant historique modifié.
- Ajout du rapport, du CSV de validation et du script d'audit automatisé.
- Aucun appel API OpenAI/Supabase.


## V15.45.0 — Correspondance des compétences mathématiques
- Audit de correspondance des 25 compétences internes de mathématiques avec les rubriques du Socle (N1/N2/N3, FS1/FS2/FS3, G1/G2 et T), à partir des sources officielles disponibles et des consignes CE1D publiées.
- Regroupement de sept compétences à question unique dans leurs compétences parentes cohérentes : développement/distributivité avec expressions littérales ; modélisation avec équations ; propriétés générales des quadrilatères avec figures ; évolutions et comparaisons de pourcentages avec proportionnalité ; représentations fractionnaires avec fractions ; justification de données avec lecture statistique.
- Conservation du libellé spécifique de chaque question via `competencyDetailName` ; ajout d'une référence Socle proposée pour faciliter la traçabilité.
- Aucune question, réponse, explication, rubrique de correction ou valeur de points n'a été créée ni modifiée.
- Les trois compétences de probabilités sont explicitement signalées comme correspondances à confirmer dans les consignes applicables au CE1D 2027.

## V15.44.0 — Fiabilisation de la maîtrise des compétences
- Une compétence ne peut plus être confirmée par la répétition de la même question : au moins deux questions distinctes sont désormais nécessaires, en plus du seuil de points et du nombre minimal de tentatives.
- Les réponses enregistrent un identifiant stable de question pour permettre de mesurer la diversité réelle des preuves d’apprentissage.
- Le suivi des compétences affiche explicitement les cas où la banque ne contient pas encore deux questions distinctes.
- Sept compétences mathématiques ne disposent actuellement que d’une seule question associée : elles restent non certifiables automatiquement tant que la banque n’est pas enrichie.
- L’audit distingue la structure interne de l’application de l’alignement officiel, qui nécessite une validation pédagogique sur les référentiels CE1D/Socles.

## V15.43.0 — Audit transversal des réussites et unités de progression
- Correction du comptage des badges : une réponse/question terminée compte comme un exercice, une séance pouvant en contenir plusieurs.
- Moyennes et seuils de résultats recalculés à partir des points obtenus et possibles, avec prise en compte des points partiels IA.
- Badges de résultats, de polyvalence et objectifs personnalisés alignés sur les questions réellement traitées ; les badges de régularité restent fondés sur les jours/séances.
- Compatibilité des anciennes tentatives conservée : lorsqu'aucun détail de réponse n'est disponible, la tentative historique reste une unité de référence.
- Audit statique transversal ajouté ; aucune progression historique n'est supprimée ou réécrite.

## V15.42.0 — Renforcement du correcteur IA français
- Instructions renforcées contre la double pénalisation et pour séparer contenu et langue.
- Prise en compte des réponses alternatives ; aucune notation autonome de la longueur si elle n'est pas dans le barème.
- Audit statique du post-traitement serveur et six scénarios de référence non exécutés sur le modèle.
- Aucun changement des barèmes ni appel API OpenAI/Supabase.


## V15.41.0 — Audit des barèmes de français
- Audit des 24 questions à réponse construite et de leurs 106 critères (153 points).
- Revue des 35 exercices de compréhension de lecture.
- Trois consignes de production avec longueur chiffrée signalées pour arbitrage ; aucun barème n'a été modifié sans validation pédagogique.
- Ajout du rapport d'audit et de la matrice détaillée.
- Aucun appel API OpenAI/Supabase.


## V15.40.0 — Audit des barèmes de sciences
- Audit des 39 questions à réponse construite / 170 critères.
- Deux précisions de barème : explication du biais expérimental dans `demarche-var07` ; croisement explicite des deux documents dans `environnement-var03`.
- Ajout d'une matrice de revue complète et d'un rapport pédagogique.
- Aucun changement des points ni des réponses de référence.
- Aucun appel API OpenAI/Supabase.

## V15.39.0 — Audit des barèmes de mathématiques
- Audit des 44 questions à réponse construite / 156 critères de mathématiques.
- Deux imprécisions corrigées : vérification du rapport dans le problème de dosage sirop/eau ; ancrage du critère d'interprétation statistique dans les résultats et leur contexte.
- Matrice CSV détaillée et rapport d'audit ajoutés.
- Sommes de points conformes ; aucun changement de total ni de réponse attendue.
- Aucun appel API OpenAI/Supabase.

## V15.38.0 — Précision des barèmes de production orale en néerlandais
- Audit statique des 175 questions à réponse construite et de leurs 626 critères : les sommes de points correspondent aux totaux des questions.
- Identification de 15 critères génériques identiques dans des questions distinctes de production orale néerlandaise.
- Remplacement par des critères ciblés sur la question : nom, lieu de résidence, loisir, transport, matière, passé, futur, heure, nourriture, entourage, météo, musique, fréquence, métier et motivation.
- Les formulations équivalentes restent acceptées ; les erreurs mineures qui ne gênent pas la compréhension ne sont pas automatiquement pénalisées.
- Ajout d'un audit statique dédié (62/62 contrôles réussis) et d'un rapport sur les 175 barèmes / 626 critères ; corpus de référence maintenu à 14 cas et explicitement non validé par un enseignant.
- Aucun appel API OpenAI/Supabase.

## V15.37.0 — Pré-audit pédagogique des annotations de correction IA
- Relecture des 14 cas au regard du libellé exact de chaque critère.
- Correction de trois propositions trop généreuses ou insuffisamment justifiées : critère PGCD composite partiellement rempli, résultats seuls sans démarche, lien avec un seul indice dans la compréhension écrite.
- Remplacement des fractions non prévues par le barème par une proposition stricte, explicitement soumise à arbitrage humain.
- Ajout d'une synthèse d'audit pédagogique par cas et actualisation de la grille de validation humaine.
- Statuts : 7 conformes, 4 conformes sous réserve, 3 à arbitrer.
- Aucun appel API OpenAI/Supabase ; aucun test navigateur ou E2E.

## V15.36.0 — Extension du corpus de référence de correction IA aux quatre matières
- Extension du jeu de réponses de référence à 14 cas, avec des exemples complémentaires en français, mathématiques, sciences et néerlandais.
- Ajout de cas de réponses alternatives, partielles et de compréhension orale fondés sur les questions, critères et supports réellement présents dans la banque.
- Versionnement cohérent du jeu JSON et mise à jour de son audit statique ; contrôle explicite de la présence des quatre matières.
- Création d'une grille CSV détaillée, une ligne par critère, pour la validation humaine, ainsi que d'un guide de revue.
- Les points proposés restent non validés par un enseignant et ne sont pas injectés dans le moteur de correction.
- Aucun appel à l'API OpenAI ni à Supabase ; aucune correction réelle n'a été exécutée.

## V15.35.0 — Grille de validation humaine de la correction IA

- Ajout d'une grille CSV critère par critère pour les six cas fictifs de référence, avec colonnes de décision, note et commentaire enseignant.
- Ajout d'un guide de revue décrivant les règles de validation et les limites des critères composites.
- Révision de la proposition de notation du cas de protocole scientifique incomplet : les critères composites ne reçoivent pas de fraction arbitraire sans validation.
- Les annotations restent explicitement non validées et ne modifient pas les règles de notation en production.
- Aucun appel OpenAI ou Supabase effectué ; aucun crédit API consommé.

## V15.34.0 — Jeu de référence pour la correction IA

- Création d'un jeu de six réponses fictives annotées par critère, adossées à deux barèmes réels (PGCD en mathématiques et protocole d'isolation thermique en sciences).
- Couverture : méthode alternative valide, crédit partiel, résultat sans démarche, protocole alternatif, conditions expérimentales insuffisantes et mots-clés sans raisonnement.
- Ajout de `scripts/reference-answer-set-audit.py` : vérifie l'alignement des cas avec les barèmes actuels, les maxima, les totaux et la présence des justifications.
- Les annotations sont des propositions de référence et nécessitent une validation enseignante ; elles ne constituent pas une mesure de performance du modèle.
- Aucun appel OpenAI ou Supabase effectué ; aucun crédit API consommé.

## V15.33.0 — Audit des cas limites de notation IA

- Ajout d'un audit local des garde-fous de notation : plafonds par critère, critères omis, identifiants inconnus, doublons et recalcul du score global.
- Mise à l'épreuve sur des scénarios fictifs ancrés dans les barèmes réels de mathématiques (PGCD) et de sciences (protocole expérimental).
- 22 contrôles statiques réussis ; 175 réponses construites vérifiées, sans barème manquant ni écart de total.
- Aucun appel OpenAI ou Supabase effectué. La qualité sémantique du modèle (méthodes alternatives et erreurs en cascade) reste à valider avec des réponses annotées, sans test API dans cette étape.

## V15.32.0 — Robustesse du crédit partiel et des raisonnements alternatifs

- Renforcement du prompt de correction par critères : crédit partiel justifié, méthodes alternatives, équivalences mathématiques, erreurs en cascade, unités et distinction entre résultat et démarche.
- En sciences, évaluation du sens des relations et concepts plutôt que de mots-clés isolés.
- Maintien de l'exigence de preuves observables et des plafonds de points par critère et pour la question.
- Ajout d'un audit statique dédié à ces garde-fous. Aucun appel OpenAI ou Supabase n'a été effectué ; aucun crédit API consommé pour cette étape.
- Aucun contenu de question ni barème modifié.

## V15.31.0 — Application des consignes linguistiques à la correction par critères

- Correction du prompt système du mode `rubric` : il intègre désormais `languageInstruction`, qui était auparavant appliquée uniquement au mode de correction rédactionnelle.
- Les réponses construites en néerlandais sont ainsi évaluées au niveau CE1D A2- ; le retour reste en français et les exemples linguistiques en néerlandais.
- Ajout de `scripts/rubric-language-instruction-audit.py` pour détecter toute régression sur ce point.
- Aucun contenu pédagogique ni barème modifié.

## V15.30.0 — Fiabilisation du contrat de correction IA

- Correction du parcours d’examen blanc : transmission du corrigé attendu (`q.answer`) et de l’explication pédagogique (`q.explanation`), auparavant absents de l’appel direct à `correct-writing`.
- Alignement sur le parcours d’entraînement : mode `rubric`, matière explicite, langue (`nl` pour le néerlandais) et grille de critères complète.
- Ajout d’un audit automatisé du contrat entre les parcours d’écriture et la fonction Supabase `correct-writing`.
- Vérification des 175 questions à réponse construite et de l’unicité des identifiants explicites ou générés des critères.
- Aucun contenu de la banque ni barème modifié.

## V15.29.0 — Audit des barèmes et correction linguistique IA

- Correction d’un défaut dans les examens blancs : le correcteur IA recevait systématiquement `language: fr`, y compris pour les productions néerlandaises.
- Le parcours transmet maintenant `language: nl` lorsque la question appartient au néerlandais ; le backend peut ainsi appliquer ses consignes de correction A2-.
- Audit des 175 réponses construites et de leurs 626 critères : tous les exercices ont une grille, les sommes des critères correspondent au total de points, les descriptions sont présentes et aucun critère n’a de valeur négative.
- Ajout de `scripts/written-rubric-audit.py` pour reproduire ces contrôles.
- Aucun contenu de question ni barème n’a été modifié.

## V15.28.0 — Audit des familles d’exercices et clarification des consignes

- Analyse des 858 questions selon compétence, type d’exercice, niveau, chapitre et formulation.
- Détection de deux formulations génériques « Kies de juiste zin » et de deux formulations identiques « Wat betekent « morgen » ? » en néerlandais.
- Clarification des quatre consignes concernées sans modifier les réponses attendues, les barèmes, les identifiants ou les compétences ciblées.
- Les groupes d’exercices nombreux au sein d’une même compétence ont été examinés : une compétence commune n’est pas assimilée à un doublon lorsque les tâches, contextes ou raisonnements diffèrent.
- Ajout d’un rapport d’audit dédié. Aucun exercice n’a été supprimé.

## V15.27.0 — Stabilisation statistique des examens blancs

- Simulation de 500 examens longs de mathématiques avec le générateur réel reproduit à partir de ses règles de sélection.
- Constat : les domaines étaient proches des cibles, mais les tâches complexes étaient sous-représentées en moyenne (environ 8,9 % pour une cible de 10,8 %).
- Ajustement du score de sélection : 40 % pour l'équilibre entre domaines et 60 % pour l'équilibre des profils de tâches (au lieu de 62 % / 38 %).
- Sur 500 simulations après ajustement : 41 questions à chaque tirage, 5 questions au livret 1, diversité de modèles complète selon l'indicateur de normalisation utilisé, et répartition moyenne des domaines/tâches plus proche des cibles.
- Aucun changement au contenu, aux barèmes, aux règles de calculatrice ou à l'exclusion des questions `practice-only`.
- Limite : les simulations sont des tests de logique de sélection hors navigateur ; elles ne valident pas la qualité pédagogique de chaque tirage ni les services Supabase/OpenAI.

## V15.26.0 — Éligibilité cohérente dans tous les examens blancs

- Audit du parcours de génération : les examens longs de mathématiques excluaient déjà les questions `practice-only`, mais le générateur commun des examens courts et de l'examen blanc complet ne les filtrait pas.
- Correction de la sélection commune : les questions marquées `taxonomy.examEligibility = "practice-only"` sont désormais exclues dès la sélection et dans le mécanisme de secours.
- Le filtre est également appliqué dans `pickExamQuestions`, afin de protéger les autres parcours qui réutilisent cette fonction.
- Les exercices concernés restent disponibles dans les entraînements ; aucune question ni aucun barème n'a été supprimé.
- Vérification des contraintes du format long de mathématiques : 41 questions, trois livrets de 15, 85 et 100 minutes, Nombres sans calculatrice au livret 1, calculatrice autorisée aux livrets 2 et 3, plafond de 15 % du barème au livret 1.
- Confirmation dans le code que les réponses construites nécessitent l'analyse IA et que les points attribués proviennent de son estimation ; l'auto-évaluation guidée ne rapporte pas de points.
- Contrôles de sélection, de syntaxe, de cohérence des versions et d'intégrité de l'archive.

## V15.25.0 — Audit d'éligibilité des exercices d'entraînement

- Audit de la représentativité de 86 groupes de compétences dans les quatre matières.
- Défaut identifié dans la banque mathématique : 21 questions explicitement issues d'entraînements originaux ne portaient pas le marqueur `taxonomy.examEligibility`.
- Le générateur d'examens blancs lit précisément `taxonomy.examEligibility` ; ces questions pouvaient donc être considérées comme éligibles.
- Correction des 21 marqueurs en `practice-only` dans le champ réellement utilisé par le générateur.
- Aucun contenu ni barème modifié ; aucune question retirée de la banque d'entraînement.
- Contrôles de sélection, de structure, de syntaxe et d'intégrité ZIP.

## V15.24.0 — Harmonisation du suivi des compétences dans les quatre matières

- Audit de la couverture des réussites par compétence : le suivi détaillé était activé pour tous les chapitres de mathématiques, mais seulement pour certains chapitres de français et de sciences, et un seul chapitre de néerlandais.
- Extension du suivi par compétence à l'ensemble des 35 chapitres des quatre matières.
- Les compétences restent issues des identifiants et libellés existants de la banque ; aucun référentiel officiel ni seuil de réussite n'est inventé.
- Conservation des seuils configurables, du nombre de tentatives, de la pondération par points et des règles de validation.
- Ajout d'un rapport d'audit explicitant les limites de granularité de certaines compétences.
- Contrôles statiques, syntaxe JavaScript et intégrité de l'archive.

## V15.23.0 — Audit transversal des réussites et barèmes

- Audit des 35 chapitres des quatre matières et de leurs 858 questions.
- Correction du calcul des réussites par compétence : les pourcentages sont désormais pondérés par les points réellement obtenus, et non par le simple nombre de réponses entièrement correctes.
- Conservation de la rétrocompatibilité : les anciennes tentatives peuvent être recalculées à partir des réponses détaillées lorsqu'elles sont disponibles ; sinon, les anciens indicateurs sont conservés.
- Conservation de la règle de confirmation sur plusieurs tentatives et de la validation humaine pour les chapitres qui l'exigent.
- Aucun changement aux seuils, aux contenus de la banque ni aux examens blancs.
- Vérifications statiques et tests de cohérence.

## V15.22.0 — Audit statistiques et probabilités

- Audit de la banque existante : 38 questions de statistiques et traitement de données, 20 questions de probabilités.
- Ajout d'une méthode explicite pour calculer la médiane avec un effectif impair ou pair.
- Ajout de deux réponses rédigées : médiane d'une série impaire ; comparaison moyenne/médiane avec une valeur élevée.
- Ajout d'une réponse rédigée distinguant fréquence expérimentale et probabilité théorique.
- Exercices originaux balisés `practice-only`, exclus de la sélection automatique des examens blancs.
- Barèmes critériés cohérents avec les points et profils de tâches ; correction IA attendue pour les réponses rédigées, auto-évaluation informative uniquement.
- Contrôles de structure, unicité des identifiants, cohérence des barèmes et syntaxe JavaScript.

## V15.21.0 — Calcul littéral et équations

- Audit du chapitre Algèbre : expressions, distributivité, équations, modélisation et vérification.
- Ajout de trois exercices originaux : équation avec parenthèses, analyse d’une erreur de signe et mise en équation d’un énoncé.
- Corrigés détaillés, barèmes critériés et profils pédagogiques.
- Exercices marqués `practice-only` ; aucun impact sur la sélection des examens blancs.
- Références numérotées des Socles non attribuées sans validation documentaire directe.
- Version, pied de page, manifeste et cache du service worker actualisés.

## V15.20.0 — Fractions et proportionnalité

- Audit ciblé des fractions en contexte et des situations de proportionnalité.
- Ajout de quatre exercices originaux : fraction d’une quantité et complément, conversion fraction/décimal/pourcentage, recette proportionnelle et course de taxi avec forfait fixe (non-proportionnalité).
- Corrigés détaillés, barèmes critériés et profils pédagogiques.
- Exercices marqués `practice-only` : aucune modification de la sélection des examens blancs.
- Aucun numéro de compétence des Socles n’est attribué sans validation documentaire explicite.
- Version, pied de page, manifeste et cache du service worker actualisés.

## V15.19.0 — Échelles, agrandissements et réductions

- Audit ciblé de la proportionnalité géométrique : distinction entre rapport des longueurs, du périmètre et de l’aire.
- Ajout de quatre exercices originaux : distance réelle à l’échelle 1:25 000, distance sur plan à l’échelle 1:50 000, agrandissement de rapport 1,5 et réduction de rapport 0,4.
- Barèmes critériés et corrigés détaillés ; profils pédagogiques explicites.
- Les quatre nouveaux items sont `practice-only` et ne modifient pas le générateur d’examens blancs, faute de preuve suffisante de leur représentation spécifique dans les épreuves récentes.
- Mise à jour du numéro de version, du pied de page, du manifeste et du cache du service worker.

## V15.18.0 — Transformations géométriques

- Audit des transformations à partir de la matrice des Socles : translation et rotation peu représentées, effets sur les coordonnées à renforcer.
- Ajout de trois exercices originaux sur translation vectorielle, rotation de 90° et propriétés invariantes des isométries.
- Les nouveaux items sont marqués `practice-only` : ils enrichissent l’entraînement aux Socles sans modifier la sélection des examens blancs.
- Profils de tâches, réponses et explications intégrés ; aucun changement Supabase.
- Rapport : `AUDIT_TRANSFORMATIONS_GEOMETRIQUES_V15.18.0.md`.

## V15.17.0 — Audit ciblé géométrie, solides et grandeurs

- Audit des 48 questions de géométrie : repérage des répétitions sur la somme des angles, quadrilatères, symétries et limites des constructions sur repère.
- Audit des volumes : repérage de plusieurs calculs directs de pavés droits et de contextes d’aquariums proches.
- Transformation de `solides-q029` en problème inverse : retrouver la hauteur d’eau à partir du volume et de l’aire de base.
- Réponse construite à 3 points, barème critérié et profil pédagogique actualisé ; identifiant conservé pour préserver les références de progression.
- La question Pythagore reste disponible en entraînement mais exclue des examens blancs (`practice-only`).
- Rapport : `AUDIT_GEOMETRIE_SOLIDES_GRANDEURS_V15.17.0.md`.

## V15.16.0 — Atelier papier : constructions et grandeurs

- Ajout d’une fiche élève A4 de deux pages : constructions instrumentées, aire, périmètre et volume.
- Ajout d’un corrigé adulte imprimable séparément avec barèmes et étapes de construction.
- Accès intégré aux chapitres mathématiques Géométrie, Solides, Grandeurs et Fractions.
- Références confrontées aux questionnaires et guides officiels 2024–2026 et aux Socles de compétences.
- Banque de questions et progression non modifiées ; pas de changement Supabase.
- Rapport : `AUDIT_CONSTRUCTIONS_MESURES_MATHS_V15.16.0.md`.

## V15.15.0 — Renforcement géométrie et grandeurs

- Ajout de deux tâches rédigées originales de 5 points : angles formés par deux parallèles et une sécante ; comparaison de deux offres avec réductions successives.
- Chaque tâche possède un barème critérié, une ventilation 3 points de tâche complexe + 2 points de justification et utilise l’analyse IA obligatoire.
- Audit du périmètre : la question Pythagore `geometrie-q040` est conservée comme approfondissement facultatif, mais exclue des examens blancs car le théorème n’apparaît pas comme compétence explicite dans la matrice des Socles/guide CE1D 2026 consultée.
- Le générateur ignore désormais explicitement les questions marquées `examEligibility: practice-only`, sans les supprimer de l’entraînement.
- Banque : 841 exercices, dont 264 en mathématiques. Rapport : `AUDIT_GEOMETRIE_GRANDEURS_MATHS_V15.15.0.md`.

## V15.14.0 — Justification et argumentation en mathématiques

- Ajout de quatre exercices originaux de justification, un par domaine officiel.
- Réponses construites de 2 points avec critères explicites et analyse IA obligatoire.
- Clarification de la règle de profilage : le format technique ne détermine pas la nature pédagogique ; la justification est réservée aux demandes explicites d’explication, de preuve, d’argument ou d’interprétation étayée.
- Banque : 839 exercices, dont 262 en mathématiques.
- Rapport : `AUDIT_JUSTIFICATION_ARGUMENTATION_MATHS_V15.14.0.md`.

## V15.13.0 — Audit de la nature des tâches en mathématiques

- Cartographie des 258 questions de mathématiques en profils de points : ressources, tâches simples, tâches complexes et justification/argumentation, selon la structure du guide officiel 2026.
- Les profils sont ventilés par points et peuvent combiner plusieurs catégories dans une même question ; ils ne sont pas déduits du seul format technique (QCM, numérique, tableau, réponse rédigée).
- Le générateur d'examens blancs tient désormais compte de la nature des tâches en plus de la pondération par domaine officiel.
- Simulation de 1 000 examens : 41 questions, trois livrets, règles calculatrice et plafond du livret 1 conservés ; répartition moyenne des natures de tâches proche de la référence officielle.
- Ajout de `AUDIT_NATURE_TACHES_MATHEMATIQUES_V15.13.0.md` et du contrôle reproductible `scripts/audit-math-task-profile.py`.
- La banque reste à 835 exercices, dont 258 en mathématiques ; aucun exercice ni identifiant n'a été ajouté ou supprimé.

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

## V15.10.0 — Suppression du quota quotidien IA
- Suppression du plafond applicatif de 10 analyses IA par jour et par compte.
- Retrait de l’appel RPC PostgreSQL `consume_correct_writing_quota` et de la dépendance à `SUPABASE_SERVICE_ROLE_KEY`.
- Conservation de l’authentification parent Supabase, du CORS strict et de la clé OpenAI côté serveur.
- Les limites d’utilisation et la facturation relèvent désormais du compte OpenAI.
- La migration SQL historique du quota reste archivée mais n’est plus requise ni appelée.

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
