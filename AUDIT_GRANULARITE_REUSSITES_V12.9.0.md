# Audit de granularité des réussites – V12.9.0

## 1. Objet et méthode

Vérifier si une réussite unique par chapitre représente correctement les compétences travaillées dans les quatre matières. Analyse de la banque `DATA` de V12.8.0, des `competencyId` affectés aux questions, de l’enregistrement des tentatives et de la fonction `chapterCompetency()`.

## 2. Fonctionnement technique constaté

À la fin d’un entraînement, les réponses sont regroupées par `competencyId`. L’application enregistre dans `attempt.competencies` un résultat par compétence rencontrée : identifiant, nom, nombre de réponses, nombre de réponses correctes et pourcentage.

Pourtant, la réussite parentale ne lit pas ces résultats par compétence. `chapterCompetency()` calcule une moyenne pondérée des trois dernières tentatives du chapitre, puis applique un seuil et un nombre minimal de tentatives à l’ensemble du chapitre.

L’application possède donc déjà une donnée plus précise que celle utilisée pour déclarer une réussite.

## 3. Inventaire de la banque

- **35 chapitres**
- **832 activités**
- **9 chapitres** ont déjà plusieurs identifiants de compétence dans leurs questions.

| Matière | Chapitre | Activités | Identifiants de compétence |
|---|---|---:|---:|
| Français | Comprendre un récit et un dossier documentaire (`lecture`) | 35 | 1 |
| Français | Grammaire, classes et fonctions (`grammaire`) | 23 | 1 |
| Français | Conjugaison, accords et système des temps (`conjugaison`) | 23 | 1 |
| Français | Orthographe grammaticale, lexicale et ponctuation (`orthographe`) | 23 | 1 |
| Français | Produire un texte : raconter, informer et argumenter (`redaction`) | 35 | 1 |
| Français | Compréhension à l’écoute (`ecoute`) | 30 | 1 |
| Français | Organisation et cohérence des textes (`organisation`) | 15 | 1 |
| Français | Vocabulaire, lexique et intention des textes (`vocabulaire`) | 15 | 1 |
| Mathématiques | Nombres, numération et divisibilité (`nombres`) | 23 | 11 |
| Mathématiques | Calcul numérique et priorités opératoires (`calcul`) | 24 | 10 |
| Mathématiques | Calcul littéral et équations (`algebre`) | 23 | 11 |
| Mathématiques | Géométrie plane et transformations (`geometrie`) | 46 | 13 |
| Mathématiques | Solides, vues, patrons et volumes (`solides`) | 34 | 17 |
| Mathématiques | Grandeurs, mesures et proportionnalité (`proportion`) | 26 | 15 |
| Mathématiques | Fractions et nombres rationnels (`fractions`) | 22 | 14 |
| Mathématiques | Statistiques et traitement de données (`donnees`) | 37 | 22 |
| Mathématiques | Probabilités et expériences aléatoires (`probabilites`) | 20 | 10 |
| Sciences | La démarche scientifique (`demarche`) | 23 | 1 |
| Sciences | Le vivant et les besoins des êtres vivants (`vivant`) | 24 | 1 |
| Sciences | Matière, mélanges et transformations (`matiere`) | 23 | 1 |
| Sciences | Énergie, chaleur et électricité (`energie`) | 23 | 1 |
| Sciences | Corps humain et santé (`corps`) | 23 | 1 |
| Sciences | L’air, l’eau et le sol (`air-eau-sol`) | 12 | 1 |
| Sciences | Les êtres humains et l’environnement (`environnement`) | 12 | 1 |
| Sciences | Histoire de la vie et des sciences (`histoire`) | 12 | 1 |
| Néerlandais | Werkwoorden in de tegenwoordige tijd (`present`) | 15 | 1 |
| Néerlandais | Woordenschat – dagelijks leven (`woordenschat`) | 15 | 1 |
| Néerlandais | Zinsbouw en ontkenning (`zinsbouw`) | 15 | 1 |
| Néerlandais | Tekstbegrip – comprendre un texte (`lezen`) | 15 | 1 |
| Néerlandais | Schrijven – phrases et documents simples (`schrijven`) | 15 | 1 |
| Néerlandais | Luisteren – comprendre un message oral (`luisteren`) | 30 | 1 |
| Néerlandais | Lezen – textes et documents du quotidien (`lezen-a2`) | 36 | 1 |
| Néerlandais | Schrijven – messages et textes courts (`schrijven-a2`) | 30 | 1 |
| Néerlandais | Spreken – présenter et décrire (`spreken`) | 25 | 1 |
| Néerlandais | Interactie – dialoguer et réagir (`interactie`) | 30 | 1 |

