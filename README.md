# Cap CE1D 2027 — V17.190.0
 Cette version ajoute un cache local indépendant par profil élève : les progressions des profils inactifs sont conservées lors des changements de profil et restaurées après rechargement, y compris hors connexion. La synchronisation cloud existante reste inchangée.
Version V17.189.0. La correction IA reste la seule source de points pour les réponses construites ; l’auto-évaluation est informative. Cette version fiabilise la résolution des conflits de brouillons : une résolution explicite ne peut plus être annulée par une ancienne copie distante, tandis qu’une modification réellement postérieure reste détectée. Voir `CHANGELOG.md` pour le détail.

## V17.172.0 — fiabilisation du générateur de maths et restauration du visuel officiel

- Les 100 questions de mathématiques auparavant dépourvues de `taxonomy.socleDomain` reçoivent désormais un domaine Socles explicite, sans inventer de référence de compétence individuelle. Les cinq questions de suites sont rattachées à Nombres et la question sur l’invariance du périmètre à Grandeurs.
- Le visuel original de la question 13 du CE1D 2025 (cylindre) est restauré pour les deux sous-questions, à partir de la page officielle du livret 2.
- Le modèle de doublon tient maintenant compte de la compétence et du type d’exercice en plus de l’énoncé normalisé, afin d’éviter de fusionner des questions distinctes partageant un libellé générique.
- Le solveur compare 10 combinaisons respectant exactement le nombre de questions et le barème total, puis affine la meilleure par échanges contrôlés de 1 à 3 questions en conservant 41 questions et 130 points.
- L’historique est pris en compte de façon graduelle : le générateur tente d’abord une composition sans question récente, puis ne rouvre la banque complète que si le total de 130 points est mathématiquement inaccessible. Les questions récentes sont alors fortement pénalisées, et le livret 1 recherche la combinaison qui en réutilise le moins possible.
- Validation automatisée : 30 générations sur 30 respectent 41 questions, 130 points, cinq questions sans calculatrice, l’absence de doublons d’identifiants et de modèles ; les écarts aux cibles 2026 restent au plus à 2 points par domaine et 3 points par profil de tâche.
- Test de diversité sur trois examens successifs : 5 puis 28 questions réutilisées par rapport aux deux examens précédents. Ces nombres atteignent le minimum calculé sous les contraintes structurelles du format (41 questions, 130 points, cinq questions au livret 1, 15 à 19 points au livret 1 et modèles uniques), sans imposer les cibles de répartition.
- Le cache du service worker, le manifeste, les pieds de page et `VERSION.txt` sont synchronisés en 17.172.0.

## V17.171.0 — classification des profils de tâches en mathématiques

- Ajout d’une classification explicite des six questions de maths dont le profil CE1D était absent, à partir de leurs barèmes détaillés.
- Le repli de `mathTaskProfile()` ne classe plus automatiquement un profil absent ou incohérent en « ressources » : il renvoie un profil nul, qui reste identifiable comme non classé dans les audits.
- Les répartitions des profils de tâches peuvent ainsi être mesurées sans gonfler artificiellement la catégorie « ressources ».

## V17.170.0 — optimisation de la composition des examens de maths

- Le premier livret maximise le barème dans la limite de 15 %, avec cinq questions et sans doublon de modèle.
- La composition des 36 questions restantes compare 30 solutions exactes et retient celle qui minimise les écarts aux répartitions officielles par domaine et profil de tâche.
- Une solution alternative peut réutiliser les questions du premier livret si les exclusions récentes abaissent son barème sous 15 points.
- Format maintenu : 41 questions et 130 points.

## V17.170.0 — Diversité et reprise du premier livret

- Le livret 1 peut être complété depuis la banque entière si les exclusions récentes ne laissent pas cinq questions admissibles.
- Le remplissage de secours privilégie les questions non exclues et ne réutilise des questions récentes qu’en dernier recours pour préserver le format officiel.
- La sélection exacte des 36 questions restantes élimine les modèles de questions déjà utilisés dans le livret 1 et les doublons de modèle au sein des livrets 2 et 3.

## V17.168.0 — Isolation du livret 1 et reprise de génération\n\n- Les questions admissibles au livret 1 sont exclues des livrets 2 et 3, même lorsqu'elles n'ont pas été retenues parmi les cinq questions du premier livret.\n- Si l'historique récent empêche de trouver une combinaison exacte de 36 questions et du solde de points, le générateur retente sur la banque complète, en conservant l'exclusion des questions réservées au livret 1.\n- Le format reste strict : 5 questions au livret 1, 36 questions ensuite, 41 questions et 130 points au total.\n\n## V17.167.0 — Correction de domaines officiels en mathématiques

- Correction des domaines Socles pour les questions officielles de traitement de données identifiées sans ambiguïté dans les grilles 2022, 2023 et 2024.
- Les items concernés restent dans leur chapitre pédagogique d'origine ; seul le domaine Socles est corrigé.
- Les références et libellés de compétences non explicitement établis au niveau de chaque sous-question ne sont pas inventés.

## V17.166.0 — Correctif du premier livret de mathématiques\n\n- Intégration des questions officielles 2024 du livret 1 lorsqu'elles relèvent du domaine Nombres et interdisent la calculatrice.\n- Suppression du contournement de sécurité du filtre : le remplissage de secours respecte désormais exactement les mêmes critères d'admissibilité.\n- Les questions des années antérieures au format à trois livrets ne peuvent plus être injectées par le remplissage de secours.\n\n## Version 17.165.0 — 29/12/2026

- Génération des examens blancs de mathématiques : le premier livret ne retient désormais que les questions officielles 2025–2026 explicitement rattachées au livret 1, avec calculatrice interdite, plus l’exercice méthodologique interne prévu à cet effet.
- Les questions des anciennes épreuves ou d’autres livrets ne peuvent plus être sélectionnées par simple appartenance au chapitre « Nombres » et interdiction de calculatrice.
- Pondérations des tâches documentées comme référence du format 2026 ; la ventilation 2025 reste distincte.
- Version du pied de page, manifeste et cache hors ligne incrémentés en 17.165.0.

## Version 17.164.0 — 29/12/2026

- Correction de l’atelier « Problèmes expérimentaux en sciences » : les événements de choix ciblent désormais les conteneurs `data-group` réellement présents dans la page, au lieu d’identifiants HTML inexistants.
- Correction des cinq groupes interactifs (hypothèse, lecture des données, conclusion, résultat et limite) qui provoquaient une erreur JavaScript dès l’initialisation.
- Conservation du mapping des images officielles Sciences 2025 déjà corrigé : questions 6 à 12 associées aux pages PDF 10 à 22.
- Conservation de `page-22.png` et des neuf PDF officiels de sciences restaurés dans le correctif V17.134.0.
- Version du pied de page, manifeste et cache hors ligne incrémentés en 17.164.0.

## Version 17.163.0 — 29/12/2026

- Simplification de la synchronisation des brouillons : une seule version conservée par exercice/examen, sélectionnée selon `updatedAt` ou `savedAt`.
- Suppression de l'archivage cumulatif `resolvedConflictArchive` et des anciennes `conflictVersions` lors des fusions ; les archives historiques ne sont plus recopiées.
- Les schémas dessinés restent utilisables pendant la session, sans sauvegarde persistante : l'élève peut recommencer son dessin après rechargement ou changement d'appareil.
- Les réponses et états des quiz/examens restent sauvegardés ; les conflits simultanés sont arbitrés simplement par la date de mise à jour, sans historique de versions.
- Pieds de page application et impression, manifest et cache incrémentés en 17.163.0.

## Version 17.162.0 — 29/12/2026

- Désactivation de la sauvegarde persistante des schémas : les dessins restent utilisables pendant la session, mais sont conservés uniquement en mémoire.
- Suppression des anciens `questionDrawings` du stockage local lors de la lecture de la progression.
- Les fusions de progression n’importent plus les anciens schémas depuis le cloud ; les autres données (réponses, tentatives, statistiques et brouillons) sont conservées.
- Pieds de page application et impression incrémentés en 17.162.0.

## Version 17.161.0 — 29/12/2026

- Correction du stockage local des profils : la clé des profils ne duplique plus les données de progression et les statistiques déjà stockées séparément.
- Les avatars locaux trop volumineux sont écartés de cette clé afin d’éviter l’erreur de quota navigateur ; un repli conserve les métadonnées si le quota est atteint.
- Le profil actif récupère ses données depuis les anciennes clés locales, pour préserver la progression existante.
- Pieds de page application et impression incrémentés en 17.161.0.

## Version 17.160.0 — 29/12/2026

- Ajout de trois styles de trait : continu, tirets et pointillés, pour les nouveaux tracés et les éléments sélectionnés.
- Le style est sauvegardé, exporté en SVG/PNG et transmis au contexte de correction IA ; les anciens dessins restent en trait continu.
- Correction du rendu des anciens tracés enregistrés au format tableau, avec épaisseur normale par défaut.
- Pieds de page application et impression incrémentés en 17.160.0.

## Version 17.158.0 — 29/12/2026

- Ajout du réglage d’épaisseur (fine, normale, épaisse, très épaisse) pour les nouveaux éléments de schéma et pour recolorer/redimensionner visuellement un élément sélectionné.
- L’épaisseur est conservée dans les dessins et transmise au contexte de correction IA ; les anciens éléments conservent l’épaisseur normale par défaut.
- Pieds de page application et impression incrémentés en 17.158.0.

