## V16.96.0 — CE1D 2023, géométrie et fractions (Q19–Q23)

- Ajout de 6 items officiels : propriété du triangle équilatéral, angles dans un parallélogramme et un triangle isocèle, fractions et assemblages de blocs.
- Supports originaux des questions 19 à 23 conservés.
- Q19 et Q21 gardent des barèmes de raisonnement avec crédits partiels.
- Q22 accepte 11/12 et sa formulation en toutes lettres.
- Q23 distingue les deux assemblages, avec 1 point par réponse.
- Calculatrice interdite, conformément au livret 1.
- Aucun changement au login, à Supabase, aux comptes, badges ou progressions.

## V16.94.0 — Questions officielles 2023, numération et traitement de données

- Ajout de 15 items issus des questions 1, 2, 3, 13 et 14 du livret 1 de 2023.
- Supports originaux conservés pour la suite figurée, le tableau statistique et le graphique de freinage.
- Q13 : effectif total 36, mode 2 et 10 familles ayant plus de 3 enfants ; le tracé du diagramme reste une tâche graphique non auto-corrigée.
- Q14a : 50 m à 100 km/h et 80 km/h pour une distance de freinage de 32 m.
- Q14b : barème en deux critères reprenant les distances officielles de 18 m et d’un peu plus de 12 m.
- Réponses confrontées au guide officiel de correction, pages 14 et 17.
- Livret 1 : calculatrice interdite. Aucun changement de compte, login, Supabase, badge ou progression.

## V16.92.0 — Tolérance améliorée pour les réponses construites
- Correction du contrôle des réponses textuelles : espaces, accents, ponctuation et variantes singulier/pluriel ne provoquent plus de faux négatifs lorsqu’ils ne changent pas le sens attendu.
- Tolérance limitée aux petites fautes de frappe dans les réponses courtes : comparaison mot à mot, conservation stricte des nombres et de la structure de réponse.
- Pour les expressions littérales mathématiques, normalisation des espaces, signes de multiplication et exposants usuels ; `8xy+12y` et `8xy + 12y` sont désormais reconnus comme identiques.
- Aucun assouplissement des QCM, tableaux numériques, constructions géométriques ou réponses rédigées avec barème/IA. Les variantes pédagogiques explicites restent gérées par `accepted`.
- Aucun changement des questions, identifiants, données de progression, badges, login ou Supabase.
- Contrôles statiques et tests ciblés de la fonction de comparaison ; pas de test navigateur/Supabase réel revendiqué.

## V16.91.0 — Questions officielles CE1D Mathématiques 2023, livret 1

- Ajout de 21 items issus des questions 8 à 12 et 15 à 18 du questionnaire officiel 2023, livret 1.
- Réponses et explications confrontées au guide officiel de correction 2023 (livret 1).
- Questions à réponses construites conservées avec un barème explicite et des critères de correction partielle lorsque le guide les décrit ; elles ne sont pas transformées en QCM.
- Mention de la politique calculatrice : interdite pour le livret 1.
- Pondération annuelle conservée : 2026 ×5, 2025 ×4, 2024 ×3, 2023 ×2, 2022 ×1 ; le moteur existant `mathSourcePriority()` reconnait déjà 2023.
- Aucun changement des identifiants existants, du login, de Supabase, des comptes, des progressions ou des badges.
- Contrôles statiques : JSON de la banque, unicité des identifiants, syntaxe JavaScript et intégrité ZIP. Aucun test navigateur/Supabase réel revendiqué.
- Rapport : `INTEGRATION_QUESTIONS_OFFICIELLES_MATHS_2023_LIVRET1_V16.91.0.md`.

## V16.90.0 — Supports visuels et constructions officielles 2024
- Ajout des pages originales du questionnaire 2024, livret 2, pour Q11 à Q17 dans les exercices correspondants.
- Création d'une fiche imprimable dédiée aux constructions Q18 à Q20 avec les supports originaux et les barèmes officiels.
- Les constructions sont explicitement exclues de l'auto-correction textuelle ; validation humaine/papier requise.
- Aucun changement de login, Supabase, progression ou badges.

# CHANGELOG — Cap CE1D 2027

## V16.93.0 — Questions officielles CE1D Mathématiques 2023, livret 1 : géométrie visuelle
- Ajout de trois items de Q4 : translation (triangle 5/13), symétrie orthogonale (triangles 2/20) et symétrie centrale (triangle 14).
- Ajout de Q5b : angle de rotation du moulin 2, réponses officielles acceptées 72° ou −288°.
- Intégration des pages originales Q4 et Q5 en ressources locales.
- Correction officielle consultée : guide 2023, page 14 ; les questions graphiques non encore adaptées ne sont pas artificiellement converties en QCM.
- Aucun changement des comptes, du login, de Supabase, des progressions ou des badges.


## V16.90.0 — CE1D Mathématiques 2024, livret 2
- Ajout de 14 sous-items officiels des questions 11 à 17 : droites remarquables, angles, statistiques, moyenne, aires et volumes.
- Réponses et explications vérifiées au regard du guide officiel 2024 (pages 16 à 18).
- Métadonnées de provenance et d’éligibilité aux examens blancs ; calculatrice autorisée.
- Les questions visuelles Q6 à Q8 et les constructions Q18 à Q20 sont reportées pour préserver les supports originaux et la correction appropriée.
- Aucun changement du login, de Supabase, des progressions ou des badges.

# CHANGELOG — Cap CE1D 2027

## V16.88.0 — CE1D Mathématiques 2024, livret 1
- Ajout de 17 sous-items officiels des questions 1 à 5, 9 et 10 du livret 1 2024.
- Réponses et explications confrontées au guide officiel de correction 2024.
- Identification `official-verbatim`, session 2024, livret 1 ; éligibilité au générateur d’examens blancs selon la priorité annuelle 2026 > 2025 > 2024 > 2023 > 2022.
- Politique calculatrice : non autorisée (livret 1).
- Aucun changement de l’authentification, Supabase, des progressions, des badges ou des contenus des autres matières.

## V16.87.0 — Questions officielles 2025 du livret 2 avec supports visuels (Q6, Q8, Q10, Q14, Q15)

- Ajout de neuf items officiels issus du livret 2 2025 : quatre sous-items de Q6 (coordonnées sur une droite), deux sous-items de Q8 (symétrie d’axe vertical), Q10a (lecture du graphique), Q14 (aire d’une figure composée) et Q15 (estimation de superficie).
- Conservation des pages originales du questionnaire pour les questions dépendant d’un graphique ou d’un repère : les figures ne sont pas remplacées par une description reconstruite.
- Réponses et explications vérifiées à partir du guide officiel : Q6 A = (−1 ; 0), N = (3 ; 3), abscisse de F = −5, C = (−8 ; 5) ; Q8 B’ = (−5 ; −3), C’ = (56 ; 100) ; Q10a = équipe de Matéo ; Q14 = 50 unités carrées ; Q15 = estimation acceptée entre 900 et 1 000 km².
- Q14 et Q15 conservent une réponse construite et un barème explicite ; elles ne sont pas présentées comme des QCM. La correction automatique/IA reste une estimation et ne remplace pas l’application intégrale du barème officiel.
- Banque : 932 questions au total ; 313 questions de mathématiques ; 23 questions/sous-questions officielles de mathématiques intégrées.
- Mise à jour des métadonnées de provenance, de l’historique, du fichier de version et des pieds de page. Aucun changement de compte, login, progression ou schéma Supabase.
- Contrôles statiques : syntaxe JavaScript, identifiants uniques, présence des images et intégrité ZIP. Aucun test réel du navigateur ni des services connectés n’est revendiqué.

## V16.86.0 — Questions officielles 2025 du livret 2 (Q9, Q13, Q17)

- Ajout de la question 9 sur les effectifs, fréquences et le mode, avec les 40 choix reproduits et les résultats du guide officiel.
- Ajout des deux items de la question 13 sur le volume du cylindre et l’effet du doublement de la hauteur.
- Ajout des deux items de la question 17 sur l’erreur de priorité opératoire et sa justification.
- Distinction conservée entre réponses fermées auto-corrigeables et réponse construite.
- Source : CE1D Mathématiques 2025, Livret 2, questionnaire et guide de correction officiels.
- Aucun changement des comptes, du login, de Supabase ou des données de progression.

## V16.85.0 — Intégration de quatre sous-questions officielles 2026 avec supports visuels

- Ajout de 4 sous-questions du livret 2 du CE1D Mathématiques 2026 : Q6a (vue de dessus), Q7a (développement de dé qui ne respecte pas la règle des faces opposées) et Q8a–Q8b (quadrilatère MNOP et triangle EHM).
- Conservation des pages originales du questionnaire en images haute définition dans `assets/official/` ; les figures, couleurs, dispositions et propositions visuelles ne sont donc pas remplacées par une description textuelle.
- Réponses et explications contrôlées avec le guide officiel de correction 2026 : Q6a = 3e proposition ; Q7a = 2e développement ; Q8a = carré ; Q8b = scalène rectangle.
- Barème intégré : 1 point par sous-question ; politique calculatrice « autorisée » (livret 2). Métadonnées de provenance `official-verbatim`, année 2026, livret 2 et éligibilité au générateur d’examens blancs.
- Les parties Q6b (construction de la vue de face, 2 points) et Q7b (compléter trois faces du dé, 2 points) restent visibles dans les supports originaux, mais ne sont pas transformées en exercices auto-corrigés : leur évaluation graphique exige une correction adaptée.
- Banque : 918 questions au total ; 299 questions de mathématiques ; 14 questions officielles de mathématiques intégrées (10 précédentes + 4 nouvelles sous-questions).
- Aucun compte, historique, progression, identifiant de réussite ni schéma Supabase modifié. Contrôles statiques uniquement ; aucun test réel du navigateur ou des services connectés n’est revendiqué.

## V16.84.0 — Ajout de la question officielle 2025 Q5 en mathématiques

- Ajout de la question 5 du livret 1 du CE1D Mathématiques 2025, vérifiée visuellement sur la page originale du questionnaire fourni. Les trois expressions et les choix proposés sont conservés.
- Réponses attendues : −5 ; −36 ; 2⁴. Explication pédagogique ajoutée sur le signe devant une puissance et la division de puissances de même base.
- Métadonnées de provenance `officialSource` et `taxonomy.sourceType=official-verbatim`, année 2025, Q5, livret 1 ; question éligible au générateur d’examens blancs et soumise à la priorité 2026 > 2025 > 2024 > 2023 > 2022.
- La question est proposée en réponse construite à trois éléments (3 points), et non transformée en QCM : le document officiel demande d’entourer un choix pour chacune des trois expressions.
- Aucun compte, historique, progression, identifiant de réussite ou schéma Supabase modifié.
- Vérifications statiques et structurelles uniquement ; pas de test réel du navigateur ni des services connectés. Le guide de correction doit encore faire l’objet d’un repérage visuel précis pour rattacher une référence de page au corrigé officiel.

## V16.83.0 — Intégration du premier lot de questions officielles de mathématiques

- Intégration de 9 questions officielles des livrets 1 des CE1D 2026 (5 questions) et 2025 (4 questions), retranscrites à partir des questionnaires fournis.
- Les questions conservent leur année, numéro officiel, livret, barème, consigne et corrigé attendu ; leur provenance est identifiée dans `officialSource` et `taxonomy.sourcePeriod`.
- Réponses structurées pour les calculs et encadrements, sélection multiple pour la notation scientifique 2026, et réponse textuelle pour les comparaisons et fractions 2025.
- Pondération de sélection renforcée dans l'examen blanc long : 2026 > 2025 > 2024 > 2023 > 2022 ; priorité calculée à partir de l'année officielle explicite, sans confondre les anciennes questions génériques marquées « 2022-2026 » avec des questions 2026.
- Correction du filtre du livret 1 : les tâches de calcul littéral/équations du domaine officiel « Les nombres » peuvent désormais être sélectionnées, en plus de la numération et du calcul numérique.
- Aucun compte, historique, progression ou schéma Supabase modifié.
- Les questions officielles avec figures, tableaux ou documents graphiques ne sont pas encore importées dans ce lot : elles seront ajoutées avec leurs supports originaux pour éviter de perdre des informations visuelles lors de la transcription.

## V16.82.0 — Complément des rattachements Socles en mathématiques
- Complétion des 13 rattachements numériques manquants identifiés en V16.81.0, à partir de la matrice Socles de mathématiques déjà présente dans l’archive.
- Distinction conservée entre 11 correspondances directes et 2 rattachements indirects (situation taxi non proportionnelle et fréquence observée/probabilité théorique).
- Ajout du rapport `AUDIT_RATTACHEMENTS_SOCLES_MATHS_V16.82.0.md` et de la matrice exhaustive `MATRICE_AUDIT_QUESTION_PAR_QUESTION_MATHS_V16.82.0.csv`.
- 285 questions conservées ; aucun énoncé, corrigé, barème, difficulté, politique calculatrice, progression ni donnée Supabase modifié.
- Contrôles statiques uniquement ; pas de test réel du navigateur ou des services connectés.

## [16.81.0] — Audit de couverture réelle des compétences en mathématiques
- Revue des 285 questions en distinguant compétence parente, micro-compétence taxonomique et rattachement aux Socles.
- Identification de 13 questions sans code Socles explicite ; aucun code ajouté par supposition.
- Ajout d’une matrice exhaustive question par question et d’un rapport détaillé.
- Aucun contenu pédagogique, barème, identifiant de maîtrise ou donnée de progression modifié.
- Contrôles statiques uniquement ; PDF Socles et épreuves complètes non présents dans l’archive.

## [16.80.0] — Harmonisation des aides en néerlandais
- Correction de huit fragments de consignes néerlandaises restés dans les indices/remédiations après la traduction des questions.
- Les mots et phrases cibles restent en néerlandais ; les indications adressées à l’élève sont en français.
- Rapport transversal actualisé : `AUDIT_TRANSVERSAL_4_MATIERES_V16.80.0.md`.