## 4. Chapitres multi-compétences déjà identifiés

- **Mathématiques – Nombres, numération et divisibilité** (`nombres`, 23 activités) : `math_m01_compare` (3), `math_m01_bound` (3), `math_m01_order` (2), `math_m01_decimal` (2), `math_m01_div` (1), `math_m01_ppcm` (1), `math_m01_integer` (1), `math_nombres` (2), `math_m01` (6), `math_prime_factorisation` (1), `math_divisibility` (1).
- **Mathématiques – Calcul numérique et priorités opératoires** (`calcul`, 24 activités) : `math_m02_signed` (4), `math_m02_priority` (4), `math_m02_decimal` (2), `math_m02_powers` (1), `math_m02_estimate` (1), `math_m02_priorities` (1), `math_calcul` (2), `math_m02` (7), `math_order_operations` (1), `math_order_argument` (1).
- **Mathématiques – Calcul littéral et équations** (`algebre`, 23 activités) : `math_m03_substitute` (1), `math_m03_reduce` (2), `math_m03_expand` (2), `math_m03_factor` (1), `math_m03_equation` (4), `math_m03_model` (2), `math_m03_equations` (1), `math_algebre` (2), `math_m03` (6), `math_equation` (1), `math_literal_model` (1).
- **Mathématiques – Géométrie plane et transformations** (`geometrie`, 46 activités) : `math_m04_angles` (4), `math_m04_triangle` (2), `math_m04_quad` (2), `math_m04_circle` (1), `math_m04_lines` (2), `math_m04_transform` (1), `math_m04_construct` (1), `math_geometrie` (2), `Repérage et transformations` (1), `Angles et propriétés` (1), `math_m04` (27), `math_axial_symmetry_coordinates` (1), `math_rhombus_diagonals` (1).
- **Mathématiques – Solides, vues, patrons et volumes** (`solides`, 34 activités) : `math_m05_solids` (3), `math_m05_nets` (1), `math_m05_volume` (6), `math_m05_scale` (1), `math_m05_units` (1), `math_m05_views` (1), `math_solides` (2), `math_m05` (7), `math_cuboid_volume` (1), `math_cube_net` (2), `math_pyramid_elements` (1), `math_prism_elements` (1), `math_solid_views` (3), `math_volume_context` (1), `math_volume_conversion` (1), `math_cylinder_net` (1), `math_cavalier` (1).
- **Mathématiques – Grandeurs, mesures et proportionnalité** (`proportion`, 26 activités) : `math_m06_convert` (3), `math_m06_area` (1), `math_m06_perimeter` (1), `math_m06_scale` (1), `math_m06_prop` (2), `math_m06_percent` (2), `math_m06_rate` (1), `math_m06_time` (1), `math_m06_proportion` (1), `math_proportion` (2), `Proportionnalité` (1), `Pourcentages` (1), `math_m06` (7), `math_direct_proportion` (1), `math_percentage` (1).
- **Mathématiques – Fractions et nombres rationnels** (`fractions`, 22 activités) : `math_m07_meaning` (1), `math_m07_equiv` (1), `math_m07_simplify` (1), `math_m07_compare` (1), `math_m07_add` (2), `math_m07_multiply` (1), `math_m07_divide` (1), `math_m07_quantity` (3), `math_m07_decimal` (1), `math_m07_fraction_calculation` (1), `math_fractions` (2), `math_m07` (5), `math_fraction_add` (1), `math_compare_fractions` (1).
- **Mathématiques – Statistiques et traitement de données** (`donnees`, 37 activités) : `math_m08_vocab` (1), `math_m08_frequency` (1), `math_m08_effectif` (1), `math_m08_mode` (1), `math_m08_mean` (3), `math_m08_graph` (2), `math_m08_spread` (1), `math_m08_interpret` (2), `math_m08_average` (1), `math_donnees` (2), `Statistiques` (1), `Fréquences et pourcentages` (1), `math_m08` (10), `math_statistics_frequency` (1), `math_average` (1), `math_graph_reading` (2), `math_graph_interpretation` (1), `math_graph_average` (1), `math_graph_construction` (1), `math_graph_table_link` (1), `math_range` (1), `math_bar_chart` (1).
- **Mathématiques – Probabilités et expériences aléatoires** (`probabilites`, 20 activités) : `math_m09_random` (1), `math_m09_universe` (1), `math_m09_probability` (6), `math_m09_equiprob` (2), `math_m09_complement` (1), `math_m09_decimal` (1), `math_m09_count` (1), `math_probabilites` (2), `math_m09` (4), `math_probability_ratio` (1).