## Version 17.157.0 — 29/12/2026

- La palette de couleurs permet désormais de recolorer l’élément sélectionné, sans devoir le redessiner.
- La modification est intégrée à Annuler/Rétablir, sauvegardée et transmise dans le contexte de correction IA.
- Compatibilité avec les anciens tracés libres enregistrés sous forme de tableaux de points.
- Pieds de page application et impression incrémentés en 17.157.0.

## Version 17.156.0 — 29/12/2026

- Ajout d’une palette de cinq couleurs pour les nouveaux tracés, formes, symboles et annotations de l’éditeur de schémas. La couleur est sauvegardée avec chaque élément et conservée dans le contexte de correction IA via une liste blanche. Les anciens dessins restent compatibles.
- Pieds de page application et impression incrémentés en 17.156.0.

## Version 17.155.0 — 29/12/2026

- Ajout d’une commande indépendante pour afficher ou masquer la grille visuelle de l’éditeur de schémas. Le réglage d’aimantation reste distinct.
- Pieds de page application et impression incrémentés en 17.155.0.

## Version 17.154.0 — 29/12/2026

- Ajout de l’export des schémas scientifiques au format PNG, en 1600 × 800 pixels, sur fond blanc.
- L’export reprend les éléments du dessin sans la grille d’édition ni le cadre de sélection ; les annotations textuelles sont conservées.
- Pieds de page application et impression incrémentés en 17.154.0.

## Version 17.153.0 — 29/12/2026

- Ajout de l’export du schéma scientifique actif au format SVG vectoriel, sans grille d’édition ni cadre de sélection.
- Le fichier exporté conserve les tracés, formes, symboles électriques et annotations textuelles, avec une taille de 1200 × 600 pixels et un viewBox 600 × 300.
- Pieds de page application et impression incrémentés en 17.153.0.

## Version 17.152.0 — 29/12/2026

- Ajout des raccourcis Ctrl/Cmd+Z pour annuler et Ctrl/Cmd+Y ou Cmd/Ctrl+Maj+Z pour rétablir les modifications du schéma actif.
- Les raccourcis sont accessibles depuis la zone de dessin et le champ de libellé, sans détourner la saisie ordinaire.
- Pieds de page application et impression incrémentés en 17.152.0.

## Version 17.151.0 — 29/12/2026

- Historique Annuler/Rétablir : les collages effectués avec Ctrl/Cmd+V sont désormais intégrés à l’historique par schéma.
- Les raccourcis de dessin restent accessibles lorsque le champ de libellé est actif, sans perturber la saisie ordinaire.
- Pieds de page application et impression incrémentés en 17.151.0.

## Version 17.150.0 — 29/12/2026

- Éditeur de schémas : historique Annuler/Rétablir par question, jusqu’à 30 modifications en mémoire de session.
- Pieds de page application et impression incrémentés en 17.150.0.

## Version 17.149.0 — 29/12/2026

- Éditeur de schémas : copie et collage de l’élément sélectionné via les boutons ou Ctrl/Cmd+C et Ctrl/Cmd+V. Le presse-papiers est temporaire, non synchronisé.
- Pieds de page de l’application et des vues imprimables incrémentés en 17.149.0.

## Version 17.148.0 — 29/12/2026

- Éditeur de schémas : déplacement clavier de l’élément sélectionné (flèches, Maj + flèche), suppression avec Suppr/Retour arrière et désélection avec Échap.
- Version affichée dans tous les pieds de page de l’application et des vues imprimables mise à jour en 17.148.0.

## Version 17.147.0 — 29/12/2026

- Ajout d’une option d’aimantation sur une grille de 15 unités dans l’éditeur de schémas scientifiques.
- L’aimantation est désactivée par défaut et peut être activée/désactivée séparément dans chaque éditeur.
- Les coordonnées créées ou déplacées sont alignées sur la grille lorsque l’option est active.
- Version affichée dans les pieds de page de l’application et des vues imprimables mise à jour en 17.147.0.

## Version 17.146.0
L’éditeur de schémas permet maintenant de dupliquer un élément sélectionné et de modifier son ordre de superposition (premier plan / arrière-plan). Sélectionne d’abord l’élément avec l’outil « Sélection ».

## V17.144.0 — Sélection et édition individuelle des éléments de schéma

- Ajout d’un outil **Sélection** : toucher ou cliquer un élément pour le sélectionner, puis le déplacer.
- Ajout de **Supprimer sélection** pour retirer uniquement l’élément choisi.
- Le déplacement prend en charge les tracés libres, les formes, les symboles, les points et les annotations textuelles.
- La sélection reste une donnée d’interface : elle n’est ni sauvegardée ni transmise à la correction IA.
- Sauvegarde et synchronisation des modifications via le mécanisme de dessin existant.

## V17.143.0 — Annotations textuelles dans les schémas
- Ajout de libellés textuels positionnables dans les schémas scientifiques.
- Les libellés sont limités à 40 caractères, filtrés et échappés à l’affichage ; ils sont inclus dans le contexte JSON transmis au correcteur IA.

## V17.142.0 — Repères de points pour les schémas
- Ajout de l’outil « Point » pour marquer précisément l’origine, l’extrémité ou le point d’application d’un vecteur.
- Les marqueurs ponctuels sont enregistrés, restaurés, fusionnés et transmis au correcteur IA avec les autres éléments du schéma.

## V17.141.0 — Correction IA avec schéma seul

- Autorise la correction IA par grille lorsqu’un élève a réalisé un schéma valide sans ajouter de texte.
- Le bouton de vérification d’un exercice écrit devient disponible après le premier tracé.
- L’écran d’examen autorise également la demande de correction avec un schéma seul.
- Les questions qui demandent explicitement une explication restent à compléter par du texte pour obtenir les points correspondants.

# Cap CE1D 2027 — V17.140.0

## Correction IA des schémas scientifiques
- Les trois questions Sciences disposant de l’éditeur graphique transmettent désormais une description vectorielle JSON filtrée au correcteur IA.
- Seuls les identifiants de ces questions sont éligibles ; les coordonnées sont bornées à la zone 600 × 300, avec un maximum de 100 éléments et 160 points par tracé.
- Le dessin reste facultatif : sans élément, le payload conserve le comportement antérieur.
- La fonction Supabase `correct-writing` doit être redéployée depuis `supabase/functions/correct-writing/index.ts`.
- L’IA doit distinguer ce qu’elle peut lire de ce qui reste ambigu et ne pas supposer de connexion, de sens ou de relation non visible.




## Documents officiels de Sciences
Les questionnaires et corrigés officiels Sciences 2022 à 2025, ainsi que le questionnaire 2026, sont présents dans `references/official/`. Les pages utilisées dans les questions de Sciences 2025 restent les reproductions originales du livret ; la page 22 est référencée et préchargée pour la question 12.

## Atelier expérimental
L’atelier distingue correctement le facteur que l’on fait varier des conditions que l’on maintient constantes. Les résultats d’exemple sont explicitement signalés comme simulés.

# Cap CE1D 2027 — V17.133.0

## Limitation des corrections IA
La limitation est facultative et désactivée par défaut. Le parent peut l’activer dans **Espace parent → Paramètres & sauvegarde**, puis choisir une limite de 1 à 100 corrections par jour UTC. Lorsque l’option est désactivée, Cap CE1D ne bloque pas les corrections IA au titre de ce quota.

Les supports du sujet officiel de Sciences 2025, questions 6 à 12, sont alignés sur les pages du questionnaire PDF d’origine. Les pages originales sont utilisées sans recréation.

Pour activer cette préférence, appliquer la migration `supabase/migrations/20261228_correct_writing_quota_optional.sql` puis redéployer l’Edge Function `correct-writing`. Le secret `SUPABASE_SERVICE_ROLE_KEY` est requis uniquement si une limite est activée ; il n’est pas nécessaire lorsque la limitation reste désactivée.

## V17.132.0

- Repli de notation explicitement provisoire quand une correction IA manque : estimation par grille affichée avec son dénominateur, sans intégration aux moyennes ni aux acquis confirmés.
- Quota quotidien atomique côté serveur pour `correct-writing` : 20 appels par compte parent et par jour UTC par défaut, configurable par le secret `CORRECT_WRITING_DAILY_LIMIT` (1 à 100).
- Migration Supabase requise : `supabase/migrations/20261228_correct_writing_quota.sql`.
- Déploiement Edge Function requis : `supabase/functions/correct-writing/index.ts`. Ajouter le secret `SUPABASE_SERVICE_ROLE_KEY` à la fonction.

## V17.131.0
Résolution détaillée des brouillons divergents : comparaison et sélection par question lorsque les structures correspondent, avec conservation des versions d’origine. Si les structures diffèrent, le choix entre versions complètes reste disponible.

### V17.130.0 — Résolution explicite des brouillons divergents

- Lorsqu’un brouillon d’exercice ou d’examen comporte plusieurs variantes, une boîte de dialogue présente les versions disponibles, leur date et le nombre de réponses enregistrées.
- L’élève choisit la version complète à reprendre ; les autres variantes sont conservées dans une archive locale attachée au brouillon résolu.
- La résolution déclenche une sauvegarde locale et une nouvelle synchronisation.
- Aucun changement de schéma Supabase requis.
- Limite : il s’agit d’un choix entre versions complètes, pas encore d’une fusion question par question. Les archives de secours ne sont pas encore répliquées comme historique séparé sur Supabase.