## [16.79.0] — Audit transversal des quatre matières
- Analyse de la répartition des 904 questions, des formats, niveaux de difficulté, aides et métadonnées de compétences.
- Personnalisation de 19 indices génériques en sciences ; aucun énoncé, choix, réponse, barème ou identifiant modifié.
- Rapport : `AUDIT_TRANSVERSAL_4_MATIERES_V16.79.0.md`.
- Les vérifications sont statiques ; la conformité aux Socles/CE1D et les tests navigateur/Supabase restent à effectuer.

## [16.78.0] — Audit des 50 réussites et badges
- Audit des 50 badges intégrés : 50 intitulés et identifiants distincts, seuils et conditions de déblocage examinés.
- Vérification des calculs de progression, résultats, compétences, régularité et examens.
- Fiabilisation des regroupements journaliers et hebdomadaires avec une clé de date locale explicite, indépendante du formatage régional et de la conversion UTC.
- Rapport détaillé : `AUDIT_50_BADGES_V16.78.0.md`.
- Aucune migration ni suppression de données ; les badges déjà acquis restent conservés.
- Contrôles statiques uniquement ; aucun test navigateur/Supabase réel effectué.

## [16.77.0] — Traduction française des consignes néerlandaises
- Relecture des 226 questions de néerlandais.
- Traduction en français de 87 consignes/formulations interrogatives initialement en néerlandais, sans traduire les mots, phrases, textes et dialogues cibles.
- Nettoyage des introductions de chapitres dont les notes indiquaient à tort que certaines consignes restaient en néerlandais.
- Aucun choix, réponse, explication, indice, remédiation, rubrique, barème, login, progression ou donnée Supabase modifié.
- Contrôles statiques JavaScript et ZIP ; tests navigateur/audio non réalisés.

## [16.76.0] — Audit transversal du néerlandais
- Audit interne des 226 questions réparties dans dix chapitres.
- Ajout du champ `type: choice` à 60 QCM dont la taxonomie et les choix étaient présents mais le type explicite absent.
- Clarification dans les introductions du rôle du français (explications) et du néerlandais (langue cible).
- Aucun énoncé, choix, réponse, explication, barème, login, progression ou donnée Supabase modifié.
- Contrôles statiques JavaScript et ZIP ; tests navigateur/audio non réalisés.

## [16.75.0] — Audit transversal du français
- Audit interne des 211 questions réparties dans huit chapitres.
- Personnalisation des indices et remédiations de 20 questions qui utilisaient encore des aides génériques.
- Vérification de la présence de rubriques sur les 36 tâches identifiées comme réponses construites ou productions écrites.
- Aucun énoncé, choix, réponse, barème, progression, badge, login ou donnée Supabase modifié.
- Contrôles statiques JavaScript et ZIP ; tests navigateur, audio et correction IA non réalisés.

## [16.74.0] — Audit transversal des sciences
- Audit interne des 182 questions réparties dans huit chapitres.
- Correction du champ `type` manquant sur trois QCM du chapitre Corps humain et santé.
- Ajout d’un rappel non bloquant des prérequis dans le chapitre Environnement.
- Aucun énoncé, choix, réponse, explication, barème, login, progression ou donnée Supabase modifié.
- Contrôles statiques des scripts et de l’intégrité de l’archive ; tests navigateur/Supabase non réalisés.

## [16.73.0] — Audit transversal des prérequis mathématiques
- Audit des 285 questions des neuf chapitres de mathématiques : volumes, difficultés, niveaux, formats et politiques calculatrice.
- Ajout d’un rappel non bloquant des prérequis de fractions dans l’introduction du chapitre Grandeurs et proportionnalité.
- Mise à jour de la matrice des prérequis.
- Aucun changement des questions, réponses, barèmes, progression enregistrée, badges, login ou données Supabase.
- Contrôles statiques : scripts JavaScript et intégrité ZIP. Tests navigateur/Supabase non réalisés.

# Version 16.72.0 — Grandeurs, conversions, aires et volumes (09/12/2026)

- Grandeurs et mesures : ajout d'une méthode distincte pour convertir les longueurs, les aires et les volumes (facteurs 10, 100 et 1 000), avec repères dm²/cm², dm³/cm³ et litres.
- Solides : ajout d'une démarche pour résoudre les problèmes à plusieurs étapes, décomposer un solide composé, traiter les parties ajoutées ou retirées et contrôler les unités.
- Exemple corrigé de volume d'un solide composé ; rappel du rôle de la calculatrice lorsqu'elle est autorisée.
- Aucun exercice, réponse, barème ou profil de points n'a été ajouté ou modifié. Login, progression, réussites, examens et données Supabase inchangés.
- Contrôles statiques : JSON, sections/taxonomies, scripts JavaScript, 904 questions, version/cache et intégrité ZIP. Tests navigateur réels non exécutés.

# Version 16.71.0 — Raisonnement géométrique guidé (09/12/2026)

- Géométrie : ajout d'une méthode en cinq étapes pour rédiger une justification (données, objectif, propriété et conditions, application, conclusion).
- Ajout de deux exemples corrigés : angles à la base d'un triangle isocèle ; réciproque de la caractérisation du parallélogramme par ses diagonales.
- Ajout d'un auto-contrôle qui distingue observation d'une figure et preuve, propriété directe et réciproque, et rappelle les conditions nécessaires.
- Les ateliers existants de constructions au compas, raisonnement géométrique et solides restent inchangés. Les constructions papier demeurent soumises à correction humaine.
- Aucune question, réponse, pondération, note, réussite, progression, connexion ou donnée Supabase n'a été modifiée.
- Contrôles statiques : données JSON, section et taxonomie, syntaxe JavaScript, banque de questions, cache hors ligne et intégrité ZIP. Tests navigateur réels non exécutés.

# Version 16.70.0 — Approfondissement statistiques et probabilités (09/12/2026)

- Statistiques : ajout d'une méthode pour choisir entre moyenne, médiane, mode et étendue selon la question ; exemple d'une valeur extrême qui influence la moyenne.
- Statistiques : explicitation des limites d'une enquête et de la représentativité d'un échantillon ; distinction entre fréquence observée et généralisation à une population.
- Probabilités : ajout d'une méthode pour interpréter les écarts entre fréquence observée et probabilité théorique, comprendre l'indépendance des lancers et éviter le sophisme du joueur.
- Les ateliers autonomes existants sont conservés ; aucune question de la banque n'est ajoutée ou modifiée.
- Aucun changement des points, examens blancs, réussites, profils, authentification, synchronisation ou configuration Supabase.
- Contrôles : données JSON, sections et taxonomies, syntaxe JavaScript, total des questions et intégrité ZIP. Tests navigateur réels non exécutés.

# Version 16.69.0 — Approfondissement fractions et proportionnalité (09/12/2026)

- Fractions : démarche en cinq étapes pour résoudre un problème à plusieurs fractions et changer correctement de tout de référence lorsque l'énoncé parle du « reste ».
- Grandeurs et proportionnalité : contrôle préalable du rapport constant, du cas zéro et des frais fixes avant d'utiliser un produit en croix.
- Ajouts intégrés aux leçons détaillées et à leur taxonomie ; aucune question n'a été ajoutée ou modifiée.
- Aucun changement des scores, badges, examens, profils, authentification, synchronisation ou configuration Supabase.
- Contrôles : données JSON, sections et taxonomies, syntaxe JavaScript et intégrité ZIP. Tests navigateur réels non exécutés.

# Version 16.68.0 — Renvois pédagogiques entre prérequis (9 décembre 2026)

- Ajout de rappels contextuels dans les leçons qui mobilisent des notions étudiées dans d’autres chapitres.
- Mathématiques : renvoi des pourcentages/proportionnalité vers les fractions ; renvoi des volumes vers les grandeurs, conversions et calcul numérique.
- Français : renvoi de la rédaction vers l’orthographe et la conjugaison ; renvoi de l’orthographe vers les classes et fonctions grammaticales.
- Sciences : renvoi du chapitre Air-eau-sol vers Matière pour les états et changements d’état de l’eau.
- Néerlandais : renvoi des productions écrites vers la construction de phrase (V2/négation) et le vocabulaire.
- Les renvois sont facultatifs, n’imposent aucun nouvel ordre de chapitres et ne modifient ni les scores, ni les questions, ni les réussites, ni les progressions.
- Aucun changement des mécanismes d’authentification, de synchronisation, de sauvegarde ou de Supabase.
- Contrôles : vérification des identifiants de chapitres ciblés, présence des renvois, syntaxe JavaScript et intégrité ZIP. Les tests navigateur réels restent à effectuer.

## Version 16.67.0 — Correction des pieds de page (9 décembre 2026)

- Correction du pied de page principal : suppression des marqueurs de remplacement affichés littéralement (`\\g<1>` / `\\g<2>`) et affichage explicite de la version 16.67.0 et de la date.
- Mise à jour du pied de page des rapports imprimables en 16.67.0.
- Aucun changement des scripts d’authentification, de synchronisation, des fonctions sociales, des banques pédagogiques ou des données de progression.
- Contrôles : comparaison exacte des deux pieds de page, syntaxe JavaScript des scripts inline et intégrité ZIP.

## Version 16.65.0 — Restauration et import de sauvegardes fiabilisés (8 décembre 2026)

- Import et restauration vérifient le profil cible et construisent les données restaurées avant de modifier l'état local.
- Pour un profil cloud, l'écriture Supabase est attendue et doit réussir avant la mise à jour du profil local ; en cas d'erreur, les données locales restent inchangées.
- La copie de sécurité n'est créée qu'après restauration réussie. La restauration de cette copie écrit elle aussi vers le cloud avant de valider localement, puis supprime la copie de sécurité.
- Un marqueur `restoreRevision` permet à la fusion de reconnaître une restauration explicite comme un remplacement de l'historique des tentatives, examens et validations de chapitres, plutôt que de fusionner ces listes avec une ancienne copie.
- Correction d'une erreur de syntaxe dans le script de synchronisation introduite par la version précédente ; les deux scripts sont désormais contrôlés.
- Aucun changement de schéma Supabase ni de flux de connexion. Les tests de droits RLS et de restauration réelle sur Supabase restent à effectuer.

## Version 16.64.0 — Réinitialisation protégée contre les anciennes synchronisations (8 décembre 2026)

- La réinitialisation d'un parcours inscrit désormais un marqueur `resetAt` dans la progression vide.
- La fusion des progressions respecte le marqueur de réinitialisation le plus récent : les tentatives et examens antérieurs ne sont pas réinjectés depuis une copie cloud ou locale plus ancienne.
- Les validations de chapitres provenant d'une copie antérieure à la réinitialisation sont écartées ; les validations portées par une progression ayant le même marqueur restent fusionnables.
- La copie de sécurité locale associée au profil est effacée après réinitialisation réussie afin d'éviter une restauration accidentelle.
- Aucun changement de login, RLS ou schéma Supabase. Tests réels hors ligne/multi-appareils encore requis.

## Version 16.63.0 — Fusion cohérente des chapitres et examens (8 décembre 2026)

- La fusion des progressions conserve désormais l'historique des examens blancs (`examHistory`, et compatibilité avec `exams`) au lieu de laisser le dernier appareil remplacer toute la liste.
- Les examens et tentatives sont dédoublonnés par identifiant lorsqu'il existe, sinon par une signature stable des champs disponibles.
- Les validations de chapitres sont fusionnées de façon additive : une validation présente sur l'un des appareils n'est pas effacée par une copie locale plus ancienne. Le moteur de maîtrise continue de recalculer la maîtrise à partir des tentatives.
- Les réglages de badges masqués sont fusionnés sans doublons ; les suppressions de badges personnalisés restent prioritaires.
- Aucun changement de schéma Supabase ni de login. Les tests multi-appareils réels restent à effectuer.

## Version 16.62.0 — Protection contre les conflits de synchronisation (8 décembre 2026)

- Sauvegarde cloud avec contrôle optimiste de concurrence via `updated_at` : une écriture concurrente détectée déclenche une nouvelle lecture, une fusion des progressions et une nouvelle tentative.
- Fusion des tentatives, badges obtenus, réglages et objectifs personnalisés avant l'écriture, afin de limiter les pertes lors d'utilisations simultanées.
- La sauvegarde capture l'identifiant du profil au départ et ne réaffecte jamais les données d'un profil à un autre si l'utilisateur change de profil pendant l'appel réseau.
- La sauvegarde réessaie jusqu'à cinq fois ; si les conflits persistent, elle signale explicitement l'échec au lieu d'annoncer une sauvegarde réussie.
- Aucun changement du login, des règles RLS ou du schéma Supabase.
- Les contrôles statiques ne remplacent pas un test réel sur deux appareils et le projet Supabase.

## Version 16.61.0 — Synchronisation fiable et archivage des badges (8 décembre 2026)

- Fusion additive de l’historique des badges obtenus : les synchronisations provenant de plusieurs appareils ne remplacent plus l’historique par le seul contenu du dernier appareil.
- Conservation de la date d’obtention la plus ancienne lorsqu’un même badge est présent sur plusieurs appareils ; les métadonnées manquantes sont complétées sans écraser les informations existantes.
- Fusion des objectifs personnalisés par identifiant, avec prise en compte des suppressions via une liste de suppression synchronisable (« tombstones »).
- Un objectif personnalisé supprimé ne réapparaît pas lors d’une synchronisation ultérieure. S’il avait déjà été obtenu, il reste visible dans « Réussites archivées », avec sa date d’obtention.
- Les paramètres d’affichage des badges restent déterminés par la version la plus récente ; les définitions personnalisées, elles, sont fusionnées de manière additive.
- Aucun changement de schéma Supabase ni de mécanisme d’authentification/login.
- README, CHANGELOG, VERSION.txt, pied de page de l’application et pied de page des rapports imprimables synchronisés en V16.61.0.
- Contrôles effectués : syntaxe JavaScript, structure des quatre banques, présence des 904 questions, unicité des pieds de page et intégrité ZIP. Les tests de synchronisation réelle nécessitent deux sessions/appareils connectés au même projet Supabase.

