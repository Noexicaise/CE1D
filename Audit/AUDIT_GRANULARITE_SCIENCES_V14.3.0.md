# Audit de granularité des réussites en sciences – V14.3.0

## Objet et périmètre

Audit des 152 exercices de sciences répartis dans les huit chapitres de la banque V14.2.0. L'objectif est de déterminer si les réussites peuvent être suivies par sous-compétence sans fabriquer des catégories trop petites ou pédagogiquement artificielles.

L'inventaire porte sur les questions réellement présentes dans `DATA.sci`, leurs consignes, leurs formats et les objectifs évalués. Il ne constitue pas une nouvelle validation officielle de conformité aux Socles : il s'agit d'un audit de cohérence interne de la granularité du suivi.

## Décision

Le suivi par compétence est activé dans cinq chapitres, avec 15 compétences au total. Trois chapitres restent suivis globalement. Toutes les questions des cinq chapitres retenus sont affectées à une compétence principale, et aucun groupe activé ne contient moins de quatre questions.

| Chapitre | Exercices | Compétences | Répartition | Décision |
|---|---:|---:|---|---|
| Démarche scientifique | 23 | 3 | 9 / 8 / 6 | Suivi détaillé |
| Le vivant et les besoins des êtres vivants | 24 | 3 | 9 / 9 / 6 | Suivi détaillé |
| Matière, mélanges et transformations | 23 | 3 | 8 / 11 / 4 | Suivi détaillé |
| Énergie, chaleur et électricité | 23 | 3 | 14 / 4 / 5 | Suivi détaillé |
| Corps humain et santé | 23 | 3 | 8 / 8 / 7 | Suivi détaillé |
| L’air, l’eau et le sol | 12 | — | — | Suivi global conservé |
| Les êtres humains et l’environnement | 12 | — | — | Suivi global conservé |
| Histoire de la vie et des sciences | 12 | — | — | Suivi global conservé |
| **Total** | **152** | **15** | **116 questions suivies finement** | **5 chapitres détaillés / 3 globaux** |

## Détail des compétences activées

### 1. Démarche scientifique – 23 exercices

- **Concevoir une investigation et un protocole** (9) : variables, hypothèse testable, témoin, conditions comparables, conception ou critique d'un protocole.
- **Mesurer et représenter des résultats** (8) : instruments, répétition et fiabilité des mesures, données quantitatives, tableaux, calculs simples et représentation graphique.
- **Analyser les résultats et conclure** (6) : lecture des observations, distinction observation/interprétation, conclusion, analyse d'un résultat inattendu et remise en ordre des étapes.

La répartition suit les opérations de la démarche expérimentale. Les exercices complexes peuvent mobiliser plusieurs opérations, mais sont rattachés à l'objectif dominant demandé à l'élève.

### 2. Le vivant et les besoins des êtres vivants – 24 exercices

- **Décrire les êtres vivants et leurs fonctions** (9) : caractéristiques du vivant, besoins, photosynthèse, fonctions d'organes, énergie et fonctions biologiques.
- **Expliquer les relations dans les écosystèmes** (9) : écosystème, chaînes et réseaux alimentaires, biodiversité, herbivorie, décomposeurs, espèces invasives et équilibre écologique.
- **Étudier la reproduction, la classification et l'adaptation** (6) : niveaux d'organisation, reproduction sexuée, pollinisation, critères de classification et adaptations au milieu.

### 3. Matière, mélanges et transformations – 23 exercices

- **Décrire les états et les changements d'état** (8) : états physiques, compressibilité, fusion, solidification, condensation, vaporisation et lecture d'une courbe de chauffage.
- **Caractériser et séparer les mélanges** (11) : mélanges homogènes/hétérogènes, dissolution, décantation, filtration, aimantation, évaporation et séparation de constituants.
- **Identifier les transformations et les propriétés des matériaux** (4) : indices de transformation chimique, comparaison de transformations et identification d'un matériau à partir de mesures de masse et de volume.

Le dernier groupe est volontairement au seuil minimal de quatre questions. Il faudra le réexaminer si le contenu évolue : il ne doit pas être subdivisé davantage.

### 4. Énergie, chaleur et électricité – 23 exercices

- **Comprendre l'électricité et les formes d'énergie** (14) : circuits, conducteurs et isolants, sources et formes d'énergie, conversions, bilan énergétique, chaîne énergétique et notions de lumière.
- **Expliquer les transferts thermiques et l'isolation** (4) : sens du transfert, conduction, convection, isolation et réduction des pertes thermiques.
- **Étudier les forces, le mouvement et la pression** (5) : pression, mouvement, poids, forces réciproques et situations mécaniques.