# Cap CE1D 2027

## Version actuelle : V17.173.0

### Reprise automatique après une coupure réseau
- Les brouillons restent en attente localement si Supabase est inaccessible.
- La synchronisation est relancée automatiquement au retour du réseau ou lorsque l’application revient au premier plan.
- Une sauvegarde plus ancienne ne peut pas effacer l’indication qu’une modification plus récente attend encore sa synchronisation.

### Synchronisation des brouillons entre appareils
- Les brouillons d’exercice et d’examen blanc sont maintenant inclus dans les données synchronisées avec Supabase.
- La version la plus récente entre le stockage local et la copie cloud est utilisée à la reprise.
- Les suppressions sont synchronisées pour éviter la réapparition d’un ancien brouillon.

### Persistance des demandes de correction IA
- Les demandes de correction IA qui n’aboutissent pas sont maintenant identifiées dans les brouillons d’exercice et d’examen.
- Ces réponses restent sans score et peuvent être soumises à une nouvelle demande de correction.


### Fiabilité des tableaux de bord et de la progression
- Les tentatives dont le score est en attente de correction IA sont conservées dans l’historique, mais exclues des moyennes, tendances, meilleurs scores et critères de maîtrise.
- Les résultats de compétences Sciences ne comptabilisent que les questions effectivement corrigées.
- L’historique parent indique explicitement les résultats en attente.

## Version précédente : V17.126.0

### Supports partagés et repères interactifs
- Le récit « La maison des heures perdues » est désormais affiché automatiquement dans chacune des six questions secondaires qui s’y réfèrent, en entraînement comme en examen blanc, sans duplication dans la banque.
- Les repères interactifs indiquent explicitement l’axe horizontal (abscisses) et l’axe vertical (ordonnées). Les unités spécifiques restent celles définies par chaque énoncé.

## Version actuelle : V17.121.0

### Correction prioritaire de la notation IA
- Le score IA validé est désormais prioritaire pour les réponses construites dans les examens et les exercices.
- L'auto-évaluation de l'élève est conservée séparément à titre informatif.
- Si l'IA est indisponible, l'auto-évaluation validée reste une solution de secours explicitement identifiée.
- Les brouillons d'examen sont rétrocompatibles : les anciennes valeurs `aiScores` étaient en réalité des auto-évaluations et sont migrées vers `selfScores`.

## Version actuelle : 17.120.0

Le format long de mathématiques impose désormais 41 questions et 130 points exactement. La simulation longue de sciences impose 30 questions et 90 points, tout en conservant les quotas par chapitre et les deux dossiers documentaires. Les sélections sont bloquées si les contraintes ne peuvent pas être respectées.

## Version actuelle : 17.117.0

Correction de l’affichage des documents intégrés aux questions documentaires, avertissement de transmission IA mémorisé après accord sur l’appareil, et remédiation renforcée après une réponse incorrecte. Intégration du correctif des pages 5 et 22 des sciences CE1D 2025 et synchronisation du manifeste.

## Version actuelle : 17.116.0

Structuration des six barèmes officiels d’équations à niveaux alternatifs : CE1D 2023 Q15a–c et CE1D 2024 Q26a–c. Les paliers de démarche, erreurs et réponse seule sont exclusifs et ne s’additionnent pas.

# Cap CE1D 2027 — Version 17.116.0

## Version actuelle : 17.116.0

Structuration des 11 derniers barèmes textuels des mathématiques CE1D 2022 : alternatives de calcul, niveaux de démarche, tolérances d’estimation et paliers de construction. Les niveaux d’une même grille sont exclusifs et ne s’additionnent pas.

## Version actuelle : 17.115.0

Extension prudente de la reconnaissance des expressions algébriques équivalentes : développement de parenthèses, distributivité, réduction des termes semblables et puissances entières limitées. Correction également d'un retrait de parenthèse finale qui empêchait certaines expressions parenthésées d'être comparées correctement.

## Version actuelle : 17.110.0

Amélioration ciblée de la reconnaissance des calculs équivalents dans les réponses rédigées en mathématiques. Pour les réponses de référence qui contiennent une égalité numérique, l'application peut reconnaître une autre écriture arithmétique correcte donnant le même résultat (parenthèses, virgule décimale, multiplication et division). Une simple valeur finale ne remplace pas un calcul demandé. L'évaluateur est limité aux opérations numériques simples ; il n'exécute ni code ni fonctions.

## Version actuelle : 17.109.0

Fiabilisation du contrôle des réponses rédigées en mathématiques : suppression de l'attribution automatique de tous les points sur la seule base d'un recouvrement lexical avec le corrigé. Les réponses exactes, variantes acceptées et équivalences algébriques déjà prises en charge restent reconnues. Les questions avec barème restent évaluées par critères ; le commentaire IA demeure facultatif.

## Version actuelle : 17.109.0

Correction du correcteur de la question officielle de mathématiques CE1D 2025, livret 2, Q9 : ajout d’une réponse de référence explicite et validation structurée des effectifs, fréquences et du mode, quelle que soit la mise en forme de la réponse.

Restauration de l’affichage des lecteurs MP3 néerlandais : les questions peuvent désormais utiliser directement leur champ `audioFile`, même lorsque la transcription n’est pas embarquée. La transcription reste proposée uniquement lorsqu’elle existe. Les fichiers audio existants sont conservés.

## Version actuelle : 17.108.0

Consolidation additive du registre global de taxonomie : tous les domaines, niveaux et types d’exercices présents dans les quatre matières sont désormais déclarés. Aucun contenu pédagogique ni média modifié.

Audit transversal des quatre matières : 1 504 questions dans 35 chapitres. Contrôle structurel des réponses, points, taxonomies, priorités et barèmes. Les écarts de registre global sont documentés ; aucun contenu pédagogique n’a été modifié.

Correction du cycle de vie d’une plante à fleurs : support illustré avec quatre étapes biologiquement ordonnées, clé de correction et explications alignées.

# Cap CE1D 2027 — Version 17.87.0

## Version actuelle : 17.87.0

Correction d’accessibilité du graphique de chauffage de l’eau pure : le texte alternatif décrivait une hausse après le palier à 100 °C alors que la portion représentée reste sur ce palier. Le graphique, les données, les questions et le barème sont inchangés.

# Cap CE1D 2027 — Version 17.86.0

## Version actuelle : 17.86.0

Correction de cohérence du bilan hydrique dans `sci-mission-infiltration-sol-002` : ruissellement du sol B corrigé de 45 mL à 15 mL pour un volume versé de 100 mL et 80 mL infiltrés. Le barème reste inchangé.

# Cap CE1D 2027 — Version 17.85.0

## Version actuelle : 17.85.0

Ajout de deux schémas pédagogiques à `sci-mission-circuit-001` : interrupteur ouvert et fil de retour débranché. Les énoncés, réponses, barèmes et compétences sont inchangés.

### Version 17.84.0

## Version actuelle : 17.84.0

Version : 17.84.0

Schéma qualitatif ajouté à l’exercice sur l’évolution d’une population d’insectes. Le visuel distingue clairement une illustration pédagogique de données expérimentales : aucun effectif ni pourcentage n’est inventé.

### Version 17.84.0

## Version actuelle : 17.83.0

Version : 17.84.0


Version : 17.83.0


### Version 17.81.0
Consultation agrandie des documents officiels, interface adaptée aux mobiles et préparation hors ligne facultative de la bibliothèque visuelle. Les pages sources associées aux questions sont également pré-cachées.
## Version actuelle : 17.81.0

Version : 17.81.0

## V17.78.0 – Bibliothèque des visuels officiels de mathématiques et sciences

- Ajout de 254 pages originales de questionnaires CE1D de mathématiques et de sciences (2022–2026), contenant des schémas, graphiques, tableaux ou documents illustrés.
- Pages extraites directement des PDF officiels, sans recréation ni modification du contenu.
- Bibliothèque filtrable par matière, année et type de support.
- Chargement à la demande ; mise en cache après consultation grâce à la stratégie réseau-prioritaire existante.


## V17.77.0 – Extension des supports officiels de français

- Ajout de 20 pages originales issues des dossiers documentaires français 2022, 2023, 2024 et 2026.
- Précision des titres de plusieurs supports français existants, dont les dossiers océans 2025 et Japon 2026.
- Les supports restent dans la bibliothèque officielle ; aucun rapprochement artificiel avec les exercices génériques n’a été créé.

## V17.76.0 – Association des supports officiels aux exercices

- Classification des pages néerlandaises 2023–2024 par compétence réelle : audition, lecture, production écrite.
- Liens contextuels vers les documents officiels ajoutés aux exercices concernés, avec distinction explicite entre correspondance thématique et reproduction d’une question officielle.
- Bibliothèque filtrable par compétence et liens directs vers les supports d’expression orale.

## V17.75.0 – Extension des supports officiels néerlandais 2023–2024

- Ajout de 87 pages officielles : documents de lecture 2023/2024 et fiches élèves des séries orales 2023/2024.
- Images extraites directement des livrets PDF fournis, sans recréation du contenu.
- Bibliothèque visuelle et cache hors ligne étendus.