## Version 16.60.0 — Conservation permanente des badges (8 décembre 2026)

- Enregistrement par profil de la date et des informations de chaque badge au premier déblocage.
- Un badge obtenu reste obtenu même si les résultats ultérieurs baissent ; les compétences pédagogiques, elles, restent recalculables.
- Les badges personnalisés bénéficient du même mécanisme.
- Les badges masqués ne sont pas supprimés de l'historique.
- Stockage dans la progression existante, sans migration Supabase ni remise à zéro.
- Compatibilité anciens profils : les badges encore éligibles sont capturés au premier recalcul ; les attributions passées sans trace historique ne sont pas reconstituables.
- Pieds de page application et rapport imprimable synchronisés en V16.60.0.

## Version 16.59.0 — Fiabilisation des badges (8 décembre 2026)

- Collection ramenée à 50 badges intégrés uniques ; retrait de « Sans abandon », dont le critère (10 chapitres) ne justifiait pas le nom.
- Correction du badge « Une semaine bien remplie » : 5 jours distincts dans une même semaine.
- Calcul hebdomadaire mutualisé avec « Régularité hebdomadaire » (4 jours dans une même semaine).
- Aucun profil, score, historique ou réglage Supabase réinitialisé ; aucun changement de schéma.
- Pieds de page application et rapport imprimable synchronisés en V16.59.0.

## Version 16.58.0 — Transparence des réussites (8 décembre 2026)

- L'audit parent affiche pour chaque compétence le nombre de tentatives prises en compte et le nombre de questions distinctes, comparé à la taille de la banque.
- Le tableau de synthèse précise que le compteur affiché concerne les tentatives du chapitre, pas celles de chaque compétence.
- Aucun changement aux critères de maîtrise, aux seuils, à la validation humaine ou aux données existantes.
- Pieds de page application et rapport imprimable synchronisés en V16.58.0.

## Version 16.57.0 — Audit de l'espace parent (8 décembre 2026)

- Ajout d'un panneau « Examens blancs » distinct des résultats d'entraînement.
- Synthèse : nombre d'examens terminés, moyenne pondérée par les points, dernier résultat et meilleur résultat.
- Détail par matière calculé depuis les sous-résultats des examens complets.
- Compatibilité avec les anciens enregistrements : les indicateurs globaux restent visibles même sans ventilation par matière.
- Aucun changement Supabase et aucune remise à zéro des données.
- Pied de page de l'application et du rapport imprimable synchronisés en V16.57.0.

## Version 16.56.0 — Fiabilisation des réussites, du temps et des recommandations (8 décembre 2026)

- Corrigé le double comptage du temps : les compteurs cumulés et affichés utilisent désormais `usage.seconds` seul, car `currentSeconds` est déjà inclus dans ce cumul.
- Unifié les dates d'activité utilisées par les badges : tentatives, sessions de travail fermées et session active.
- Rétabli l'attribution des réponses historiques aux compétences via `questionIndex` et les métadonnées de la question, lorsque `competencyId` manque dans l'ancien enregistrement.
- Rendu explicite le choix entre suivi par compétence et suivi global ; le fallback de compétence est désormais propre à chaque matière.
- Corrigé le nombre de tentatives de chapitre affiché dans le tableau parent.
- Ajouté la priorité CE1D comme critère de départage des recommandations adaptatives à fragilité comparable. Les compétences maîtrisées restent exclues.
- Corrigé la description du badge « Solide comme un roc » pour correspondre au seuil effectif de 8 réponses sur 10.
- Clarifié l'historique parent en distinguant entraînements et examens blancs.
- Complété la collection à exactement 50 badges prédéfinis avec le badge « Curiosité » (5 chapitres différents).
- Synchronisation du pied de page du rapport imprimable en V16.56.0, distinct de l'unique pied de page de l'application.
- Aucun changement de schéma Supabase ni remise à zéro des données.

## Version 16.55.0 — Audit transversal et correction du pied de page (8 décembre 2026)

- Suppression du deuxième pied de page parasite V16.51.0 placé après le script principal ; conservation d'un seul pied de page dans l'application.
- Correction de la temporalité des réussites : « La régularité paie » recherche désormais une journée historique de cinq questions ou plus ; « Objectif hebdo » est explicitement un défi renouvelé sur la semaine en cours. Le badge des cinq heures utilise le compteur cumulatif plutôt que les seules sessions récentes.
- Ajout de quatre questions de sciences pour les groupes de compétence qui ne comportaient qu'une seule question distincte et ne pouvaient donc jamais satisfaire la règle de diversité : `sci_dem_variables`, `sci_vivant_classification`, `sci_energie_lumiere` et `sci_energie_son`.
- Ajout de réponses attendues, explications, indices et remédiations ; barèmes analytiques pour les réponses construites.
- Maintien des règles de maîtrise existantes et de la collection de 50 badges.
- Aucun changement aux profils, progressions enregistrées, schéma Supabase, politiques RLS ou paramètres d'authentification.

## Version 16.54.0 — Numérotation des leçons et 50 réussites (8 décembre 2026)

- Correction de l’affichage des titres des étapes de leçon : suppression du numéro initial dans le titre, en conservant le numéro vert de la carte comme repère unique.
- Le retrait du numéro accepte les formats `8 · Titre`, `8. Titre`, `8) Titre` et `8 - Titre`.
- Correction du motif de reconnaissance des espaces et séparateurs ; les titres sans préfixe numérique restent inchangés.
- Collection de badges de motivation portée de 41 à 50.
- Ajout de deux paliers de questions traitées (400 et 500), de quatre badges de maîtrise par matière (5 chapitres confirmés en français, mathématiques, sciences ou néerlandais) et de trois paliers d’examens blancs (3, 5 et 10).
- Les réussites par matière reposent sur le mécanisme de maîtrise existant ; aucun seuil pédagogique n’est contourné.
- Aucun changement aux profils, historiques, données Supabase, banques de questions ou règles existantes de réussite.

## Version 16.53.0 — Audit des réponses alternatives et crédits partiels en sciences (8 décembre 2026)

- Relecture ciblée des 55 réponses construites et 14 réponses courtes de sciences.
- Précision des modalités de crédits partiels pour les critères multi-éléments dans 15 familles d'activités.
- Décomposition du critère de 2 points `environnement-var12` en quatre critères de 0,5 point, sans changer le total de la question.
- Ajout de « liquéfaction » comme formulation scientifiquement équivalente à « condensation » pour le passage vapeur → liquide.
- Conversion de la question de pression `energie-q015` (valeur numérique seule) en type `numeric` avec tolérance de 0,01.
- Les consignes génériques de la fonction `correct-writing` relatives aux réponses alternatives, à la preuve et au crédit partiel sont conservées.
- Aucun changement des points totaux des questions, des profils, des scores historiques, des progressions ou de Supabase/RLS.
- Contrôles statiques : JSON, syntaxe JavaScript, 900 questions toutes matières, 178 questions de sciences et cohérence des grilles. Pas de test OpenAI/Supabase en direct ni de validation enseignante.

## Version 16.52.0 — Réintégration des améliorations et restauration de l’initialisation (8 décembre 2026)

- Reprise de l’application V16.51.0 sur la base de la V16.30.1, confirmée fonctionnelle pour l’accès élève et parent.
- Réparation de la structure HTML : la V16.51.0 avait perdu la fermeture du bloc parent et l’ouverture du bloc `<script>` contenant les données et le code principal ; une partie des données était donc interprétée comme du HTML.
- Restauration des fermetures de sections, du pied de page, des inclusions Supabase et de l’ouverture correcte de `const DATA`.
- Suppression du fragment de métadonnées dupliqué après l’objet `DATA.taxonomy`, après vérification que les huit dimensions de classification étaient déjà présentes dans l’objet JSON valide.
- Protection des associations aux boutons facultatifs `adaptiveBtn` et `theoryPdfBtn`, déplacement de la carte de connexion élève et association du bouton d’examens en mode défensif.
- Conservation des contenus et améliorations de la V16.31.0 à la V16.51.0, dont les enrichissements des sciences et l’audit des 207 grilles de réponses construites avec garde-fou de correction IA.
- Réintégration du `supabase-config.js` et des ressources complémentaires de la V16.30.1, sans modification de l’URL ni de la clé publishable.
- Aucun profil, score, réussite, progression ou paramètre Supabase/RLS n’a été volontairement modifié.
- Contrôles : syntaxe des trois blocs JavaScript intégrés, structure HTML, données des quatre matières, présence des éléments de connexion et intégrité ZIP. Authentification Supabase réelle, correction IA en direct et test sur appareils physiques non validés.

## Version 16.51.0 — Contrôle des barèmes et garde-fou de correction IA (8 décembre 2026)

- Audit transversal des grilles de réponses construites dans les quatre matières : 207 grilles contrôlées, sans écart entre la somme des critères et le total annoncé ; les 55 questions rédigées de sciences possèdent toutes une grille.
- Ajout d’une validation côté client avant transmission à la correction IA : grille présente, critères renseignés, points positifs et somme égale au barème de la question. En cas d’écart, la transmission est bloquée.
- Clarification dans le rapport : `environnement-var12` possède cinq critères totalisant bien six points (2 + 1 + 1 + 1 + 1) ; il n’y avait pas d’écart de barème.
- Aucun contenu de question, barème, score historique, profil, progression ou paramètre Supabase/RLS n’a été modifié. Le code serveur `correct-writing` n’est pas inclus et n’a pas été testé en direct.
- Rapport : `AUDIT_BAREMES_REPONSES_CONSTRUITES_V16.51.0.md` ; matrice : `MATRICE_BAREMES_REPONSES_CONSTRUITES_V16.51.0.csv`.
- Contrôles : JSON intégré, contrôles des grilles, unicité des IDs sciences, syntaxe JS ciblée et intégrité ZIP. Pas de test E2E navigateur/mobile, IA live ou Supabase live.

## Version 16.50.0 — Harmonisation des leçons de sciences (8 décembre 2026)

- Enrichissement de 24 leçons fondatrices réparties dans les huit chapitres : démarche scientifique, vivant, matière, énergie, corps humain, air-eau-sol, environnement et histoire des sciences.
- Ajout d’exemples guidés contextualisés pour aider l’élève à passer de la définition à l’observation, à la mesure ou au raisonnement attendu.
- Harmonisation des métadonnées pédagogiques de ces sections (`explanation` / `understand`) afin de rendre explicite leur rôle dans la phase de compréhension.
- Aucun nouvel exercice, aucun changement de réponse attendue, barème, score, progression, profil ou configuration Supabase/RLS.
- Contrôles : JSON intégré, nombre et unicité des questions, présence des exemples, métadonnées, intégrité ZIP. Pas de test E2E navigateur/mobile, de validation enseignante, de correction IA en direct ni de test Supabase en direct.

## V16.49.0 — Audit final transversal des sciences (8 décembre 2026)

- Audit transversal des huit chapitres, des leçons et des 178 questions : théorie-pratique, difficulté, diversité des formats et qualité de traçabilité.
- Matrice des questions actualisée avec le complément C14 V16.48.0 ; les associations non relues sont explicitement laissées comme à vérifier.
- Conclusion prudente : architecture pédagogique complète, mais pas de certification exhaustive ; priorités restantes sur l’harmonisation des anciennes leçons, les rubriques des réponses ouvertes et l’équilibre de sous-domaines.
- Aucun exercice, barème, score historique, profil, progression ou paramètre Supabase/RLS modifié. Pas de déploiement.
- Contrôles navigateur/mobile, validation enseignante, IA live et Supabase live non effectués.
- Rapport : `AUDIT_FINAL_SCIENCES_V16.49.0.md` ; matrice : `MATRICE_AUDIT_FINAL_SCIENCES_V16.49.0.csv`.

# CHANGELOG — Cap-CE1D 2027

## Version 16.48.0 — Choix du graphique adapté (8 décembre 2026)

- Complément C14 : ajout d’une activité d’association qui distingue le graphique évolutif (mesures au fil du temps) du graphique répartitif (comparaison de catégories).
- La question complète la construction de graphique déjà présente ; elle évite de réduire C14 au seul tracé d’une courbe.
- Aucun barème officiel, profil, score antérieur, progression, paramètre Supabase/RLS ou déploiement n’a été modifié.
- Validation : parsing du JSON intégré, unicité des identifiants, cohérence des associations et intégrité ZIP. Pas de test E2E navigateur/mobile, de validation enseignante ni de test IA/Supabase en direct.

## V16.47.0 – Histoire de la vie et des sciences : numérotation et alignement

- Corrige la numérotation des six leçons ajoutées aux Socles : elles deviennent les leçons 10 à 15, après les neuf leçons existantes.
- Vérifie la présence d’une activité de réinvestissement pour chacun des six thèmes de la rubrique 6 des Socles.
- Confirme la correspondance documentaire ciblée avec le CE1D Sciences 2024 (question 11, expérience historique de Spallanzani sur la digestion) et le CE1D Sciences 2026 (question 4, récupération de l’eau de rosée).
- Aucun contenu de question, barème, score, progression ou paramètre Supabase/RLS n’est modifié.
- Rapport : `AUDIT_HISTOIRE_VIE_SCIENCES_V16.47.0.md`.
- Contrôles navigateur/mobile, E2E, IA en direct et Supabase non effectués.

## V16.46.0 – Reproduction humaine : conformité et réinvestissement

- Vérification du référentiel Socles Éveil-Sciences : maintien de la reproduction humaine dans le périmètre « sans anatomie exhaustive ».
- Confrontation aux épreuves officielles de sciences 2022–2026, avec priorité aux attendus récents.
- Ajout de trois QCM originaux sur les cellules reproductrices, les organes producteurs et la fécondation in vitro / le transfert embryonnaire.
- Total sciences : 177 questions ; chapitre Corps humain : 26 questions.
- Aucun changement de scoring global, progression, profils, Supabase/RLS ou déploiement.
- Contrôles structurels et archive ZIP ; pas de test E2E navigateur/mobile, IA live ou Supabase live.

## V16.45.0 – Relecture manuelle des leçons sans association lexicale forte