Le chapitre est hétérogène, mais les groupes de quatre et cinq questions sont cohérents avec les activités et les notions effectivement évaluées. La compétence « transferts thermiques » reste toutefois un groupe minimal à surveiller.

### 5. Corps humain et santé – 23 exercices

- **Expliquer la digestion, l'absorption et la nutrition** (8) : rôle digestif, digestion de l'amidon, absorption intestinale, nutriments, alimentation et expérience sur l'amylase.
- **Expliquer la respiration et la circulation sanguine** (8) : échanges gazeux, cœur, sang, trajet de l'air, oxygène et adaptations cardio-respiratoires à l'effort.
- **Relier les systèmes du corps et les comportements de santé** (7) : habitudes de santé, système nerveux, sommeil, prévention des infections, fonction rénale et mouvement du bras.

Le troisième groupe est transversal par nature. Il rassemble des exercices de fonctionnement et de régulation du corps qui ne disposent pas d'un volume suffisant pour des suivis autonomes plus fins.

## Chapitres conservés au niveau global

- **L'air, l'eau et le sol** (12) : les exercices alternent propriétés de l'air, pression, cycle de l'eau, eaux souterraines, perméabilité, érosion et constituants du sol. Des sous-groupes apparaîtraient trop petits ou déséquilibrés ; le suivi global est plus honnête.
- **Les êtres humains et l'environnement** (12) : pollution, biodiversité, habitat, déchets, ressources et exploitation durable. Les thèmes sont proches mais les tâches évaluent des raisonnements distincts, souvent documentaires et construits. Le nombre d'exercices ne permet pas une mesure stable par sous-domaine.
- **Histoire de la vie et des sciences** (12) : fossiles, chronologie, comparaison d'organismes, fiabilité des sources et évolution des modèles scientifiques. Les catégories possibles seraient trop peu représentées pour fournir des réussites robustes.

## Conséquences sur le moteur de réussite

- Les cinq chapitres retenus utilisent le moteur de suivi par compétence déjà utilisé en mathématiques et dans certains chapitres de français.
- Les réussites détaillées sont calculées sur les trois dernières tentatives non-examen qui évaluent effectivement la compétence concernée, avec pondération 1, 2 et 3.
- Les seuils configurables de 75 % ou 85 % et le minimum de deux ou trois tentatives restent ceux du chapitre ; aucune règle spécifique aux sciences n'est introduite.
- Un chapitre détaillé n'est confirmé que lorsque toutes ses compétences sont confirmées. Les badges globaux continuent donc à compter des chapitres, et non un mélange de compétences et de chapitres.
- Les examens blancs restent exclus du calcul des maîtrises.
- Les productions ou validations humaines restent soumises aux règles déjà présentes dans le chapitre ; aucune validation automatique supplémentaire n'est créée.

## Historique et traçabilité

Les questions des cinq chapitres activés reçoivent un identifiant de compétence stable. L'ancien identifiant de chapitre est conservé dans `competencySourceId` pour chaque question. Les tentatives antérieures ne sont pas redistribuées rétroactivement entre les nouvelles compétences : leur résultat global reste dans l'historique, mais il ne peut pas démontrer de manière fiable la maîtrise de chaque sous-compétence. Les nouvelles tentatives alimenteront les réussites détaillées.

Aucune donnée Supabase, aucun profil, aucune tentative et aucun badge acquis n'ont été supprimés par cette évolution.

## Contrôles effectués

- 8 chapitres et 152 exercices retrouvés dans la banque de sciences.
- 116 questions réparties dans 15 compétences sur cinq chapitres ; 36 questions restent dans trois chapitres suivis globalement.
- Aucun groupe activé ne contient moins de quatre questions.
- Toutes les questions des chapitres activés ont une et une seule compétence principale.
- Conservation de l'identifiant de compétence source.
- Vérification syntaxique JavaScript, parsing JSON de la banque et intégrité de l'archive effectués avant livraison.

## Limites

Cet audit évalue la cohérence du suivi des réussites, pas la validité scientifique exhaustive de chaque corrigé, ni la conformité réglementaire intégrale de chaque exercice. Les groupes de quatre questions (matière/transformation et énergie/transferts thermiques) sont les plus fragiles statistiquement et devront être réévalués si la banque est modifiée.