## V17.74.0 – Bibliothèque de supports visuels officiels français et néerlandais

- Ajout d’une bibliothèque filtrable de 59 pages originales contenant des supports visuels issus des questionnaires officiels fournis : français 2022–2026 et néerlandais 2025–2026.
- Couverture : 23 pages françaises et 36 pages néerlandaises, dont les fiches d’expression orale 2025.
- Les pages sont rendues directement depuis les PDF originaux en WebP haute qualité ; aucun contenu, schéma ou visuel officiel n’a été redessiné.
- Ajout d’un accès depuis les parcours Français et Néerlandais. Les images sont chargées à la demande et mises en cache après consultation.
- Mise à jour du Service Worker, du manifeste audio et de la version.
- Limite explicitée dans l’interface : les pages officielles sont proposées comme ressources documentaires et ne sont pas artificiellement associées à des exercices originaux de la banque.

## V17.73.0 – Restauration de deux supports visuels officiels en mathématiques

- Restauration du schéma officiel des trois barrettes de la question 11 du CE1D Mathématiques 2022 (livret 1, page 10).
- Ajout du support original de la suite de figures de la question 1 du CE1D Mathématiques 2023 (livret 1, page 4) à l’item de formulation de la règle générale, qui était autonome dans la banque mais dépendait du schéma.
- Les deux images sont des pages extraites des questionnaires PDF fournis ; aucun dessin de substitution n’a été inventé.
- Audit comparatif documenté pour les quatre matières ; les tâches purement calculatoires ou textuelles ne reçoivent pas artificiellement une image.

## V17.72.0 – Réparation d’image corrompue et robustesse visuelle

- Restauration de `assets/official/2024/31.png` depuis la page 31 du questionnaire officiel de Sciences 2024 (fichier précédent vide).
- Ajout d’un contrôle d’intégrité des images et d’un script d’audit réutilisable.
- Ajout d’un remplacement accessible lorsqu’une image échoue au chargement, y compris dans les questions injectées dynamiquement.
- Cache Service Worker renouvelé.

# Cap CE1D 2027

## V17.72.0 – Réparation d’image corrompue et robustesse visuelle

- Restauration de 155 pages officielles manquantes référencées dans les questions de Sciences CE1D 2022 à 2026.
- Les images sont rendues directement depuis les questionnaires PDF fournis, en conservant les schémas, tableaux, graphiques et consignes d’origine.
- Vérification de l’existence de toutes les références `assets/official/` utilisées dans les questions de l’application.
- Les images restent chargées à la demande et sont mises en cache par le Service Worker lors de leur consultation ; aucun remplacement par une illustration générée n’a été effectué.

Version actuelle : **17.75.0** (23/12/2026)

## Évolutions de la version 17.64.0
- Sciences : nouveaux exercices de classement et de schématisation, avec lecture de circuits, cycle de l’eau, système digestif et cycle de vie.
- Sciences : ajout d’activités de classification des mélanges, des sources d’énergie et des animaux, avec justification fondée sur des critères observables.
- Néerlandais : grilles de production écrite alignées sur la structure de l’épreuve CE1D 2026 (20 points), avec indicateurs incontournables et plafonnement à 8/20 selon la grille alternative.

## Version 17.63.15

Correction du manifeste audio central : ajout des références `fr-ecoute-q076` à `fr-ecoute-q081` vers le fichier existant `assets/audio/fr-listening-12.mp3`. Renouvellement du cache du service worker afin que le navigateur récupère le manifeste corrigé.

## Version 17.63.13

Ajout de trois exercices originaux de probabilités (tirage sans remise, événement contraire, fréquence observée et probabilité théorique), avec corrigés et barèmes détaillés. Tous sont réservés à l’entraînement (`practice-only`) et n’entrent pas dans les examens blancs. Rapport : `Audit/COMPLEMENT_PEDAGOGIQUE_PROBABILITES_V17.63.14.md`.

## Version 17.63.11

Simulation de 100 examens longs de Mathématiques : contrôle de la couverture des domaines, des chapitres, des profils de tâches, des modèles et des contraintes du premier livret. Aucun contenu actif ni quota modifié. Rapport : `Audit/SIMULATION_GENERATEUR_EXAMENS_MATHS_V17.63.11.md`.

## Version 17.63.10

Analyse de la couverture des quatre domaines mathématiques dans le vivier admissible de l’examen long de 41 questions. Vérification statique des cibles en points, des neuf chapitres, des livrets, des profils de tâches et des limites du générateur. Aucun exercice ni barème actif modifié. Rapport : `Audit/ANALYSE_COUVERTURE_DOMAINES_EXAMEN_MATHS_V17.63.10.md`.

## Version 17.63.9

Renforcement des suites de figures en Mathématiques : schéma visible pour les carrés accolés et deux nouveaux exercices de généralisation illustrés (triangles et mosaïque). Banque Nombres : 55 questions. Rapport : `Audit/SUITES_FIGURES_ILLUSTREES_MATHS_V17.63.9.md`.

## Version 17.63.8

Complément ciblé en Mathématiques : quatre exercices originaux sur les suites, les suites de figures et les invariants. Trois réponses construites disposent d’une grille de correction sur 3 points ; un QCM vérifie la reconnaissance des régularités. Rapport : `Audit/COMPLEMENT_SUITES_REGULARITES_INVARIANTS_MATHS_V17.63.8.md`.

## Version 17.63.7

Revue de couverture de la lecture en Français : inventaire des 310 questions, analyse des types de réponses du chapitre Lecture, contrôle de la composition des deux générateurs d’examen et recommandations ciblées. Aucun contenu actif ni barème modifié. Rapport : `Audit/REVUE_COUVERTURE_LECTURE_FRANCAIS_V17.63.7.md`.

## Version 17.63.6

Correctif de cohérence de la simulation Français 2026 : sélection explicite de la tâche native `fr37-redaction-critique-lecture-01` et conservation de sa grille originale de 35 points. Le générateur vérifie désormais le total de la grille au lieu de redistribuer artificiellement 35 points sur une tâche différente. Rapport ajouté dans `Audit/`.

## Version 17.63.5

Audit de pondération de l’examen blanc de Français : confirmation de la tâche longue à 35 points, clarification de la structure des 40 questions et de la variabilité du total de points. Rapport et matrice ajoutés dans `Audit/`. Aucun exercice ni barème actif modifié.

## Version 17.63.4
- La simulation longue de Français utilise désormais la tâche de production écrite à 35 points (`fr37-redaction-critique-lecture-01`) au lieu de tirer une tâche de 15 points parmi les sept exercices q041–q047.
- La consigne et le barème détaillé de 35 points sont conservés ; les neuf questions de préparation à l’écriture restent inchangées.
- Audit individuel des tâches longues et contrôle de cohérence des grilles ajoutés dans `Audit/`.

Revue ciblée du Français après l’audit externe N°03. Voir les rapports dans `Audit/`.

## Version 17.63.2
Comparaison avec l’audit externe N°03 et correction du cache des réponses partielles audio. Les 74 MP3 présents sont pré-chargés ; aucun audio ni contenu pédagogique n’est supprimé. Voir `Audit/COMPARAISON_AUDIT_EXTERNE_N03_V17.63.2.md`.

## V17.63.1 – Revue transversale des compétences de démarche scientifique
- Analyse des huit chapitres Sciences : 209 questions, dont 84 de type « written ».
- Matrice de répartition par chapitre et compétence ; repérage des compétences transversales mobilisées hors du chapitre « Démarche scientifique ».
- Aucun exercice, corrigé, barème actif, progression ou audio modifié. Rapports : `Audit/REVUE_TRANSVERSALE_COMPETENCES_SCIENCES_V17.63.1.md` et `.csv`.

## V17.63.0 – Revue qualitative du chapitre Histoire de la vie et des sciences
- Revue des 21 questions du chapitre ; contrôle des grilles détaillées et points de vigilance sur hypothèses, preuves, chronologie, causalité et interprétation des modèles.
- Aucun contenu actif ni barème modifié. Rapports : `Audit/REVUE_QUALITATIVE_HISTOIRE_VIE_SCIENCES_V17.63.0.md` et `.csv`.

## V17.62.99 – Revue qualitative du chapitre Corps humain et santé

- Relecture des 27 questions du chapitre Sciences « Corps humain et santé » ; contrôle des 6 barèmes détaillés (6/6 cohérents arithmétiquement).
- Trois supports manquants signalés : schéma de villosité intestinale, schémas du coude et tableau de données sur les échanges gazeux.
- Aucun contenu actif ni barème modifié. Rapports : `Audit/REVUE_QUALITATIVE_CORPS_HUMAIN_V17.62.99.md` et `.csv`.

- Relecture des 35 questions du chapitre « Énergie, chaleur et électricité », dont 13 grilles multicritères.
- Totaux des 13 grilles cohérents avec les points annoncés.
- Aucun barème actif ni contenu pédagogique/audio modifié.
- Rapport : `Audit/REVUE_QUALITATIVE_CORPS_HUMAIN_V17.62.99.md` et `.csv`.

## V17.62.95 – Arbitrage enseignant des barèmes de Sciences du vivant