- Relecture des 15 alertes issues de la matrice automatique : 13 réinvestissements confirmés, 1 leçon-support à conserver dans un rôle de représentation contextualisée, 1 point à vérifier au regard des attendus certificatifs (reproduction humaine).
- Matrice enrichie avec le statut de relecture, les identifiants de questions qui réinvestissent la notion et la décision pédagogique.
- Aucun ajout ou retrait de question : éviter les doublons et les exercices artificiels.
- Aucun changement de scoring, progression, profils ou Supabase/RLS.
- Contrôles de cohérence et intégrité de l’archive ; pas de test navigateur/mobile ni de test IA en direct.

## V16.44.0 – Consolidation du lien entre espèces invasives et écosystèmes

- Ajout d’une leçon explicite sur les espèces introduites et invasives, la compétition pour les ressources et les effets possibles sur les espèces locales.
- Ajout d’un schéma de raisonnement et d’une mise en garde : une espèce non indigène n’est pas automatiquement invasive ; il faut des indices de propagation et de perturbation.
- Renforcement de la question `vivant-q015` : explication, indice et remédiation renvoient désormais explicitement à la notion enseignée.
- Aucun changement de scoring, de progression, de profils ou de configuration Supabase/RLS.
- Contrôles limités aux données JSON, métadonnées et intégrité de l’archive ; pas de test navigateur/mobile ni de test IA en direct.


## V16.43.0 – Audit traçabilité des sciences

- Ajout de la matrice détaillée des 174 questions : compétence déclarée, difficulté, type, points, leçon candidate, correction, critères d’évaluation et remédiation.
- Ajout du rapport d’audit des liens question-leçon et des associations faibles à vérifier.
- Audit de traçabilité uniquement : aucun changement de questions, de scoring, de progression, de profils ou de configuration Supabase/RLS.
- Validation technique limitée aux données JSON, métadonnées et intégrité de l’archive ; pas de test navigateur/mobile, de test IA en direct ni de validation enseignante.

# Changelog

## [16.42.0] - 2026-12-08
### Ajouté
- C12 : classification scientifique avec deux critères et sous-groupes.
- C13 : relations entre variables, proportionnalité directe et conditions de validité.
- C14 : choix et construction de graphiques évolutifs et répartitifs ; exercice interactif de placement de points.
- Trois activités nouvelles, avec corrigés et remédiations.
### Vérifications
- Référentiel Socles C12-C14 et questionnaires sciences 2022-2026 consultés.
- Structure JSON et identifiants contrôlés ; archive ZIP vérifiée.
- Pas de test E2E navigateur, de test mobile réel, ni de test IA/Supabase en direct.


## [16.41.0] - Consolidation de la démarche scientifique
- Ajout de trois leçons sur la formulation d’une question scientifique, le statut des énoncés (fait, hypothèse, prédiction, jugement) et la qualité des mesures.
- Ajout de trois activités écrites originales, chacune avec corrigé expliqué, indice, remédiation et barème analytique de 4 points.
- Confrontation documentaire aux questionnaires officiels de sciences 2022–2026, avec pondération dégressive 2026→2022.
- Conservation des 23 activités préexistantes, des profils, des progressions, des barèmes et de la configuration Supabase/RLS.
- Ajout du rapport d’audit et de la matrice de correspondance C1-C8/C15.


## [16.40.0] - Audit et consolidation du domaine Énergie
- Ajout de quatre leçons ciblées : lumière, son, isolation/dilatation thermique et effets des forces.
- Ajout de quatre questions de pratique directement liées aux nouvelles leçons (source/corps éclairé, propagation du son, isolation thermique, effet d’une force).
- Distinction explicite entre attendus certificatifs des Socles et contenus complémentaires/exclus, notamment pour la lumière, les caractéristiques vectorielles des forces et la dilatation.
- Audit documentaire des questionnaires officiels de sciences 2022–2026 ; les contextes d’épreuves sont distingués des compétences de théorie réellement évaluées.
- Conservation des questions et leçons antérieures, profils, progression, barèmes et configuration Supabase/RLS.


## [16.39.0] - Consolidation histoire de la vie et des sciences
- Ajout de six leçons alignées sur les six thèmes des Socles.
- Ajout de six questions originales de transfert, avec corrigés et rubriques analytiques sur 4 points chacune.
- Enrichissement de la synthèse théorique, de la méthode, de l’exemple guidé et des erreurs fréquentes.
- Maintien des questions existantes, des profils, des progressions, des barèmes et des paramètres Supabase/RLS.
- Vérification documentaire ciblée des épreuves officielles 2022–2026 ; les rapprochements sont explicitement qualifiés dans le rapport.


## [16.38.0] - Audit transversal Socles de sciences
- Lecture directe du référentiel Socles Éveil-Initiation scientifique fourni : savoir-faire C1-C17 et six domaines de savoirs.
- Création d'une matrice de couverture provisoire C1-C17.
- Identification d'une lacune de couverture à contrôler dans histoire de la vie et des sciences : formation de l'Univers, apparition de la vie, évolution/extinction, place de l'humain, évolution des théories et conséquences des technologies.
- Vérification des limites explicites du référentiel, notamment l'exclusion des atomes et molécules comme savoirs en soi et des dimensions éthiques/comportementales comme évaluation certificative.
- Aucun changement des questions, contenus de cours, profils, progressions, barèmes ou paramètres Supabase/RLS.

# CHANGELOG

## [16.37.0] - Questions ciblées sur les nouvelles leçons de sciences
- Ajout de six questions écrites de transfert : trois en environnement et trois en histoire de la vie/sciences.
- Chaque question est associée à une nouvelle leçon et comprend réponse attendue, explication, indice, remédiation et grille analytique sur 4 points.
- Ajout du rapport `AUDIT_QUESTIONS_NOUVELLES_LECONS_SCIENCES_V16.37.0.md` et de la matrice `MATRICE_QUESTIONS_NOUVELLES_LECONS_SCIENCES_V16.37.0.csv`.
- Les questions existantes et les profils/progressions/barèmes/Supabase-RLS sont préservés.

# CHANGELOG

## [16.36.0] - Consolidation environnement et histoire de la vie/sciences
- Confrontation ciblée aux questionnaires et corrigés CE1D Sciences 2022–2026 et au référentiel Socles Éveil-Sciences.
- Ajout de trois leçons environnement : restauration d'un milieu, effets en chaîne dans les réseaux trophiques, décomposeurs/sol/végétation.
- Ajout de trois leçons histoire : empreintes et fossiles comme indices, méthode affirmation-preuve-raisonnement, chronologies et échelles de temps.
- Ajout du rapport `AUDIT_SCIENCES_ENVIRONNEMENT_HISTOIRE_V16.36.0.md` et de la matrice `MATRICE_CE1D_ENVIRONNEMENT_HISTOIRE_V16.36.0.csv`.
- Aucune question existante, progression, profil, barème ou configuration Supabase/RLS modifiée.

# CHANGELOG

## [16.35.0] - Consolidation pédagogique du vivant et du corps humain
- Confrontation aux questionnaires et corrigés officiels CE1D Sciences 2022–2026 et au référentiel Socles Éveil-Sciences.
- Ajout de trois leçons au chapitre « vivant » : chaînes alimentaires et niveaux trophiques, reproduction sexuée, stimulus/récepteur/réaction.
- Ajout de trois leçons au chapitre « corps humain » : digestion et absorption, reproduction humaine, coopération digestion-respiration-circulation.
- Ajout du rapport `AUDIT_SCIENCES_VIVANT_CORPS_V16.35.0.md` et de la matrice `MATRICE_CE1D_VIVANT_CORPS_V16.35.0.csv`.
- Aucune question existante, progression, profil, barème ou configuration Supabase/RLS modifiée.

# CHANGELOG

## [16.34.0] - Confrontation officielle matière, air, eau et sol
- Confrontation au référentiel Socles Éveil-Sciences et aux CE1D Sciences 2022–2026.
- Ajout de deux leçons sur modèles moléculaires et techniques de séparation.
- Ajout de deux leçons sur propriétés de l’air, dioxygène dissous et perméabilité des sols.
- Enrichissement des exemples, méthodes, erreurs fréquentes et vérifications formatives.
- Rapport et matrice de confrontation inclus. Aucune question, progression, profil ou paramètre Supabase/RLS modifié.

# CHANGELOG

## [16.33.0] - Audit officiel énergie, forces et chaleur
- Confrontation des notions aux Socles et aux grilles CE1D 2022–2024 disponibles.
- Correction des pondérations : énergie 36/100 en 2023 ; 27,1/100 en 2024.
- Ajout d'une leçon sur les effets des forces, les interactions et l'action-réaction.
- Hiérarchisation masse/poids et exclusion explicite des caractéristiques vectorielles détaillées hors savoirs certificatifs.
- Renforcement des expériences guidées sur la chaleur et l'isolation, et des exemples de pression.
- Rapport `AUDIT_SCIENCES_ENERGIE_FORCES_V16.33.0.md`.


## [16.32.0] - Consolidation pédagogique des sciences
- Audit interne des 8 chapitres de sciences et de leurs 152 questions.
- Ajout de 5 schémas pédagogiques : modèle particulaire, chaîne alimentaire, chaîne énergétique, coopération des appareils du corps, cycle de l'eau.
- Renforcement des légendes et des points d'attention conceptuels.
- Rapport `AUDIT_THEORIE_SCIENCES_V16.32.0.md`.
- Aucun changement des questions, profils, historiques, seuils, barèmes ou paramètres Supabase/RLS.

## 16.31.0 — 2026-12-08
- Correction du contraste de la navigation parentale en thème sombre.
- Adaptation responsive du tableau de bord parent et prévention des débordements horizontaux.

## 16.30.0 — 2026-12-08

- Suppression de la numérotation redondante dans les titres des étapes de leçon : le numéro vert reste le repère visuel unique.
- Présentation des verbes néerlandais irréguliers `zijn`, `hebben` et `gaan` dans un tableau de conjugaison (ik, jij, hij/zij, wij), avec rappel de l’inversion dans les questions.
- Réparation de l’export PDF de l’espace parent : reconstruction du document imprimable avec feuille de style autonome, format A4 et déclenchement fiable de l’impression après chargement.
- Clarification du bilan hebdomadaire : chapitres travaillés sur la période, temps par matière indiqué comme non ventilé plutôt que de présenter un cumul global comme hebdomadaire.
- Nettoyage des styles injectés par erreur dans les documents d’impression et ajout de règles de retour à la ligne pour les liens/ressources afin d’éviter les chevauchements.
- Aucun changement des profils, des progressions, des barèmes, des seuils ou de Supabase/RLS.

## 16.29.0 — 2026-12-07

- Audit transversal de la théorie des 35 chapitres : relecture ciblée du français (grammaire/conjugaison), des sciences, des mathématiques et du néerlandais ; limites et points de validation consignés dans `AUDIT_THEORIE_TRANSVERSAL_V16.29.0.md`.
- Cartes de badges uniformisées : hauteurs et icônes harmonisées, textes mieux contenus, adaptation mobile.
- Ajout des thèmes clair, sombre et automatique, avec mémorisation locale du choix et suivi de la préférence système en mode automatique.
- Ajout d'un export guidé des supports : chapitre, matière ou ensemble des matières ; couverture, sommaire, cours, méthodes, schémas, exercices et corrigés ; impression A4 / enregistrement PDF via le navigateur.
- Les exports de chapitre et de matière déjà disponibles sont conservés. Aucun changement de progression, profils, seuils, scoring, API OpenAI ou Supabase/RLS.
- Tests : 5 blocs JavaScript syntaxiquement valides ; DATA JSON analysable ; métadonnées de version synchronisées ; ZIP contrôlé. Pas de test E2E, impression réelle ni validation enseignante.

## 16.28.0 — 2026-12-07

- Exclusion des compétences maîtrisées des recommandations de révision par défaut.
- Priorité aux chapitres non commencés, puis aux résultats les plus fragiles.
- Message explicite lorsque toutes les compétences suivies sont confirmées ; aucun repli vers une compétence maîtrisée.
- Audit ciblé : 7 contrôles statiques réussis. Rapport et script reproductible ajoutés.

## 16.27.0 — 2026-12-07

- Simulation de sept profils/cas élèves fictifs sur les règles de maîtrise des compétences.
- Extraction et exécution isolée des fonctions `trackedSkillCompetencies()` et `chapterCompetency()` directement depuis `index.html`.
- Vérification des scores faibles, de la progression régulière, des résultats irréguliers, de la diversité des questions, de l’exclusion des examens blancs, du nombre minimal de tentatives et du seuil pondéré.
- Résultat : 7 scénarios sur 7 réussis. Aucun profil ni aucune donnée réelle modifiés.
- Rapport : `SIMULATION_PROFILS_REUSSITE_V16.27.0.md` ; script reproductible : `scripts/simulate-profils-reussite-v16.27.0.js`.
- Aucun changement des seuils, des badges, des progressions ou des règles de synchronisation.

## 16.26.0 — 2026-12-07

- Audit transversal des indicateurs de réussite dans les quatre matières : distinction explicite entre badges d’engagement/résultat et maîtrise pédagogique.
- Libellés corrigés : les compteurs et badges fondés sur `getExerciseResultUnits()` comptent des réponses à des questions, et non des séances/exercices complets.
- q043 et q044 reclassées en production narrative (`fr_redaction_narrer`) afin de rendre la compétence atteignable selon la règle des deux questions distinctes ; q047 complète ce groupe.
- Vérification des critères de maîtrise : tentatives récentes triées chronologiquement, diversité de deux questions distinctes dans la fenêtre récente, seuils et validations humaines conservés.
- Aucun seuil, badge prédéfini, profil, résultat, historique, barème, générateur, configuration OpenAI ou paramètre Supabase/RLS modifié.
- Rapport : `AUDIT_INDICATEURS_REUSSITE_TRANSVERSAL_V16.26.0.md` ; matrice : `MATRICE_INDICATEURS_REUSSITE_V16.26.0.csv` ; script : `scripts/audit-indicateurs-reussite-v16.26.0.py`.