Ces identifiants fins sont surtout présents en mathématiques. Le calcul actuel les fusionne néanmoins en une seule réussite de chapitre.

## 5. Diagnostic par matière

### Français

Les huit chapitres utilisent un identifiant principal par chapitre. Cette organisation est simple, mais certains chapitres sont composites :
- **Lecture** : informations explicites, inférences, justification par indices, organisation du récit et comparaison de documents.
- **Écoute** : repérage d’informations, compréhension globale et interprétation.
- **Rédaction** : respect de la consigne, pertinence du contenu, organisation et maîtrise de la langue.

La production écrite bénéficie déjà d’une validation humaine. Pour lecture et écoute, une subdivision peut rendre les réussites plus informatives, à condition d’affecter précisément chaque activité à une sous-compétence.

### Mathématiques

C’est la matière où le problème est le plus objectivable : les questions possèdent déjà des identifiants spécifiques (angles, triangles, équations, conversions, pourcentages, moyenne, lecture de graphique, etc.), mais la réussite parentale les agrège au niveau du chapitre.

Une réussite unique en géométrie ou en données/statistiques est trop générale. Un élève pourrait réussir les questions sur les angles tout en échouant aux constructions, sans que la réussite globale rende cette faiblesse visible.

**Conclusion : la granularité par compétence doit être prioritaire en mathématiques.**

### Sciences

Les huit chapitres ont un identifiant principal par chapitre. Cette organisation est globalement cohérente avec les grands thèmes. La démarche scientifique reste toutefois composite : hypothèse, variable, protocole, interprétation des résultats et communication de la conclusion. Il faudra vérifier si ces gestes sont assez répétés pour justifier des réussites séparées.

Pour les autres chapitres, garder une réussite de synthèse tant que les activités ne permettent pas une mesure répétée et fiable des sous-compétences.

### Néerlandais

Les dix chapitres ont chacun un identifiant principal et couvrent des domaines déjà distincts (lecture, audition, expression écrite, expression orale et interaction). La granularité actuelle est plus défendable. Les productions écrites et orales concernées nécessitent une validation humaine ; une réussite ne doit pas laisser croire qu’une compétence orale est acquise sur la seule base de QCM ou de réponses préparatoires.

## 6. Décisions recommandées

### Priorité 1 – Mathématiques
Exploiter les résultats `attempt.competencies` pour calculer les réussites par identifiant de compétence. Chaque compétence devrait disposer de son propre seuil et de son propre minimum de tentatives. Si elle n’a pas été rencontrée dans plusieurs entraînements, afficher « Données insuffisantes ».

### Priorité 2 – Français
Subdiviser d’abord lecture, écoute et rédaction. Définir des sous-compétences observables et affecter chaque activité à une compétence principale. Éviter qu’une même question compte artificiellement pour plusieurs réussites.

### Priorité 3 – Sciences
Examiner les 23 activités de « Démarche scientifique » pour déterminer si les étapes de la démarche sont suffisamment répétées pour faire l’objet de réussites séparées.

### Priorité 4 – Néerlandais
Conserver les chapitres comme unités principales, tout en vérifiant la cohérence entre les formats d’activité et les validations humaines.

## 7. Modèle de calcul recommandé

Pour une compétence donnée :
1. Ne retenir que les tentatives d’entraînement qui contiennent effectivement cette compétence.
2. Calculer son résultat dans chaque tentative.
3. Retenir les trois dernières tentatives disponibles pour cette compétence, avec les poids 1, 2 et 3.
4. Appliquer le seuil configuré et le minimum de deux ou trois tentatives.
5. Conserver la validation humaine lorsqu’elle est nécessaire.
6. Si la compétence n’a pas été suffisamment exercée, afficher « Données insuffisantes » et non « non maîtrisée ».

Cela évite qu’un élève obtienne une réussite en géométrie simplement parce qu’il a bien répondu aux angles alors qu’il n’a pas encore travaillé les constructions.

## 8. Décision de la V12.9.0

**Audit terminé – aucun changement de calcul appliqué dans cette version.**

La prochaine transformation doit commencer par les mathématiques, où les identifiants fins existent déjà et peuvent être exploités sans inventer une nouvelle taxonomie. Le travail de subdivision du français et de la démarche scientifique viendra ensuite, après affectation précise des activités.

## 9. Intégrité

- Aucun exercice, corrigé, barème ou identifiant de question modifié.
- Aucun historique de progression, réussite ou badge effacé.
- Aucune donnée Supabase modifiée.
- La présente version ne change pas encore la logique de calcul des réussites.
- Archive source : Cap-CE1D V12.8.0.