- Relecture ciblée de sept questions rédigées : réseaux alimentaires, adaptations, classification, organigramme de tri et pollinisation.
- Précisions sur les réponses équivalentes, les critères composites, les crédits partiels déjà prévus et la distinction observation/hypothèse/causalité.
- Aucun barème actif, exercice, corrigé, progression ou audio modifié.
- Rapport : `Audit/ARBITRAGE_ENSEIGNANT_SCIENCES_VIVANT_V17.62.95.md` ; synthèse CSV associée.

## V17.62.94 – Arbitrage enseignant des barèmes de Sciences

- Grille d’arbitrage détaillée pour cinq activités rédigées, sans modification des barèmes actifs ni de leur total.
- Rapport : `Audit/ARBITRAGE_ENSEIGNANT_BAREMES_SCIENCES_V17.62.94.md` ; synthèse CSV associée.

## V17.62.93 – Revue qualitative des barèmes de Sciences
- Inventaire de 209 activités Sciences dans 8 chapitres, dont 84 questions rédigées avec grille de critères.
- Contrôle arithmétique : les 84 sommes de critères correspondent aux points annoncés.
- Revue qualitative des critères composites, seuils quantitatifs, protocoles, réponses alternatives et conclusions proportionnées aux données.
- Aucun barème actif ni exercice modifié ; ajout d’un rapport et d’un inventaire CSV pour validation pédagogique.
- Rapports : `Audit/REVUE_QUALITATIVE_BAREMES_SCIENCES_V17.62.93.md` et `Audit/INVENTAIRE_BAREMES_SCIENCES_V17.62.93.csv`.

# V17.62.92 – Arbitrage pédagogique des barèmes de mathématiques

- Ajout d’une grille d’arbitrage enseignant pour les 12 points d’attention relevés dans la revue qualitative précédente.
- Précision des preuves observables, des équivalences acceptables et des risques de double pénalisation/erreur reportée.
- Aucun barème actif, exercice, réponse attendue, note ou moteur de correction n’a été modifié : la grille constitue un support de validation pédagogique.
- Rapport : `Audit/GRILLE_ARBITRAGE_12_POINTS_ATTENTION_MATHS_V17.62.92.md`.
- Synthèse CSV : `Audit/DECISIONS_12_POINTS_ATTENTION_MATHS_V17.62.92.csv`.

# V17.62.91 – Revue qualitative des barèmes de mathématiques

- Relecture qualitative des 44 questions et barèmes : identification de critères composites, consignes insuffisamment alignées et formulations à objectiver.
- Vérification ciblée des principaux résultats numériques; aucune erreur arithmétique manifeste relevée dans les calculs contrôlés.
- Aucune note, aucun barème et aucun exercice modifiés : les recommandations nécessitent une validation pédagogique avant application.
- Rapport : `Audit/REVUE_QUALITATIVE_BAREMES_MATHS_V17.62.91.md`.

# V17.62.89 – Valorisation prudente des étapes mathématiques

- Clarification de l’auto-évaluation des réponses mathématiques construites : l’élève distingue les étapes correctes du résultat final.
- Les points partiels ne sont attribués que selon les critères d’un barème explicite ; aucun crédit automatique n’est inventé en l’absence de critères.
- Le commentaire IA reste facultatif, indicatif et distinct de la note validée.
- Aucun corrigé, exercice, barème existant, audio ou progression n’a été modifié.

# Cap CE1D 2027 – V17.62.89

### V17.62.88
Le correcteur distingue les réponses arrondies selon la précision explicitement demandée (à l’unité, au dixième, au centième ou au millième). Sans consigne claire, la tolérance historique reste inchangée. Les conversions d’unités compatibles précèdent la comparaison. Voir `Audit/AUDIT_ARRONDIS_TOLERANCES_NUMERIQUES_V17.62.88.md`.

### V17.62.88
Le correcteur reconnaît, dans les questions portant explicitement sur les pourcentages, fractions ou proportions, les équivalences entre pourcentage, fraction et nombre décimal (ex. 25 %, 1/4 et 0,25). La comparaison conserve la tolérance de la question et refuse les dénominateurs nuls. Hors de ce contexte, aucune conversion implicite entre pourcentage et nombre décimal n’est effectuée. Voir `Audit/AUDIT_POURCENTAGES_V17.62.88.md`.

### V17.62.86
Le correcteur des réponses numériques reconnaît les conversions métriques explicites entre unités compatibles : longueur, masse, durée, volume et aire. Les conversions sont limitées aux unités répertoriées et conservent la tolérance de chaque question. Les conversions de température, vitesse, monnaie, pourcentage et unités composées ne sont pas automatisées. Voir `Audit/AUDIT_CONVERSIONS_UNITES_V17.62.86.md`.

### V17.62.83
Les conseils méthodologiques affichés après une réponse sont désormais contextualisés selon la question et son type de réponse. Les conseils spécifiques à chaque question restent prioritaires.


Correction de l’évaluation des expressions littérales : les réponses développées dont la dernière ligne donne le bon résultat sont reconnues, et le conseil méthodologique de la question CE1D 2024 Q9A porte désormais sur le regroupement des termes semblables.

Correction de la présentation du laboratoire interactif Sciences dans le sélecteur de questionnaires : les neuf liens sont désormais disposés dans un conteneur flex avec retour à la ligne, espacements constants et adaptation en une colonne sur petits écrans. Les boutons ne se chevauchent plus lors du passage à la ligne. Cache hors ligne renouvelé. Voir `Audit/AUDIT_AFFICHAGE_LIENS_SCIENCES_V17.62.81.md`.
Correction des productions écrites longues de français FR-Q043 et FR-Q044 : chaque consigne contient désormais son propre récit-support, autonome et visible dans la question. Suppression de la dépendance au récit éventuellement lu dans le bloc précédent ; les indices, conseils et critères de correction renvoient au texte fourni dans la même question. Les récits-supports sont originaux. Cache hors ligne renouvelé. Voir `Audit/AUDIT_AUTONOMIE_QUESTIONS_REDACTION_FR_V17.62.80.md`.

## Version 17.62.79

Ajout de l’atelier `analyse-mesures-atypiques-sciences.html` : analyse de cinq répétitions pour deux modèles d’hélicoptères en papier, repérage d’une mesure atypique, exploitation d’une note de laboratoire, calcul de moyenne avec justification du traitement d’un essai perturbé et conclusion prudente. Quatre activités interactives avec rétroactions explicatives. Ressource reliée aux leçons de Sciences et ajoutée au pré-cache hors ligne. Aucun contenu audio ou exercice antérieur n’a été modifié. Voir `Audit/AUDIT_MESURES_ATYPIQUES_SCIENCES_V17.62.79.md`.

## Version 17.62.78

Activation pédagogique des 18 nouvelles écoutes : NL48 à NL62 et FR10 à FR12. Chaque document est associé à six questions rédigées en français, à un corrigé et à une grille de 12 points. Les critères reprennent les éléments de réponse des scripts préparatoires et valorisent les reformulations fidèles. FR09, déjà actif, est conservé sans modification. Les 19 MP3 reçus sont conservés ; aucun ancien fichier audio n’a été remplacé. Voir `Audit/ACTIVATION_ECOUTES_NL48_62_FR10_12_V17.62.78.md`.

## Version 17.62.77

Intégration des 19 fichiers audio fournis : NL48 à NL62 et FR09 à FR12. Les fichiers sont installés dans `assets/audio/`, enregistrés dans le manifeste central et ajoutés au cache hors ligne. FR09 est déjà associé à ses six questions actives. Les autres nouvelles écoutes restent enregistrées comme ressources audio, mais ne sont pas activées dans les parcours tant que leurs questions et barèmes ne sont pas raccordés à la banque d’exercices. Aucun ancien MP3 n’a été remplacé. Voir `Audit/INTEGRATION_AUDIO_NL48_62_FR09_12_V17.62.77.md`.

## Version 17.62.77

Ajout d’un atelier interactif sur les variables indépendantes, dépendantes et contrôlées, le groupe témoin et la validité d’une expérience. Un protocole volontairement biaisé compare deux engrais avec des conditions d’eau et de luminosité différentes ; cinq activités apprennent à identifier les facteurs confondus, formuler une conclusion prudente et reconstruire un protocole équitable. Ressource `variables-controlees-sciences.html`, accessible depuis les leçons de Sciences et intégrée au cache hors ligne. Données fictives. Voir `Audit/AUDIT_VARIABLES_CONTROLEES_SCIENCES_V17.62.76.md`.

## Version 17.62.75

Ajout d’un dossier interactif de Sciences pour apprendre à croiser un protocole expérimental, un tableau de mesures et un graphique. Quatre activités travaillent la comparaison quantitative, la distinction entre résultat et généralisation, ainsi que l’amélioration d’un protocole. Les données sont fictives. Ressource `analyse-croisee-sciences.html`, accessible depuis les leçons de Sciences et intégrée au cache hors ligne. Voir `Audit/AUDIT_ANALYSE_CROISEE_SCIENCES_V17.62.75.md`.

## Version 17.62.74

Ajout d’un atelier interactif de Sciences consacré à la lecture et à l’interprétation de graphiques expérimentaux : axes, unités, échelle, lecture de valeurs, tendances et limites de l’extrapolation. Ressource autonome `lire-graphiques-sciences.html`, reliée aux leçons de Sciences et intégrée au cache hors ligne. Les données sont fictives et signalées comme telles. Voir `Audit/AUDIT_LECTURE_GRAPHIQUES_SCIENCES_V17.62.74.md`.

## Version 17.62.73