## 16.25.0 — 2026-12-07

- Synthèse transversale pondérée des audits CE1D français 2022–2026 : 2026=5, 2025=4, 2024=3, 2023=2, 2022=1.
- Matrice de huit compétences récurrentes et indice de priorité /15, avec réserve méthodologique : indice interne de hiérarchisation, pas fréquence statistique ni prédiction.
- Recommandations : maintenir les compétences de lecture, écoute, dossier multi-documents, cohérence/langue ; préserver les tâches argumentatives et narratives ; poursuivre l’audit des leçons et des indicateurs de réussite.
- Aucun contenu applicatif, question, barème, profil, progression, générateur, configuration OpenAI ou Supabase/RLS modifié.
- Contrôle automatisé de la présence des cinq audits, de la matrice et des versions synchronisées. Pas de test E2E, de test réel OpenAI/Supabase ni de validation enseignante.
- Rapport : `SYNTHESE_PONDEREE_FRANCAIS_2022_2026_V16.25.0.md` ; matrice : `MATRICE_PONDEREE_FRANCAIS_2022_2026_V16.25.0.csv` ; script : `scripts/synthese-francais-2022-2026-v16.25.0.py`.

## 16.24.0 — 2026-12-07

- Confrontation du français au CE1D 2022 (pondération 1/5), à partir du questionnaire et du guide officiel.
- Ajout de q047 : suite d’un récit en 20 à 25 lignes, respect du narrateur, des temps, de l’intrigue et des personnages ; grille formative interne de 15 points.
- q047 est intégré au vivier des tâches longues et reçoit le support fiction dans le bloc 2. Les formats 2023–2026 sont conservés.
- Distinction documentée entre la consigne de 20–25 lignes et le seuil de sanction du guide (moins de 15 ou plus de 40 lignes).
- Aucun changement des profils, progressions, barèmes existants, configuration OpenAI ou Supabase/RLS. Pas de test E2E, d’appel réel OpenAI/Supabase ni de validation enseignante.
- Rapport : `AUDIT_CONFRONTATION_DETAILLEE_FRANCAIS_2022_V16.24.0.md` ; matrice : `MATRICE_CONFRONTATION_FRANCAIS_2022_V16.24.0.csv` ; script : `scripts/audit-francais-2022-v16.24.0.py`.

## Version 16.21.0 — Confrontation détaillée du français au CE1D 2025

- Analyse du guide officiel 2025 : deux blocs de 100 minutes ; lecture du récit et du dossier au premier bloc, écoute d’une interview et écriture au second.
- Cartographie des compétences par items : récit 1–15, dossier 16–23, écoute 24–30 et rédaction narrative.
- Ajout de q044 : suite narrative à la première personne, six informations distinctes et développées sur la vie du personnage, cohérence spatiotemporelle, système des temps et minimum 150 mots. Grille interne Cap CE1D de 15 points.
- q044 devient une quatrième tâche longue éligible au générateur ; le récit du premier bloc est fourni en support. q041–q043 sont conservées.
- La pondération 2026 prioritaire reste inchangée ; 2025 confirme l’importance de préserver les deux familles argumentative et narrative.
- Aucun profil, historique de progression, seuil, badge, configuration OpenAI ou paramètre Supabase/RLS modifié. Pas de test E2E, d’appel réel OpenAI/Supabase ni de validation enseignante.
- Rapport : `AUDIT_CONFRONTATION_DETAILLEE_FRANCAIS_2025_V16.21.0.md` ; matrice : `MATRICE_CONFRONTATION_FRANCAIS_2025_V16.21.0.csv` ; script : `scripts/audit-francais-2025-v16.21.0.py`.

## Version 16.20.0 — Confrontation détaillée du français au CE1D 2026

- Cartographie itemisée des compétences officielles 2026 à partir du questionnaire et du guide de correction : écoute (items 1–7), récit (items 8–21), dossier (items 22–29) et tâche longue d’écriture. 2025 est conservé comme référence secondaire pour la variante narrative.
- Stratification par compétence dans le générateur français : écoute 4/2/2/2 (prélèvement, inférence, global, stratégie), questions complémentaires de lecture couvrant prélèvement, inférence, cohérence et justification, puis vocabulaire en contexte et cohésion/anaphore.
- Ajout de trois tâches longues originales q041–q043 avec grilles sur 15 points : deux productions argumentatives et une amplification narrative. Le format principal rejoint le profil 2026 (courriel, avis explicite, trois arguments développés, 150–200 mots).
- Le récit du bloc 1 est réaffiché pour les tâches écrites qui s’y réfèrent. Les anciennes questions restent disponibles dans l’entraînement.
- Mention explicite que l’écoute par synthèse vocale n’est pas une piste radio standardisée.
- Aucun profil, historique, seuil, badge, configuration OpenAI ou paramètre Supabase/RLS modifié. Aucun test navigateur, appel réel OpenAI/Supabase ou validation enseignante effectué.
- Rapport : `AUDIT_CONFRONTATION_DETAILLEE_FRANCAIS_2026_V16.20.0.md` ; matrice : `MATRICE_CONFRONTATION_FRANCAIS_2026_V16.20.0.csv`.

## Nouveautés V16.19.0 — Confrontation aux formats officiels et clarification des simulations

Confrontation des formats longs avec les guides officiels de français 2022–2026 présents dans le corpus. Le format français applicatif suit les grandes lignes du découpage 2026 (écoute + fiction, puis dossier informatif + écriture) et ses deux blocs de 100 minutes, mais conserve des questions originales et des exercices préparatoires qui ne reproduisent pas le sujet officiel. Clarification visible dans les écrans d’examens : les formats longs sont des simulations pédagogiques, et les formats sciences/néerlandais sont internes tant que leurs guides officiels ne sont pas confrontés. Les modalités mathématiques sont rapprochées des audits antérieurs, avec réserve car les guides mathématiques primaires ne sont pas présents dans le corpus courant. Aucun exercice, barème, quota, profil ou historique n’a été modifié. Rapport : `AUDIT_COHERENCE_EPREUVES_OFFICIELLES_V16.19.0.md`. Matrice : `MATRICE_COHERENCE_EPREUVES_OFFICIELLES_V16.19.0.csv`.

**Version actuelle : 16.19.0**

## Version 16.18.0 — Diversité des examens successifs

L’examen long de français conserve les deux compétences obligatoires du dossier informatif, mais sélectionne en priorité des tâches équivalentes absentes des deux derniers examens lorsqu’elles existent dans le dossier courant. Les tâches fixes ne sont réutilisées qu’en l’absence d’alternative fraîche. Aucun quota, barème, contenu d’exercice ou historique élève n’est modifié. Rapport : `AUDIT_DIVERSITE_EXAMENS_SUCCESSIFS_V16.18.0.md`. Matrice : `MATRICE_DIVERSITE_EXAMENS_V16.18.0.csv`. Script : `scripts/audit-diversite-examens-v16.18.0.py`.

## Version 16.17.0 — Représentativité et éligibilité des examens blancs

Correction d’une fuite de questions `practice-only` dans les pools complémentaires du générateur équilibré, ainsi que dans les sélections longues français, sciences (y compris le fallback) et néerlandais. Les proportions de difficulté du générateur équilibré sont désormais calculées sur les seules questions éligibles. Inventaire de représentativité par chapitre ajouté. Aucun exercice, corrigé, barème, quota, profil ou historique de progression n’a été modifié. Rapport : `AUDIT_REPRESENTATIVITE_EXAMENS_V16.17.0.md`. Matrice : `MATRICE_REPRESENTATIVITE_EXAMENS_V16.17.0.csv`. Script : `scripts/audit-representativite-examens-v16.17.0.py`.

## Version 16.16.0 — Audit et équilibrage du générateur d’examens blancs

- Correction du biais de difficulté dans la sélection initiale des examens courts : la sélection d’une question par chapitre tient désormais compte des niveaux déjà représentés et de la diversité des types d’exercice, au lieu de privilégier mécaniquement le niveau 2.
- Le correctif améliore particulièrement l’examen Express de mathématiques (8 questions), dont les huit questions provenaient exclusivement de la sélection initiale par chapitre.
- Simulation de 500 tirages avec les fonctions JavaScript réelles : moyenne de 1,80 question de découverte, 4,22 d’application et 1,98 d’approfondissement par examen Express de 8 questions. Le contrôle Python indépendant confirme également la présence des trois niveaux.
- Contrôle des banques et des formats longs : mathématiques 41 questions, français 40, sciences 30, néerlandais 22 et examen complet transversal 48 questions. Les quotas disposent des volumes de questions requis.
- Ajout du rapport d’audit, de la matrice CSV et du script reproductible. 27/27 contrôles statiques réussis.
- Aucun exercice, corrigé, barème, seuil de maîtrise, badge, profil, historique de progression, paramètre Supabase/RLS ou configuration OpenAI modifié. Aucun test navigateur ou appel réel aux services externes effectué.

## Version 16.15.0 — Corpus de référence du correcteur IA

- Ajout de 12 réponses simulées annotées provisoirement pour préparer la validation humaine du correcteur IA : planification, cohérence/cohésion et démarche d’investigation scientifique.
- Couverture de réponses complètes, alternatives valides, partielles, hors sujet, d’informations manquantes et de référents ambigus.
- Ajout d’une matrice CSV de revue enseignante et d’un script de validation structurelle reproductible. Les scores attendus restent à valider par un enseignant.
- Aucun appel OpenAI, aucune modification du prompt ou du backend Supabase, aucun changement des exercices, barèmes, badges, seuils, profils ou données de progression.

## Version 16.14.0 — Revue de la correction IA et précision des réponses de référence en rédaction

- Relecture du circuit de correction assistée par IA des réponses rédigées : transmission de la consigne, du barème, du corrigé indicatif, de l’explication et de la langue ; contrôle serveur des identifiants, des critères omis, des doublons et des plafonds de points.
- Reformulation du corrigé de `fr-redaction-q040` : remplacement de la reprise pronominale potentiellement ambiguë par « L’exposition sera présentée… », tout en conservant explicitement les quatre informations de départ.
- Vérification des barèmes des tâches rédigées et de la compatibilité des deux nouvelles questions de rédaction avec le mode `rubric`.
- Aucun appel réel à OpenAI, aucune modification du prompt serveur, aucun changement de barème, de seuil, de question (hors corrigé indicatif de q040), de badge, de profil ou de progression.
- Ajout du rapport, de la matrice et du script d’audit reproductible.

## Version 16.13.0 — Renforcement des compétences de planification et de cohérence en rédaction

- Ajout de deux tâches rédigées distinctes dans le chapitre « Construire un texte efficace » : une planification de récit en trois étapes et la réécriture cohérente d’un ensemble de quatre informations.
- Couverture de `fr_redaction_planifier` et `fr_redaction_coherer` portée de 1 à 2 questions chacune : le critère de diversité de deux questions distinctes devient atteignable sans diminuer les exigences de maîtrise.
- Ajout de corrigés indicatifs, de critères de barème explicites, d’indices et de remédiations ; les réponses alternatives cohérentes restent acceptables.
- Les deux tâches sont de type réponse rédigée avec barème et restent compatibles avec le parcours de correction assistée par IA, sans test réel du service OpenAI.
- Aucun seuil de maîtrise, badge, profil, historique de progression, synchronisation ou paramètre Supabase/RLS modifié. Les 38 questions préexistantes sont conservées à l’identique.
- Ajout du rapport, de la matrice et du script d’audit reproductible.

## Version 16.12.0 — Audit transversal des réussites et de la maîtrise

- Audit des 42 badges prédéfinis, des indicateurs par matière, des compétences et des chapitres maîtrisés dans les quatre matières.
- Confirmation de la séparation entre badges d’engagement, résultats ponctuels et maîtrise pédagogique.
- Vérification des tentatives récentes, de la diversité des questions, du tri chronologique et des validations humaines.
- Identification de deux compétences de rédaction française limitées à une question chacune : elles ne peuvent pas atteindre le critère actuel de deux questions distinctes. Enrichissement de la banque recommandé ; aucun affaiblissement du critère de maîtrise.
- Aucun seuil, badge, exercice, corrigé, barème, profil, historique de progression ou paramètre Supabase/RLS modifié.
- Ajout du rapport, de la matrice et du script d’audit reproductible.

## Version 16.11.0 — Audit transversal des progressions pédagogiques

- Revue de la séquence des 35 chapitres en français (8), mathématiques (9), sciences (8) et néerlandais (10), ainsi que de la progression interne des sections de cours.
- Point prioritaire : Fractions est actuellement placé après Proportion ; la matrice recommande un renvoi explicite ou un rappel des fractions avant les applications qui les mobilisent. Aucun déplacement de chapitre n’a été imposé sans validation UX.
- Identification des liens transversaux à rendre visibles : grammaire/conjugaison vers rédaction, démarche scientifique dans les chapitres de sciences, vocabulaire et structures grammaticales dans les tâches de néerlandais.
- Aucun exercice, corrigé, barème, score, compétence, profil, progression élève, configuration Supabase/RLS ou intégration OpenAI modifié.
- Ajout du rapport, de la matrice des prérequis et du script d’audit reproductible.

## Version 16.10.0 — Renforcement qualitatif des cours de mathématiques

- Relecture des 119 exercices des chapitres Solides (34), Fractions (24), Statistiques (40) et Probabilités (21), en confrontant consignes, réponses attendues et explications aux sections de théorie.
- Solides : explicitation du volume du cylindre, de la recherche d'une dimension manquante, des conversions cm³/L et des règles de comptage pour prismes et pyramides.
- Fractions : ajout de la conversion décimal→fraction et clarification des fractions successives appliquées à une quantité restante.
- Statistiques : ajout du calcul de l'angle d'un secteur circulaire, renforcement de la moyenne pondérée et de l'interprétation moyenne/médiane.
- Probabilités : explicitation des tirages avec remise, des événements indépendants et de la distinction entre probabilité théorique et fréquence observée.
- Aucun énoncé, réponse, correction, barème, score, profil, progression, configuration Supabase/RLS ou intégration OpenAI modifié.
- Ajout du rapport, de la matrice qualitative et du script d'audit V16.10.0.

## Version 16.9.0 — Revue qualitative du lien théorie/exercices en mathématiques

- Revue du contenu réel des exercices sans correspondance thématique exacte dans les chapitres Géométrie, Grandeurs et Algèbre.
- Géométrie : ajout de repères explicites sur les diagonales des quadrilatères, les constructions par coordonnées et les angles formés par une sécante et deux parallèles.
- Algèbre : renforcement de la résolution d’équations avec parenthèses, de la modélisation et de la vérification.
- Grandeurs : approfondissement des pourcentages successifs, des échelles, des agrandissements/réductions, des partages proportionnels et des forfaits fixes.
- Aucun énoncé, réponse attendue, barème, score, profil, progression ou configuration Supabase n’a été modifié.
- Ajout d’une matrice de revue qualitative et d’un audit automatisé de structure.

## [16.8.0] - 2026-12-07

- Audit du parcours théorie–exercices en mathématiques : 9 chapitres et 285 exercices cartographiés.
- Matrice CSV par exercice croisant les thèmes des questions et ceux des sections de leçon.
- Contrôle structurel de la présence des sections, exemples guidés, erreurs fréquentes, méthodes et vérifications de compréhension.
- Aucun contenu d’exercice, corrigé, barème, examen ou donnée élève modifié.
- Rapport : `AUDIT_LIEN_THEORIE_EXERCICES_MATHS_V16.8.0.md`.

## [16.7.0] - 2026-12-07
### Ajouté
- Audit de calibration des 285 niveaux de difficulté en mathématiques et matrice exhaustive de revue.
- Clarification dans l’interface : niveau pédagogique indicatif, distinct de la priorité CE1D.
### Décision
- Aucun reclassement automatique : les signaux heuristiques sont des candidats à la relecture humaine, pas des erreurs établies.
- Aucun énoncé, corrigé, barème, examen, compétence, profil ou progression modifié.

# CHANGELOG

## [16.6.0] - 2026-12-07
### Ajouté
- Politique pédagogique de calculatrice renseignée pour les 285 exercices de mathématiques.
- Distinction visible entre calcul mental conseillé, calcul écrit conseillé, calculatrice facultative, autorisée, recommandée et interdite.
- Infobulles explicatives : les mentions « mental » et « écrit » indiquent une méthode conseillée et ne signifient pas une interdiction de la calculatrice.
### Préservé
- Aucun énoncé, corrigé, barème, compétence, progression ou profil modifié.
- Les règles spécifiques des trois livrets de l’examen blanc long restent inchangées.

## V16.5.0 — Indices et remédiations contextualisés en mathématiques
- Remplacement des 108 couples d’indices/remédiations génériques de la banque mathématique par des conseils adaptés à la notion et à la démarche attendue (nombres, opérations, algèbre, géométrie, solides, grandeurs, fractions, statistiques et probabilités).
- Les indices orientent la première démarche sans révéler la réponse ; les remédiations indiquent les points de cours à revoir et une procédure de vérification.
- Conservation des 285 exercices, réponses, barèmes, profils, progression, examens, module de correction IA et configuration Supabase/RLS.
- Rapport : `AUDIT_INDICES_REMEDIATIONS_MATHS_V16.5.0.md` ; contrôle : `scripts/audit-maths-hints-v16.5.0.py`.


## V16.4.0 — Audit qualité des exercices de mathématiques
- Ajout d’un audit reproductible de la structure des 285 exercices : consignes, explications, niveaux, index QCM, réponses multiples et doublons de propositions.
- Rapport détaillé des limites restantes : indices/remédiations génériques, absence de balisage calculatrice par exercice, calibration fine des difficultés et alignement sémantique théorie–exercices.
- Aucun contenu de question, réponse, score, examen, profil, progression, correction IA, Supabase ou RLS modifié.
- Contrôles automatisés structurels exécutés ; pas de test E2E ni d’intégration externe dans cette passe.

## V16.3.0 — Clarification du périmètre des défis mathématiques
- Signalement visible de Pythagore et de l’espérance comme approfondissements dont le statut certificatif n’est pas confirmé ; aucun retrait de la banque, et Pythagore reste practice-only.
- Comparaison de tarifs réécrite avec un tableau de valeurs comme démarche principale ; l’écriture littérale demeure facultative.
- Conservation des 285 questions et de l’ensemble des données de progression, examens, barèmes et paramètres Supabase/RLS.
- Rapport : `AUDIT_ALIGNEMENT_PROGRAMME_MATHS_V16.3.0.md` ; contrôle : `scripts/audit-maths-alignment-v16.3.0.py`.

## V16.2.0 — Représentations visuelles pour apprendre les mathématiques
- Ajout de neuf schémas SVG dédiés, un par chapitre de mathématiques, pour rendre visibles les relations et méthodes centrales.
- Précision du titre des droites remarquables et simplification de la notation d'une division de puissances.
- Conservation des 285 questions, examens, barèmes, profils, progressions, correcteur IA et paramètres Supabase/RLS.
- Rapport : `AUDIT_THEORIE_MATHEMATIQUES_VISUELS_V16.2.0.md` ; contrôle : `scripts/audit-maths-visuals-v16.2.0.py`.

## V16.1.0 — Approfondissement de la théorie mathématique
- Compléments ciblés dans les leçons : PGCD/PPCM, lois sur les puissances, modélisation algébrique, droites remarquables, transformations, vues et volumes, vitesse, fraction d’une quantité, conversions et médiane.
- Complétion des métadonnées `theoryType` et `learningStage` des sections de leçon mathématiques, sans reclassement arbitraire.
- Aucun changement des questions, examens, barèmes, profils, progression ou paramètres Supabase/RLS.
- Rapport : `AUDIT_THEORIE_MATHEMATIQUES_APPROFONDI_V16.1.0.md`.

## V16.0.0 — Audit transversal de la théorie et des parcours d’apprentissage
- Audit des 35 chapitres des quatre matières : 865 questions, 194 sections de leçon et environ 21 994 mots de théorie et de guidage pédagogique.
- Vérification de la présence des objectifs, compétences, introductions, exemples guidés, erreurs fréquentes, méthodes et questions de vérification dans chaque chapitre.
- Mise en évidence d’une limite structurante : les 865 questions sont classées `practice`; les cinq étapes annoncées ne correspondent pas encore à cinq activités distinctes démontrées.
- Inventaire des taxonomies manquantes dans 21 sections de leçon et recommandations pour la progression, les liens théorie-exercices, l’oral en néerlandais et les supports scientifiques.
- Aucun reclassement automatique des questions et aucune modification des profils, progressions, examens, barèmes ou paramètres Supabase/RLS.
- Rapport : `AUDIT_TRANSVERSAL_THEORIE_APPRENTISSAGE_V16.0.0.md`; matrice : `MATRICE_AUDIT_THEORIE_APPRENTISSAGE_V16.0.0.csv`.

## V15.99.0 — Audit transversal de la matière français
- Consolidation des huit banques : 202 questions, 340 points et répartition de 54 Découverte / 101 Application / 47 Approfondissement.
- Vérification des identifiants, niveaux taxonomiques, formats de réponses et barèmes ; aucune anomalie structurelle détectée.
- Identification d’un chantier futur : granularité des compétences de grammaire et d’orthographe. Aucun changement de contenu, profil, progression ou configuration Supabase/RLS.
- Rapport : `AUDIT_TRANSVERSAL_FRANCAIS_V15.99.0.md`.

## V15.98.0 — Audit des banques vocabulaire et organisation en français
- Audit individuel des 15 questions de vocabulaire et des 15 questions d’organisation/cohérence des textes.
- Vocabulaire Q004 : remplacement de « frisson » par « effroi » pour lever une ambiguïté contextuelle.
- Vocabulaire Q006 : contextualisation du registre dans une demande à l’administration communale.
- Vocabulaire Q013 : explication affinée du verbe « prétendre ».
- Barèmes, correction IA, profils, progression et paramètres Supabase/RLS inchangés.
- Rapport : `AUDIT_QUALITE_VOCABULAIRE_ORGANISATION_FRANCAIS_V15.98.0.md`.

## V15.97.0 — Audit ciblé de la banque d’orthographe en français
- Audit individuel des 23 questions du chapitre d’orthographe.
- Q004 : remplacement d’une répétition sur « ont » par une phrase vérifiant « chaque », l’accord sujet-verbe et le pluriel du nom.
- Niveaux, barèmes des réponses construites et correction IA contrôlés ; aucun barème ni profil modifié.
- Rapport : `AUDIT_QUALITE_BANQUE_ORTHOGRAPHE_FRANCAIS_V15.97.0.md`.

## V15.96.0 — Audit ciblé de la banque de conjugaison et d’accords en français
- Audit individuel des 23 questions du chapitre de conjugaison.
- Q008 : remplacement d’une répétition sur l’accord sujet-verbe par une phrase à sujet inversé.
- Q004 et Q011 : niveaux de difficulté ramenés à Découverte, plus conformes aux opérations demandées.
- Barèmes, réponses construites, correction IA, profils, progression et paramètres Supabase/RLS inchangés.
- Rapport : `AUDIT_QUALITE_BANQUE_CONJUGAISON_FRANCAIS_V15.96.0.md`.

## V15.95.0 — Audit ciblé de la banque de grammaire en français
- Audit individuel des 23 questions du chapitre de grammaire.
- Q004 : passage de l’identification de la nature à l’analyse de la fonction (complément circonstanciel de manière).
- Q005 : évaluation de la fonction épithète, distincte de l’identification de la nature adjectif.
- Q019 : remplacement d’un doublon sur l’attribut du sujet par une question sur le COD.
- Barèmes, réponses construites, correction IA, profils, progression et paramètres Supabase/RLS inchangés.
- Rapport : `AUDIT_QUALITE_BANQUE_GRAMMAIRE_FRANCAIS_V15.95.0.md`.

## V15.94.0 — Audit de la banque de lecture en français
- Audit individuel des 35 questions de compréhension de lecture.
- Q002 : distinction explicite entre indice observable et intention inférée.
- Q004 : difficulté ramenée au niveau Découverte, cohérent avec une consigne de méthode élémentaire.
- Q013 : remplacement d’un doublon conceptuel par une application contextualisée de la justification par indices.
- Maintien de la correction multilignes des réponses construites de V15.93.0.
- Rapport : `AUDIT_QUALITE_BANQUE_LECTURE_FRANCAIS_V15.94.0.md`.

## V15.93.0 — Correction des champs de réponse ouverte
- Remplace les champs monolignes `text` par de véritables zones de texte multilignes dans les entraînements et examens.
- Entrée et Maj+Entrée insèrent un saut de ligne natif ; aucune validation ou navigation n'est déclenchée par ces touches.
- Les réponses conservent leurs retours à la ligne lors de la sauvegarde et sont transmises telles quelles à la correction IA (hors espaces en début/fin).
- Les champs numériques restent monolignes. Aucun barème, contenu de question, profil, progression existante ou paramètre Supabase/RLS n'est modifié.
- Rapport : `AUDIT_CHAMPS_REPONSES_MULTILIGNES_V15.93.0.md`.

## V15.92.0 — Qualité de la production écrite longue en français
- Corrige le tirage : la rédaction longue est désormais sélectionnée parmi trois sujets avec longueur explicitement définie (100–150 mots).
- Les tâches écrites courtes restent dans les entraînements et ne peuvent plus remplacer la production longue de l'examen.
- Clarifie le bloc 2 : neuf questions sur les méthodes d’écriture et une production écrite longue.
- Préserve les barèmes, les critères, les deux tâches documentaires obligatoires et la correction IA.
- Rapport : `AUDIT_QUALITE_QUESTIONS_FORMAT_LONG_FRANCAIS_V15.92.0.md`.

## V15.91.0 — Calibration de la difficulté du format long de français
- Ajout d'une sélection stratifiée par niveaux 1, 2 et 3 pour réduire les écarts de difficulté entre sessions aléatoires.
- Maintien des tâches documentaires obligatoires et de la correction IA des réponses rédigées.
- Clarification : neuf exercices préparatoires à la rédaction et une production écrite longue, et non dix productions écrites.
- Durée de 100 minutes par bloc explicitement qualifiée de simulation à valider par des passations chronométrées.
- Rapport : `AUDIT_CALIBRATION_FORMAT_LONG_FRANCAIS_V15.91.0.md`.

## V15.90.0 — Audit transversal du format long de français

- Audit de la composition, des banques de difficulté, des tâches rédigées et de la charge des deux blocs.
- Confirmation du découpage 20 + 20 et du maintien de la correction IA obligatoire.
- Aucun contenu pédagogique, barème, profil, progression ou paramètre Supabase/RLS modifié.
- Rapport : `AUDIT_TRANSVERSAL_FORMAT_LONG_FRANCAIS_V15.90.0.md`.

## V15.89.0 — Rééquilibrage du format long de français
- Le premier bloc conserve 10 questions d’écoute, mais comprend désormais aussi 6 questions liées à un récit de fiction complet et 4 questions de lecture générale.
- Le second bloc est clarifié comme un ensemble « dossier informatif et écriture » ; il conserve les tâches de langue et les productions écrites.
- Découpage 40 questions / 2 blocs de 20 / pause et correction IA obligatoire des réponses rédigées préservés.
- Rapport : `AUDIT_FORMAT_LONG_FRANCAIS_V15.89.0.md`.


## V15.88.0 — Fiabilisation de l’entraînement à la compréhension orale en français
- Masquage du script dans l’affichage destiné à l’élève ; extraction conservée pour la lecture vocale.
- Lecture vocale limitée à deux écoutes, avec indication explicite de la première et de la seconde écoute.
- En entraînement, le script peut être affiché séparément pour la personne qui lit, après les deux écoutes ; en examen blanc, aucun bouton d’affichage du script n’est proposé.
- Clarification de la limite : masquage d’interface, et non protection technique contre l’inspection du code ; la synthèse vocale dépend des voix disponibles sur l’appareil.
- Aucun script de support, corrigé, barème, profil, progression ni paramètre Supabase/RLS modifié.