Ajout d’un atelier interactif Sciences consacré à la fiabilité des mesures : répétitions, dispersion, valeurs inhabituelles et conclusions proportionnées aux données. Ressource autonome `fiabilite-mesures-sciences.html`, accessible depuis les leçons et intégrée au cache hors ligne. Les jeux de données sont fictifs et signalés comme tels. Voir `Audit/AUDIT_FIABILITE_MESURES_SCIENCES_V17.62.73.md`.

## Version 17.62.72

Nouveau lot de préparation audio : NL60–NL62 et FR12. Les scripts et questions sont prêts dans les fichiers `audio-scripts-...` et les manifestes TTS NAS. Les MP3 restent à générer et à valider avant activation. Voir `Audit/PREPARATION_ECOUTES_NL60_62_FR12_V17.62.72.md`.

## V17.62.71 — Écoutes NL57–NL59 et FR11
- Préparation de trois écoutes néerlandaises et d'un débat français à trois interlocuteurs.
- 24 questions avec corrigés et barèmes (48 points).
- Scripts ajoutés aux manifestes TTS ; MP3 à générer et valider sur le NAS.
- Les nouveaux exercices restent hors de la banque active jusqu'à validation audio.

## V17.62.70 — Écoutes NL54–NL56 et FR10

- Préparation de trois écoutes longues néerlandaises : exposition scolaire, tournoi sportif et visite de musée.
- Préparation de FR10, reportage à trois interlocuteurs sur un jardin partagé.
- 24 questions au total, avec corrigés et barèmes analytiques (48 points).
- Les scripts sont inscrits aux manifestes TTS ; génération et validation des MP3 restent à effectuer avec l'application TTS du NAS.
- Aucun ancien MP3 ni exercice actif remplacé.

## V17.62.69 — Préparation NL51–NL53 et FR09

- Trois nouveaux scripts d’écoute NL51–NL53, avec dialogues multi-voix, questions en français, corrigés et barèmes (36 points au total).
- FR09 complété par une fiche de compréhension de 12 points et une grille de contrôle audio.
- MP3 en attente de génération et validation via le TTS NAS ; aucun contenu non validé n’est intégré à la banque active.

## V17.62.68 — Préparation pédagogique NL48–NL50

- Trois nouveaux scripts longs ajoutés au manifeste TTS NAS : comparaison critique de données (NL48), choix d'une liaison de transport sous conditions (NL49), répartition de responsabilités et gestion d'une contrainte de présentation (NL50).
- 18 questions préparatoires en français avec corrigés et barèmes analytiques, totalisant 36 points.
- Les contenus restent hors de la banque active jusqu'à génération et validation des trois MP3.
- Les anciens audios et les exercices déjà intégrés sont conservés sans modification.
- Le chantier des écoutes longues de français (FR09 puis dialogues à trois interlocuteurs) reste planifié.

# Cap CE1D 2027

## V17.62.67 — Correctif du mode démo

- Le bouton « Découvrir Cap CE1D » est maintenant raccordé après le chargement des fonctions du mode démo.
- La sortie du mode démo est raccordée au même endroit, après déclaration de sa fonction.
- Le stockage de démonstration reste isolé en mémoire et les synchronisations automatiques sont désactivées en mode démo.

## Intégration pédagogique des écoutes NL33–NL44

- Ajout de 72 questions de compréhension (5 à 7 par écoute) à la banque néerlandaise.
- Réponses attendues, explications, indices, remédiations et barèmes critériés rédigés en français.
- Les questions suivent les scripts : horaires, conditions, responsabilités, hypothèses et inférences.
- Les douze MP3 sont référencés dans les exercices et ajoutés au pré-cache du service worker.


## Préparation des écoutes néerlandaises NL42–NL44

- Ajout de trois scripts au manifeste TTS NAS.
- Progression vers le croisement d'indices, l'analyse de conséquences et l'interprétation d'un message ambigu.
- MP3 non générés et exercices non intégrés à la banque avant validation audio.


## Intégration des audios NL45–NL47

- MP3 NL45, NL46 et NL47 générés et ajoutés au dossier audio.
- NL09 contrôlé : identique au fichier déjà présent.
- Les questions associées aux nouvelles écoutes restent à intégrer après validation de leur contenu.

**Version : 17.62.62**

## Préparation des écoutes NL45–NL47 et suivi des audios longs français

- Trois scripts néerlandais ajoutés au manifeste TTS NAS ; MP3 à générer et valider avant intégration des questions.
- Plan de production français ajouté : FR09 reste à générer/écouter, puis FR10 et suivants seront conçus comme des audios longs dédiés à la compréhension.


## Préparation des écoutes néerlandaises NL36–NL38

- Trois nouveaux scripts ajoutés au manifeste de génération TTS NAS.
- Les audios ne sont pas générés et les exercices ne sont pas encore intégrés dans la banque : validation des MP3 requise.

**Version : 17.62.55**

## Préparation des écoutes néerlandaises NL33–NL35

- Trois nouveaux scripts progressifs ajoutés au manifeste de génération TTS NAS.
- Les audios ne sont pas inclus et les exercices ne sont pas encore publiés dans la banque : validation audio requise.

**Version : 17.62.55**

## Correctifs V17.62.54

- Synchronisation de la version affichée dans le README et du numéro de version du manifeste web.
- Date du pied de page alignée sur la version du 17 décembre 2026.
- Contrôle de cohérence des audios NL30–NL32 et des questions d’écoute associées.

**Version : 17.62.54**

## Nouveautés V17.62.52

- Préparation de l'audio français FR09 « Le journal de l’école » : dialogue à trois interlocuteurs, script et manifeste NAS prêts pour génération.
- Ajout des questions Q058–Q063 : calendrier éditorial, arbitrages budgétaires, sélection des articles, autorisations photos, montage d'interview et validation finale.
- Correction du générateur FR : syntaxe de `FORCE` et vérification limitée à la voix réellement utilisée (`kokoro|ff_siwis`).

## Nouveautés V17.62.51

- Ajout d'une simulation dédiée à l'audition française FR08 : 6 questions ouvertes, 15 points, 30 minutes.
- Ajout du bouton « Simulation audition FR08 » dans les évaluations de français.
- Suppression du script de l'audio dans les consignes visibles par l'élève : la compréhension doit reposer sur l'écoute du MP3.

## Nouveautés V17.62.50

- Intégration du fichier audio FR08 (`fr-listening-08.mp3`) dans les ressources de l'application.
- Ajout des questions ouvertes Q052–Q057 sur la journée portes ouvertes : horaires, capacité, échéances, budget, inscriptions et validation.
- Les huit MP3 français FR01–FR08 sont présents dans `assets/audio`.

## Nouveautés V17.62.49

- Compréhension écrite néerlandaise : six nouvelles questions ouvertes Q046–Q051 dans la banque « Lezen – textes et documents du quotidien ».
- Travail de l’intention de communication, du public cible, de l’inférence, de la comparaison d’avis et de la synthèse.
- Six nouveaux documents authentiques de la vie quotidienne scolaire et associative, avec barèmes analytiques et points partiels.

## Nouveautés V17.62.48

- Compréhension écrite néerlandaise : huit nouvelles questions ouvertes Q038–Q045 dans la banque « Lezen – textes et documents du quotidien ».
- Quatre documents fonctionnels inédits : bibliothèque, entraînement sportif, livraison/retour de colis et perturbation ferroviaire.
- Barèmes analytiques à points partiels, avec formulations acceptées en français et en néerlandais.

## Nouveautés V17.62.47

- Compréhension écrite néerlandaise : ajout de quatre questions ouvertes Q048–Q051 fondées sur les trois documents « Herstelmiddag ».
- Barèmes analytiques à points partiels : consignes, comparaison d’horaires, sécurité et croisement de documents.
- Variantes de réponses acceptées en français et en néerlandais.

## Nouveautés V17.62.46
- Barèmes de l’audition NL Q039–Q046 affinés avec sous-critères et crédit partiel.
- Ajout d’exemples de formulations équivalentes acceptées ; la fonction de correction IA les transmet et doit aussi accepter les synonymes pertinents non listés.
- Validation renforcée de la cohérence des sous-critères et de leurs points dans la fonction Supabase correct-writing.
- Nouvelle épreuve intégrée de néerlandais : 8 questions d’audition (audios 27–28) et 8 questions de lecture, 40 points, 60 minutes.
- Les simulations de lecture et d’audition existantes sont conservées séparément.
- Nouvelle simulation approfondie de lecture NL : 12 questions, 24 points, 45 minutes, à partir d’un e-mail, d’une affiche et d’un article informatif.
- Ajout des exercices Q036–Q047 : compréhension globale, repérage, inférence, sécurité et croisement de documents.
- Simulation de lecture néerlandaise : 12 questions, 24 points et 40 minutes à partir d’un e-mail, d’une affiche et d’un règlement.
- Ajout des questions Q032–Q035 pour approfondir le croisement des documents et l’application des consignes.
- Ajout de huit activités de compréhension écrite NL (Q016–Q023), avec deux textes complets et corrections en français.

## Nouveautés V17.62.40
- Simulation d’audition NL étendue de 12 à 16 questions (Q039–Q054), avec les écoutes 27 à 30 et 60 minutes.