# Changelog Cap-CE1D 2027


## V15.87.0 — Progression des productions écrites courtes et intermédiaires
- Ajout de trois exercices progressifs : planification d’une lettre (q036), adaptation du registre au destinataire (q037), cohésion par reprises et connecteurs (q038).
- Barèmes analytiques de 4 points chacun ; réponses de référence non exclusives.
- Chapitre rédaction : durée indicative ajustée à 35 minutes et type de réponse rédigée explicité dans la taxonomie.
- Aucun changement des productions longues, des comptes, des progressions existantes ou de la configuration Supabase/RLS.

## V15.86.0 — Diversification des sujets de rédaction en français
- Diversification de quatre contextes répétitifs : atelier de réparation partagé, stationnement vélo, espaces verts publics et sortie scolaire.
- Réponses de référence adaptées ; genres, compétences, barèmes, identifiants et niveaux conservés.
- Rapport : `AUDIT_DIVERSITE_SUJETS_REDACTION_FRANCAIS_V15.86.0.md`.

## V15.85.0 — Audit des productions écrites longues en français
- Revue des 14 productions longues et de leurs grilles analytiques.
- Les critères d’organisation de q021, q022 et q029 intègrent explicitement les fourchettes de mots demandées.
- Totaux, questions, exemples de réponses et mécanisme de correction IA préservés.
- Rapport : `AUDIT_PRODUCTIONS_ECRITES_FRANCAIS_V15.85.0.md`.

## V15.84.0 — Robustesse de la correction IA des dossiers français
- Renforcement du prompt français : acceptation des justifications paraphrasées, des rectifications sémantiquement exactes et des synthèses pertinentes.
- Garde-fous serveur : rejet des identifiants de critères dupliqués, maxima invalides et sommes de barème incohérentes.
- Ajout de huit cas étalons ciblés ; ils sont destinés à la validation humaine et ne sont pas présentés comme des résultats du modèle.
- Aucune question, aucun progrès, aucune configuration Supabase/RLS modifiés.
- Rapport : `AUDIT_CORRECTION_IA_DOSSIERS_FRANCAIS_V15.84.0.md`.

## V15.83.0 — Audit transversal des dossiers documentaires
- Correction d’une incohérence de barème : les tâches de sélection de source évaluent maintenant le numéro du document ET la justification (0,5 + 0,5 point par association).
- Audit transversal des 16 questions : cohérence des réponses, distracteurs, consignes, couverture et points de vigilance documentés.
- Structure de l’examen et banque historique conservées.
- Rapport : `AUDIT_TRANSVERSAL_DOSSIERS_DOCUMENTAIRES_FRANCAIS_V15.83.0.md`.

## V15.82.0 — Sélectionner le document pertinent
- Ajout de deux tâches rédigées de repérage de la source pertinente, une par dossier documentaire.
- Intégration obligatoire des tâches de conformité et de sélection de source dans l’examen blanc français long ; le bloc documentaire reste à six questions.
- Correction IA obligatoire conservée via le type `written` et les grilles analytiques.
- Rapport : `AUDIT_SELECTION_DOCUMENT_PERTINENT_FRANCAIS_V15.82.0.md`.

## V15.81.0 — Vérifier la conformité des affirmations dans les dossiers informatifs

- Ajout d’une tâche de quatre affirmations par dossier documentaire : classer conforme/non conforme et rectifier précisément les deux énoncés erronés.
- Les affirmations portent sur les données du questionnaire, le budget, l’accessibilité, les horaires de visite et les délais de réservation ; chaque correction est vérifiable dans les documents.
- La tâche vaut 4 points et utilise le format `written` avec barème analytique et correction IA obligatoire.
- Le long examen français sélectionne désormais un des deux dossiers informatifs et inclut obligatoirement sa tâche de conformité, sans modifier le total de 40 questions ni le découpage des blocs.
- Références de format : CE1D français 2024, question 4 ; 2025, question 18 ; CE1D 2026, question 22 pour la sélection ciblée des documents.
- Banque historique, profils, progrès et Supabase/RLS préservés.
- Rapport : `AUDIT_CONFORMITE_AFFIRMATIONS_FRANCAIS_V15.81.0.md`.

## V15.80.0 — Audit transversal des dossiers informatifs français

- Confrontation des deux dossiers documentaires aux cahiers et corrigés officiels CE1D français 2022–2026, avec pondération dégressive de 2026 vers 2022.
- Correction d’une consigne incohérente avec son format et clarification de la compétence évaluée par une question de lecture de tableau.
- Ajout d’une réponse construite de synthèse dans chaque dossier, avec barème analytique de 3 points et intégration à la correction IA existante.
- Clarification de la différence entre l’arrivée à l’accueil à 9 h 52 et l’heure de présentation à 10 h 15 pour la visite guidée.
- Identifiants historiques, autres matières, profils et progrès conservés ; aucune modification Supabase/RLS.
- Rapport : `AUDIT_TRANSVERSAL_DOSSIERS_INFORMATIFS_FRANCAIS_V15.80.0.md`.

## V15.79.0 — Audit transversal des récits de fiction français

- Audit des deux récits, des 12 questions, des réponses attendues et des barèmes à partir des Socles et des épreuves officielles 2022–2026, avec pondération dégressive de 2026 vers 2022.
- Reformulation de la question sur le narrateur dans « La lettre bleue » pour rendre la compétence plus accessible.
- Précision de la question finale : elle évalue désormais la révision d’un jugement et la distinction entre indices et preuves, sans surévaluer la portée d’un indice isolé.
- Barème ajusté pour distinguer deux éléments pertinents et non redondants.
- Correction IA des réponses rédigées conservée ; aucune suppression de banque, aucune modification des profils/progrès et aucun changement Supabase/RLS.
- Rapport : `AUDIT_TRANSVERSAL_RECITS_FICTION_FRANCAIS_V15.79.0.md`.

## V15.78.0 — Deuxième récit de fiction : La lettre bleue

- Ajout du récit original « La lettre bleue », raconté à la première personne, avec indices progressifs et révélation finale.
- Six questions associées : indices et preuve, interprétation du comportement, cohérence narrative, point de vue, reconstruction chronologique et justification d'une révision de jugement.
- Deux réponses rédigées notées sur 4 points chacune, avec barèmes analytiques, intégrées au flux de correction IA obligatoire existant.
- Le générateur peut sélectionner ce récit parmi les supports longs de lecture ; les questions écrites conservent leur type.
- Banque historique, profils et progrès conservés ; aucune opération Supabase/RLS.
- Rapport : `AUDIT_DEUXIEME_RECIT_FICTION_V15.78.0.md`.

## V15.77.0 — Récit de fiction long et questions d’interprétation

- Ajout du récit original « Le casier 214 », conçu pour des élèves de 13–14 ans, avec un support narratif continu et six questions liées.
- Les questions ciblent les éléments déclencheurs, les inférences fondées sur plusieurs indices, la fonction d’un indice dans la progression, le dénouement et l’évolution du personnage.
- Une réponse rédigée longue est intégrée au dossier avec barème analytique de 4 points et correction IA obligatoire, selon le contrat existant des réponses écrites.
- Le générateur de l’examen blanc français choisit désormais entre deux dossiers informatifs et un récit de fiction ; le support associé reste visible pendant les questions.
- Les autres banques, les profils et les progrès sont conservés ; aucune opération Supabase/RLS.
- Rapport : `AUDIT_RECIT_FICTION_FRANCAIS_V15.77.0.md`.

## V15.76.0 — Deuxième dossier informatif français

- Ajout d'un deuxième dossier original multi-documents : « Préparer une sortie à la réserve naturelle ».
- Quatre supports : dépliant, horaires de transport, grille tarifaire et courriel du service éducatif.
- Six questions liées : lecture d'horaires, calcul de durée, interprétation de tarifs, vérification de délais, repérage de conditions et synthèse pour choisir une organisation cohérente.
- Le générateur choisit aléatoirement entre les deux dossiers documentaires ; chaque dossier comprend six questions liées à ses propres supports.
- Règle de gratuité adulte explicitée pour éviter toute ambiguïté dans le calcul.
- Banque existante, profils et progrès conservés ; aucune opération Supabase/RLS.
- Rapport : `AUDIT_DEUXIEME_DOSSIER_INFORMATIF_FRANCAIS_V15.76.0.md`.

## V15.75.0 — Refonte du dossier informatif français

- Ajout d'un dossier documentaire original multi-sources « Une cour d’école plus verte » (4 documents, 6 questions de lecture et de croisement).
- Le dossier reste visible pendant chacune de ses questions afin de permettre les retours aux sources.
- Examen blanc français : bloc 2 restructuré avec 6 questions liées au dossier, 4 questions d'organisation/vocabulaire, 1 production écrite longue garantie et 9 questions de préparation non rédactionnelles.
- Les 199 questions françaises existantes, les 9 activités dynamiques, les autres matières et les données de progression sont conservées.
- Aucun changement Supabase/RLS et aucun appel API IA.
- Rapport : `AUDIT_REFONTE_DOSSIER_INFORMATIF_FRANCAIS_V15.75.0.md`.

## V15.74.0 — Audit approfondi du français

- Audit statique des huit chapitres français : 199 questions dans `DATA.fr` et 9 activités injectées à l'exécution, soit 208 activités proposées.
- Inventaire des formats, de la théorie, des productions écrites et des limites du suivi par compétence.
- Diagnostic du générateur d'examen blanc français : lot dossier informatif non isolé, lot rédaction mélangeant QCM préparatoires et productions écrites, activités dynamiques absentes du pool et pondération des sessions 2022–2026 non appliquée.
- Écoute : la lecture vocale repose sur la synthèse vocale du navigateur ; elle n'est pas encore standardisée par un fichier audio commun.
- Aucune question, réponse, compétence, barème, donnée élève ou progression modifiée ; aucune migration Supabase et aucun appel API.
- Rapport : `AUDIT_APPROFONDI_FRANCAIS_V15.74.0.md` ; script : `scripts/audit-french-depth-v15.74.0.py`.

## V15.73.0 — Préparation de l'audit RLS Supabase

- Ajout d'un script SQL strictement en lecture seule pour inventorier les tables publiques, activation RLS, politiques, privilèges, fonctions SECURITY DEFINER, droits EXECUTE et triggers.
- Ajout d'une liste de contrôle des tables de données parent/élève et sociales attendues.
- Les migrations historiques V6/V6.1/V8.0/V8.1 restent absentes du dossier : aucune certification RLS n'est revendiquée.
- Rapport : `AUDIT_PREPARATION_RLS_V15.73.0.md` ; script de contrôle : `scripts/audit-rls-readiness-v15.73.0.py`.
- Aucun accès au projet Supabase et aucun appel API ; aucun crédit consommé.

## V15.72.0 — Audit sécurité des accès parent/élève

- `student-access` : origine CORS limitée à `APP_ORIGIN` (défaut : origine GitHub Pages du projet), réponses `no-store`.
- Les erreurs de lecture/écriture du verrouillage des PIN et de lecture du profil élève provoquent désormais un refus temporaire plutôt qu'une poursuite permissive.
- Contrôles statiques du rôle parent, de l'appartenance familiale, de la séparation des comptes élève et de l'usage de la clé service_role côté serveur.
- Limites documentées : migrations SQL RLS absentes du dossier, verrouillage des PIN non atomique, absence de tests sur Supabase réel.
- Guide `SUPABASE_SETUP.md` complété avec le secret `APP_ORIGIN` et la commande de redéploiement.
- Rapport : `AUDIT_SECURITE_ACCES_PARENT_ELEVE_V15.72.0.md` ; script : `scripts/audit-security-access-v15.72.0.py`.
- Aucun appel OpenAI/Supabase ; aucun crédit API consommé.

## V15.71.0 — Sauvegardes et restauration sécurisée

- Export JSON version 3 avec profil actif identifié ; compatibilité maintenue avec les exports version 2.
- Validation stricte du format, de l’application source, des champs de progression/usage et limite de fichier à 15 Mo.
- Confirmation contextualisée avant remplacement, avertissement en cas de différence de profil et copie de sécurité automatique.
- Ajout d’une action permettant de restaurer l’état précédent, avec contrôle de l’identité du profil.
- Mise à jour du profil local actif et déclenchement de la synchronisation cloud lorsqu’elle est disponible.
- Limites documentées : export du profil actif uniquement, brouillons d’examen non inclus, copie de secours locale, tests réels navigateur/Supabase encore requis.
- Rapport : `AUDIT_SAUVEGARDES_RESTAURATION_V15.71.0.md` ; script : `scripts/audit-backup-restore-v15.71.0.py`.
- Aucun appel API OpenAI/Supabase ; aucun crédit API consommé.

## V15.70.0 — Synchronisation et restauration des progressions

- Correction d'un risque d'écrasement : lors du chargement d'un profil cloud déjà connu, les données locales en attente ne sont plus remplacées sans examen.
- Fusion du cache local et des données Supabase uniquement sur correspondance exacte de l'identifiant UUID de l'élève ; aucun rapprochement par nom.
- Dédoublonnage des tentatives renforcé : identifiant d'essai prioritaire, sinon prise en compte des réponses et de la nature examen/entraînement.
- Récupération des données locales correspondantes réécrite dans `student_progress` pour les sessions élève et parent.
- Audit ciblé de synchronisation et de restauration ; conflits simultanés entre appareils et validation RLS réelle restent à tester sur un projet Supabase de test.
- Rapport : `AUDIT_SYNCHRONISATION_RESTAURATION_V15.70.0.md` ; script : `scripts/audit-sync-recovery-v15.70.0.py`.
- Aucun appel API OpenAI/Supabase ; aucun crédit API consommé.

## V15.69.0 — Fiabilité de la passation et reprise des examens

- Sauvegarde du brouillon d’examen lors du passage de l’application en arrière-plan et à l’événement `pagehide`.
- Validation structurelle du brouillon avant reprise : matière, index, réponses, rubriques et scores IA doivent correspondre à la taille de l’examen.
- Conservation explicite de l’état de pause et sauvegarde après les transitions automatiques de fin de bloc.
- Garde-fous conservés : confirmation avant remplacement/sortie, arrêt du chronomètre à la sortie volontaire, suppression du brouillon à la remise, correction IA obligatoire pour les réponses construites.
- Audit ciblé : 22/22 contrôles statiques réussis. Pas de test navigateur réel ni d’appel API OpenAI/Supabase.
- Rapport : `AUDIT_PASSATION_EXAMENS_V15.69.0.md` ; script : `scripts/audit-exam-session-v15.69.0.py`.

## V15.68.0 — Audit des examens blancs et du générateur

- Audit des quatre banques et des générateurs d’examens longs ; contrôle de l’éligibilité, des identifiants, des livrets, des durées et des consignes calculatrice.
- Simulation de 100 examens longs de mathématiques avec les fonctions JavaScript de production : 41 questions uniques, cinq questions Nombres au livret 1, calculatrice interdite au livret 1 et autorisée aux livrets 2 et 3.
- Vérification de la répartition pondérée des quatre domaines et de l’absence de doublons de modèles sur les 100 simulations. Les écarts aux poids cibles sont documentés, sans masquer les effets de granularité des barèmes.
- Aucun changement des questions, barèmes, règles de correction IA ou données élèves : l’audit n’a pas révélé de défaut justifiant une modification du générateur.
- Rapport : `AUDIT_EXAMENS_BLANC_GENERATEUR_V15.68.0.md` ; script : `scripts/audit-exam-generators-v15.68.0.py`.
- Aucun appel API OpenAI/Supabase ; aucun crédit API consommé.

## V15.67.0 — Tableaux de bord, graphiques et rapports cohérents

- Harmonisation des moyennes par matière de l’accueil élève avec le calcul global : points obtenus / points possibles, sur les réponses d’entraînement enregistrées.
- Graphique d’évolution recentré sur les réponses individuelles d’entraînement ; les examens blancs ne sont plus mélangés à cette série.
- Répartition des types d’exercices limitée aux activités d’entraînement, sans double comptage des champs `questionTypes` et `answers`.
- Rapport PDF de progression et bilan hebdomadaire alignés sur les réponses individuelles et les moyennes pondérées ; les examens blancs sont comptés à part.
- Les anciennes tentatives sans détail de réponses restent conservées comme unités historiques de substitution ; aucune donnée élève n’est supprimée.
- Aucune modification de la banque, des examens blancs, des barèmes ou du correcteur IA. Aucun appel API OpenAI/Supabase.
- Rapport : `AUDIT_TABLEAUX_BORD_STATISTIQUES_V15.67.0.md` ; script : `scripts/audit-dashboards-statistics-v15.67.0.py`.

## V15.66.0 — Réussites et compétences : cohérence transversale

- Audit des badges, de la maîtrise par compétence et des tableaux de bord élève/parent dans les quatre matières.
- Correction du compteur et de la moyenne de l’accueil élève : une réponse enregistrée = une unité-question ; moyenne pondérée par les points obtenus / possibles.
- Même harmonisation dans le tableau de bord parent et les moyennes par matière.
- Le badge de progression compare désormais les réponses individuelles plutôt que des tentatives de tailles variables.
- Seuils de maîtrise, diversité de questions, validation humaine, correction IA et séparation des examens blancs conservés.
- Aucune donnée élève, banque de questions, examen blanc ou barème n’a été modifié. Aucun appel API OpenAI/Supabase.
- Rapport : `AUDIT_TRANSVERSAL_REUSSITES_COMPETENCES_V15.66.0.md` ; script : `scripts/audit-transversal-achievements-v15.66.0.py`.

## V15.65.0 — Probabilités et expériences aléatoires

- Audit du chapitre probabilités : 19 questions identifiées dans la banque ; revue des notions d'issues, événements, équiprobabilité, dénombrement et calcul.
- Ajout d'un atelier autonome de quatre situations : sac de jetons, dé équilibré, fréquence expérimentale et deux lancers successifs.
- Corrigés adultes, distinctions explicites entre probabilité théorique et fréquence observée, barème indicatif de 18 points.
- Atelier non noté ; banque, examens blancs, réussites et correction IA inchangés.
- Aucun appel API OpenAI ou Supabase ; contrôles statiques uniquement.
- Rapport : `AUDIT_PROBABILITES_EXPERIENCES_ALEATOIRES_V15.65.0.md` ; script : `scripts/audit-probabilities-v15.65.0.py`.

## V15.62.0 — Nombres, calculs et priorités opératoires

- Audit transversal du calcul : priorités opératoires, nombres relatifs, opérations décimales, estimation et problèmes à étapes.
- Ajout d’un atelier autonome de cinq situations avec corrigés adultes repliés et barème indicatif de 18 points.
- La calculatrice est explicitement autorisée pour les situations de calcul décimal contextualisé et non nécessaire pour les exercices de raisonnement mental ciblés.
- Atelier non noté : aucune modification de la banque, des examens blancs, des points, des réussites ou du correcteur IA.
- Aucun appel API OpenAI ou Supabase ; validation statique uniquement.
- Rapport : `AUDIT_NOMBRES_CALCULS_PRIORITES_V15.62.0.md` ; script : `scripts/audit-numbers-calculations-v15.62.0.py`.

## V15.61.0 – Fractions et nombres rationnels

- Audit du chapitre Fractions : 24 questions ; couverture déjà présente des équivalences, opérations, fractions d’une quantité, décimaux et pourcentages.
- Signalement de la répétition exacte entre `fractions-q013` et `fractions-q016` (3/4 de 28), sans suppression ni modification d’identifiant.
- Nouvel atelier autonome de quatre problèmes de transfert : comparaison sur droite graduée, somme et complément, fraction d’une quantité restante, fractions et pourcentages.
- Corrigés adultes repliés, barème indicatif de 16 points ; atelier non noté et sans appel IA. Banque, examens blancs et réussites inchangés.
- Rapport : `AUDIT_FRACTIONS_NOMBRES_RATIONNELS_V15.61.0.md`.

## V15.60.0 — Grandeurs, mesures et problèmes à étapes

- Audit transversal de la banque : les calculs directs d’aire et de périmètre restent présents, tandis que les situations contextualisées et les conversions d’unités doivent être travaillées dans des démarches plus intégrées.
- Ajout d’un atelier autonome de cinq situations : bordure et aire composée avec marge de carreaux, conversions d’aires et volumes, durée avec arrêt, vitesse moyenne et cuve avec capacité restante.
- Corrigés adultes séparés, critères indicatifs totalisant 17 points ; calculatrice explicitement autorisée ou non selon la tâche.
- Atelier non noté : aucune modification des questions, examens blancs, points, réussites ou correction IA.
- Aucun appel API OpenAI ou Supabase.
- Rapport : `AUDIT_GRANDEURS_MESURES_V15.60.0.md` ; script : `scripts/audit-quantities-measures-v15.60.0.py`.

## V15.59.0 — Solides et géométrie dans l’espace

- Audit du chapitre Solides : 34 questions existantes ; repérage de la forte présence du volume direct de pavés et de la couverture plus limitée des vues orthogonales et patrons.
- Nouveau support complémentaire : prisme triangulaire, solide composé, vues orthogonales et patron latéral du cylindre.
- Corrigé adulte séparé, barème indicatif de 16 points et rappels sur les unités d’aire et de volume.
- Activités hors banque notée et hors examens blancs ; aucun changement des questions, barèmes, réussites ou correction IA.
- Rapport : `AUDIT_SOLIDES_GEOMETRIE_ESPACE_V15.59.0.md` ; script : `scripts/audit-solids-space-v15.59.0.py`.
- Aucun appel API OpenAI/Supabase ; contrôles statiques uniquement.

## V15.57.0 — Constructions géométriques et propriétés des figures

- Audit des différences entre reconnaissance, visualisation interactive sur grille et construction instrumentée à l’échelle.
- Nouveau support A4 dédié à la médiatrice, la bissectrice, au triangle isocèle et aux propriétés du parallélogramme, avec corrigé adulte et barèmes indicatifs.
- Clarification : l’atelier interactif reste schématique et ne vérifie pas la précision d’un tracé papier. Les constructions papier nécessitent une correction humaine.
- Aucun changement des questions, barèmes, examens blancs, réussites ou correction IA.
- Rapport : `AUDIT_CONSTRUCTIONS_GEOMETRIQUES_V15.57.0.md`.
- Aucun appel API OpenAI/Supabase ; contrôles statiques uniquement.

## V15.56.0 — Renforcement des échelles et de la similitude

- Retrouvé et clarifié les quatre exercices d'échelle/agrandissement/réduction déjà présents depuis V15.19.0 : ils étaient `practice-only`, donc absents du vivier d'examens blancs.
- Ajouté quatre exercices rédigés complémentaires : itinéraire à l'échelle, comparaison de deux plans, agrandissement et périmètre, jardin représenté sur plan.
- Les huit exercices ciblés restent `practice-only` ; aucun changement au générateur ni à la pondération officielle des examens blancs.
- Banque mathématique : 285 questions ; banque totale : 862 questions.
- Rapport : `AUDIT_ECHELLES_SIMILITUDE_V15.56.0.md` ; matrice : `MATRICE_ECHELLES_SIMILITUDE_V15.56.0.csv` ; script : `scripts/audit-scale-similarity-v15.56.0.py`.
- Contrôle qualité ajusté au nouveau nombre de questions mathématiques.

## V15.55.0 — Audit de couverture des compétences et formats mathématiques

- Analyse qualitative des questionnaires officiels de mathématiques 2022–2026, pondérée par récence (40/30/15/10/5).
- Matrice de couverture par chapitre et matrice détaillée des 25 compétences internes ajoutées dans `validation/`.
- Correction de trois métadonnées Socles manquantes : deux questions d’indicateurs statistiques et une question fréquence/probabilité ; les trois restent `practice-only`.
- Vérification du vivier éligible par domaine officiel et des sous-compétences à faible diversité.
- Aucun énoncé, corrigé, barème, score de réussite ou mécanisme de sélection n’a été modifié.
- Audit : `AUDIT_COUVERTURE_COMPETENCES_MATHS_V15.55.0.md` ; script : `scripts/audit-math-coverage-v15.55.0.py`.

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


## V15.63.0 — Algèbre et mise en équation

- Ajout d'un atelier autonome de quatre situations : expression littérale et substitution, équation à inconnue contextualisée, nombres consécutifs, comparaison de deux tarifs.
- Corrigés adultes détaillés et barème indicatif total de 18 points.
- Lien ajouté au chapitre Algèbre ; atelier explicitement non noté et sans incidence sur les examens blancs, les réussites ou le correcteur IA.
- Mise à jour du pied de page, `VERSION.txt`, `manifest.webmanifest` et cache du service worker.
- Aucun changement de la banque de questions ni des barèmes des examens.


## V15.64.0 — Statistiques et traitement de données
- Ajout d'un atelier autonome de quatre situations : tableau d'effectifs/fréquences, moyenne-médiane-étendue, lecture d'un diagramme avec échelle, interprétation critique et limites de généralisation.
- Diagramme en bâtons vectoriel intégré et corrigés adultes détaillés ; barème indicatif total de 18 points.
- Lien ajouté au chapitre Traitement de données ; version, pied de page, manifeste et cache hors ligne actualisés.
- Aucun changement des questions de la banque, des examens blancs, des barèmes ou du correcteur IA.


## 16.23.0 — 2026-12-07

- Confrontation du français au CE1D 2023 à partir du questionnaire et du guide officiel.
- Ajout de q046 : texte argumentatif destiné au site de l’école, pour convaincre les élèves de lire davantage, avec trois arguments développés/illustrés et minimum 180 mots. Rubrique interne de 15 points.
- q046 intégré au vivier des tâches longues sans modifier la priorité des formats 2026/2025.
- Audit documenté de la divergence entre les 180 mots demandés dans le questionnaire et le seuil de sanction de 120 mots indiqué dans le guide.
- Aucun profil, historique de progression, barème existant, seuil, badge, configuration OpenAI ou paramètre Supabase/RLS modifié. Pas de test E2E, d’appel réel OpenAI/Supabase ni de validation enseignante.
- Rapport : `AUDIT_CONFRONTATION_DETAILLEE_FRANCAIS_2023_V16.23.0.md` ; matrice : `MATRICE_CONFRONTATION_FRANCAIS_2023_V16.23.0.csv`.

## 16.22.0 — 2026-12-07
### Français — confrontation à l’épreuve officielle 2024
- Ajout d’une tâche longue originale de courriel argumentatif à la direction sur un choix entre deux projets écologiques.
- Exigences explicites : trois arguments développés et/ou illustrés, 180 mots minimum, registre et conventions du courriel.
- Grille interne de 15 points ; distinction explicite avec le barème officiel de 35 points.
- Ajout au pool de tâches longues du générateur, sans remplacer ni repondérer les formats 2025–2026.
- Ajout du rapport et de la matrice de confrontation 2024.

## V16.66.0 — Restauration des blocs d’authentification, synchronisation et fonctions sociales

- Rétablissement du script complet d’authentification parent/élève et de synchronisation à partir de la V16.62.0, dernière archive antérieure à la régression constatée en V16.63.0.
- Conservation du script applicatif et des contenus de la V16.65.0.
- Remplacement de l’ancienne fusion `mergeProgress()` par la logique V16.65.0 : prise en compte de `resetAt`, `restoreRevision`, fusion des tentatives et examens, validations de chapitres, critères, badges obtenus et paramètres de badges.
- Rétablissement du script des groupes privés et défis depuis la V16.62.0.
- Aucun changement de schéma Supabase.
- Contrôles statiques : extraction des trois scripts inline, vérification syntaxique JavaScript, intégrité ZIP et inventaire des banques pédagogiques.
- Tests réels du navigateur, de l’authentification Supabase, des politiques RLS et des opérations sociales à effectuer avant toute mise en production.