## Nouveautés V17.62.39
- Préparation des scripts NL 32 et FR 08 ; dialogues multi-interlocuteurs, compétences et questions envisagées.
- Les MP3 restent à générer via le TTS NAS ; le générateur français conserve les fichiers existants par défaut.

## Nouveautés V17.62.38
- Préparation de l’écoute NL 31 « De schoolpodcast » ; script et manifeste TTS NAS ajoutés. Le MP3 et les questions attendent le contrôle audio.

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


## V17.62.33 — 13/12/2026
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
- Préparation reproductible de la génération des deux nouvelles écoutes NL 27 et 28 avec `audio-manifest-nl-long.json` et `generate_nl_long_audio.py`.
- Les scripts utilisent les marqueurs d'interlocuteurs `emma` et `lucas` déjà employés par l'intégration TTS du projet, et une voix néerlandaise belge Piper.
- Le générateur ne remplace aucun MP3 existant par défaut ; `--force` ne cible que les deux nouveaux fichiers. Les audios restent à générer sur le NAS et à écouter/valider avant intégration dans la banque.
- Aucune question active, aucun fichier MP3 existant et aucune progression élève ne sont modifiés. Les 38 activités et les 26 audios NL existants sont préservés.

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

## Nouveautés V17.62.22

- Extension de la notation fractionnable au Français : 25 critères de réponses construites décomposés en 63 sous-critères pondérés.
- Décomposition ciblée des réponses multi-éléments : exploitation de dossiers, interprétation de récits, arguments, exemples, avantages, conséquences et propositions.
- Le total de chaque critère fractionné reste strictement identique au barème d’origine ; aucune consigne, réponse attendue ou note maximale n’est modifiée.
- Les sélections utilisent le mécanisme de sous-critères déjà disponible dans les exercices et examens chronométrés.
- Rapport : `Audit/AUDIT_NOTATION_FRACTIONNABLE_FRANCAIS_V17.62.22.md`.

## Nouveautés V17.62.21

- Ajout d'une notation fractionnable pour 20 critères de réponses construites en Sciences : chaque sous-élément peut être estimé séparément (0,25 ou 0,5 point selon le barème existant).
- Le total de chaque critère fractionné reste strictement identique au barème d'origine.
- Les sélections de sous-critères sont sauvegardées dans les brouillons d'examen et restituées dans le corrigé détaillé.
- Les critères non fractionnés conservent leur fonctionnement antérieur ; aucune grille de Français, de Maths ou de Néerlandais n'est modifiée.
- Rapport : `Audit/AUDIT_NOTATION_FRACTIONNABLE_SCIENCES_V17.62.21.md`.

## Nouveautés V17.62.20

- Audit de 179 réponses construites en Français et Sciences (773 critères). Toutes les grilles totalisent le barème annoncé.
- 25 critères de Sciences annoncent un crédit partiel que l’interface à cases à cocher ne calcule pas encore ; correction fractionnable à prévoir après revue pédagogique.
- Rapport : `Audit/AUDIT_QUALITE_BAREMES_REPONSES_CONSTRUITES_V17.62.20.md`.

## Nouveautés V17.62.19

- La grille de critères permet désormais de calculer une estimation personnelle provisoire pour les réponses construites.
- Dans les examens chronométrés et les exercices, l’élève peut valider cette estimation et poursuivre sans dépendre de la disponibilité de Supabase ou de l’IA.
- Le commentaire IA devient facultatif et n’intervient plus dans le score provisoire.
- Les estimations par grille sont explicitement présentées comme des auto-évaluations, et non comme des corrections objectives.
- Les grilles dont le total ne correspond pas au barème de la question ne peuvent pas être utilisées pour calculer une estimation.
- Rapport : `Audit/AUDIT_CORRECTION_IA_OPTIONNELLE_V17.62.19.md`.

## Nouveautés V17.62.18

- Fiabilisation de la reprise des examens interrompus : sauvegarde d’une échéance absolue pour éviter de restituer du temps après une interruption.
- Compatibilité maintenue avec les brouillons antérieurs (version 1) : leur échéance est reconstruite à partir de la date de sauvegarde et du temps restant enregistré.
- Sauvegarde supplémentaire lors du masquage de l’application et de `pagehide`.
- Rapport : `Audit/AUDIT_PASSATION_REPRISE_EXAMENS_V17.62.18.md`.

## Nouveautés V17.62.17

- Deuxième paire de dossiers documentaires pour l’examen blanc long de Sciences : pollinisation et séparation d’un mélange contenant des particules et une substance dissoute.
- Les dossiers alternent avec la paire précédente entre deux passations successives. La structure de 30 questions et les deux blocs sont conservés.
- Les deux nouvelles missions disposent chacune d’un barème détaillé sur 8 points.
- Rapport : `Audit/AUDIT_EXAMEN_BLANC_SCIENCES_ALTERNATIF_V17.62.17.md`.

## Nouveautés V17.62.16

- L’examen blanc long de Sciences (30 questions, deux blocs de 20 + 10) intègre désormais systématiquement deux dossiers documentaires multi-documents distincts : isolation thermique dans le bloc 1 et qualité d’un ruisseau dans le bloc 2.
- Chaque dossier est conservé s’il figure déjà dans la sélection de base ; sinon, il remplace une question non rédigée du même chapitre et du même bloc, sans augmenter le nombre total de questions.
- Les autres quotas de chapitres, les banques de questions historiques et les progressions restent préservés.
- Rapport : `Audit/AUDIT_EXAMEN_BLANC_SCIENCES_MULTI_DOSSIERS_V17.62.16.md`.

# Cap CE1D 2027 – V17.62.19

## Nouveautés V17.62.16

- Deux dossiers documentaires Sciences originaux multi-documents.
- Une mission multi-documents garantie dans chaque examen blanc Sciences.
- Garde-fou du générateur long Sciences : une mission documentaire déjà sélectionnée ne peut pas être réinsérée lors d’une évolution future de la sélection.
- Audit du code réel sur 10 000 simulations avant et après le garde-fou : aucun doublon observé ; 30 questions, blocs 20 + 10 et une mission par examen.
- Aucun exercice, réponse, barème ou progression existante modifié.
- Rapport : `Audit/AUDIT_GENERATEUR_EXAMENS_SCIENCES_V17.62.13.md`.

## Nouveautés V17.62.12
- Audit transversal des 205 questions Sciences : contrôle des 80 grilles de réponses construites et des 365 critères. Tous les totaux de barème sont cohérents.
- Renforcement du correcteur IA pour l’évaluation des raisonnements scientifiques : observation/interprétation/conclusion, causalité prudente, équivalences et crédit de méthode.
- Aucun exercice ni barème existant modifié.
- Rapport : `Audit/AUDIT_CORRECTIONS_BAREMES_SCIENCES_V17.62.12.md`.

## Nouveautés V17.62.11
- Audit d’alignement du chapitre Histoire de la vie et des sciences avec les six attendus de la rubrique 6 des Socles. Aucun ajout redondant aux 21 questions existantes.
- Rapport : `Audit/AUDIT_ALIGNEMENT_HISTOIRE_VIE_SCIENCES_V17.62.11.md`.

## Nouveautés V17.62.10
- Chapitre Sciences « Les êtres humains et l’environnement » : ajout d’un repère explicite sur le périmètre des Socles, la place du terme « écosystème » et la distinction entre sensibilisation environnementale et évaluation certificative.
- Ajout d’une méthode de réponse en quatre temps : décrire, expliquer, proposer, justifier.
- Les 17 questions du chapitre Environnement et toutes les banques d’exercices sont conservées.
- Rapport : `Audit/AUDIT_ALIGNEMENT_SOCLES_ENVIRONNEMENT_V17.62.10.md`.

# Cap CE1D 2027 – V17.62.9

## Nouveautés V17.62.9
- Renforcement du chapitre Sciences « Le vivant » : chaînes/réseaux alimentaires, reproduction, stimulus-récepteur-réaction et méthode de réponse CE1D.
- Ajout de schémas didactiques SVG ; aucune question ni progression existante modifiée.
- Rapport : `Audit/AUDIT_RENFORCEMENT_THEORIE_VIVANT_V17.62.9.md`.

# Cap CE1D 2027 – V17.62.8

## Nouveautés V17.62.8

- Ajout d’une leçon et d’une mission documentaire originales pour la compétence C3 : agencer des indices et construire une piste de recherche.
- Rapport : `Audit/AUDIT_RENFORCEMENT_C3_INDICES_V17.62.8.md`.

## Nouveautés V17.62.7
- Audit ciblé des compétences C3, C4, C7, C8 et C14 à partir des consignes, réponses de référence, explications et barèmes réels des questions Sciences V17.62.6.
- C3 reste la priorité de développement ; C4, C8 et C14 disposent déjà d’activités explicites et ne nécessitent pas de série redondante immédiate.
- Rapport détaillé : `Audit/AUDIT_COUVERTURE_C1_C17_CIBLAGE_V17.62.7.md`.
- Aucun exercice, identifiant, réponse, correction, barème ou historique de progression modifié.

# Cap CE1D 2027 – V17.62.6

## Nouveautés V17.62.6
- Renforcement du chapitre « Corps humain et santé » avec une leçon guidée consacrée à la coopération des appareils digestif, respiratoire, circulatoire et excréteur.
- Parcours explicatifs des nutriments et du dioxygène, rôle du transport sanguin et distinction entre les voies d’élimination.
- Schéma fonctionnel original, méthode de synthèse et erreurs fréquentes.
- Cadrage sur les Socles : fonctions et complémentarité des appareils, sans anatomie exhaustive ni détails physiologiques hors niveau attendu.
- Aucun exercice, identifiant, réponse, corrigé, barème ou historique de progression modifié.

## Nouveautés V17.62.6
- Renforcement de la théorie « Énergie, chaleur et électricité » : chaîne énergétique, méthode de diagnostic d’un circuit, distinction des trois transferts thermiques, rôle des isolants et exemples comparatifs.
- Ajout de schémas explicatifs accessibles pour la chaîne énergétique et les circuits ouvert/fermé.
- Clarification du vocabulaire masse/poids, force/pression et chaleur/température ; les calculs de mécanique sont explicitement contextualisés comme approfondissements lorsque l’énoncé ou le cours les mobilise.
- Rappels proportionnés sur lumière et son, et méthode générale de réponse à une question CE1D.
- Aucun exercice, identifiant, réponse, corrigé, barème ou historique de progression modifié.

# Cap CE1D 2027 – V17.62.6

## Nouveautés V17.62.4
- Renforcement de la théorie du chapitre « Matière, mélanges et transformations » : dissolution illustrée en trois étapes, distinction soluté/solvant/solution, solubilité et miscibilité, exemples de mélanges et critères d’observation.
- Méthode de calcul de la masse volumique explicitée : mesure de la masse, mesure du volume, déplacement d’eau, unités compatibles et interprétation prudente.
- Ajout d’un tableau d’aide au choix des techniques de séparation selon les propriétés des constituants et l’objectif de récupération.
- Aucun exercice, identifiant, réponse, corrigé, barème ou historique de progression modifié.

## Nouveautés V17.62.3
- Clarification des sections 7 et 8 du chapitre « L’air, l’eau et le sol » : la section 7 traite du volume, de la compressibilité et de la pression d’un gaz enfermé ; la section 8 traite de la masse de l’air et de la pression atmosphérique à l’aide de démonstrations distinctes.
- Exemples guidés, précautions et distinction explicite entre pression d’un gaz enfermé et pression atmosphérique.
- Service worker renforcé : stratégie réseau d’abord avec cache en secours pour les requêtes GET de même origine ; mise à jour des ressources en cache après réponse réseau réussie ; activation immédiate du nouveau worker, suppression des anciens caches et rechargement contrôlé de la page lors du changement de contrôleur.
- Enregistrement avec `updateViaCache: 'none'` et vérification de mise à jour du service worker.
- Aucun exercice, identifiant, réponse, barème ou historique de progression n’a été modifié.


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


## Mise à jour V17.62.53
Audios néerlandais NL30–NL32 intégrés. Dix questions ouvertes supplémentaires (NL31–NL32, Q055–Q064) avec barèmes détaillés et corrections en français.


### V17.62.63 — Préparation des écoutes NL45–NL47
15 questions avec réponses attendues et barèmes sont préparées dans `questions-nl-listening-45-47-draft.md`. Elles seront intégrées à la banque après validation audio/script. Le chantier des longs audios de compréhension en français reste à poursuivre.


### V17.62.64 — Réparation de l'écran de connexion
Le formulaire élève est maintenant placé directement dans la zone d'accueil, plutôt que déplacé dynamiquement au démarrage. Le bouton d'accès parent bénéficie d'un branchement explicite. Le cache du service worker est renouvelé.


### V17.62.65 — Correction bloquante JavaScript
Une accolade manquante dans la banque d'écoute a été corrigée. Elle empêchait le chargement du script principal, notamment des fonctions de connexion.


### V17.62.66 — Mode démo
Le mode démo démarre avec un profil fictif temporaire et un stockage mémoire isolé. Les fonctions de synchronisation Supabase sont neutralisées pendant cette session. La démonstration ne doit pas être considérée comme validée sur toutes les fonctionnalités avant les tests fonctionnels dédiés.


## Mise à jour V17.62.90 — Audit des barèmes mathématiques

Audit structurel reproductible de 44 barèmes : cohérence des totaux et du nombre de critères vérifiée. Les résultats détaillés sont dans `Audit/RESULTATS_AUDIT_BAREMES_MATHS_V17.62.90.csv` et les limites dans `Audit/AUDIT_BAREMES_MATHEMATIQUES_V17.62.90.md`. La revue pédagogique humaine reste nécessaire ; aucun barème ni exercice n’a été modifié.

### Simulation orale néerlandaise (V17.66.0)
Une simulation complète est accessible depuis les chapitres « Spreken » et « Interactie ». Elle propose huit situations inspirées des fiches officielles 2026, une première prise de parole, des questions d’interaction en néerlandais et une autoévaluation sur 30 points. Les relances sont des supports d’entraînement et non un script officiel.


### Simulation orale néerlandaise (V17.67.0)
La phase d’interaction propose désormais un entraînement guidé, question par question. Après sa réponse orale, l’élève choisit s’il a répondu brièvement, de façon développée ou s’il a demandé de répéter ; le partenaire fournit une réaction adaptée et une relance. Cette sélection est une auto-déclaration et non une reconnaissance ou une analyse de la parole.


### Dialogue bilatéral néerlandais (V17.68.0)
Pour chacune des huit situations, l’élève dispose de deux questions possibles à poser au partenaire et peut révéler une réponse modèle après avoir parlé. Ces réponses sont des exemples d’entraînement, pas un dialogue officiel ni une génération automatique.


### Réponses modèles à trois niveaux – expression orale néerlandaise (V17.69.0)

Les 16 questions que l’élève peut poser dans les huit situations disposent de trois réponses modèles progressives (courte, correcte, développée), chacune accompagnée de sa traduction française. Les réponses restent masquées jusqu’à leur demande. Les traductions servent à comprendre le sens et ne constituent pas un texte à mémoriser.

### Mode examen blanc oral néerlandais (V17.70.0)
Le module de simulation orale propose désormais un mode examen blanc : situation tirée au sort, préparation chronométrée (2 min), présentation (3 min), interaction (5 min), puis autoévaluation sur 30 points. Ces durées sont des paramètres d’entraînement et ne sont pas annoncées comme des durées officielles. Les aides et réponses modèles sont masquées pendant ce mode.


## V17.94.0 — Audit des protocoles expérimentaux
- Précision de l’exercice `sci-mission-protocole-variables-002` : le protocole B est le meilleur des trois, mais la distance à la lampe peut aussi modifier la température et un seul plant par distance ne permet pas de répétitions. La correction, l’indice, la remédiation et le barème intègrent désormais ces limites et les améliorations attendues.


## V17.94.0 — Audit de cohérence des données et résultats
- Contrôle ciblé de cinq exercices de sciences comportant mesures, tableaux ou calculs. Aucune incohérence numérique ou contradiction réponse/barème détectée ; aucun contenu pédagogique modifié.


## V17.94.0 — Précision des barèmes de sciences
- Précision des crédits partiels dans trois barèmes écrits : comparaison physico-chimique et biologique du ruisseau, classement des sources d'énergie et propositions de réduction des déchets. Les totaux et réponses attendues restent inchangés.


## V17.94.0 — Précision des barèmes de sciences
- Précision des crédits partiels dans trois barèmes écrits : comparaison du ruisseau, classement des sources d'énergie et propositions de réduction des déchets. Correction d'un barème qui totalisait 7 points pour une question annoncée sur 6. Les réponses attendues et les totaux des exercices restent inchangés.


### V17.130.0 — Préservation des brouillons concurrents

Lorsqu'une synchronisation rencontre deux versions différentes d'un même brouillon d'exercice ou d'examen, la version la plus récente reste la version active et les autres sont conservées dans `conflictVersions` (`hasConflict: true`). Cela évite leur suppression silencieuse. La comparaison et la résolution interactive des conflits restent à développer.

## Renforcement pédagogique Sciences — V17.135.0
Trois tâches originales d’entraînement ont été ajoutées : schématisation d’un circuit avec symboles conventionnels (5 points), forces réciproques et vecteurs à l’échelle (6 points), construction d’un organigramme de détermination (6 points). Elles sont identifiées comme entraînement original et ne modifient pas les épreuves officielles.


## Persistance des réponses en cours — V17.136.0

Les réponses textuelles ou rédigées en cours de saisie dans un exercice sont maintenant conservées dans le brouillon de session, avec l’identifiant de la question active. La restauration vérifie cet identifiant avant de réinjecter le texte, afin d’éviter de l’afficher sur une autre question. Les réponses déjà validées et leur format restent inchangés.


## Fusion des réponses en cours — V17.137.0

Le résolveur des brouillons d’exercices tient désormais compte de la réponse en cours de saisie, qui est stockée séparément des réponses validées. Lors d’une fusion par question, il conserve la réponse active issue de la version sélectionnée pour cette question ; si aucune sélection ne correspond à une réponse active, il conserve celle de la version la plus récente.


### V17.160.0 — Flèches à double pointe
- Ajout du choix entre flèche simple et flèche à deux pointes dans l’éditeur de schémas scientifiques.
- Le choix est conservé dans le dessin, repris à la correction IA et respecté à l’export SVG/PNG.


### V17.179.0

Reprise des corrections IA depuis le corrigé d’un examen terminé, avec mise à jour de la tentative existante, de son score et de ses bilans.
