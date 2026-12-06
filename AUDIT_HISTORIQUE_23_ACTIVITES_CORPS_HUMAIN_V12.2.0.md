# Audit du chapitre « Corps humain et santé » – V12.2.0

## Périmètre et méthode

Base applicative : **Cap CE1D V12.1.0** fournie par l’utilisateur. Audit direct des 23 activités, des sept sections théoriques, des métadonnées et de la matrice Socles V10.65.0. Contrôle historique complémentaire sur l’épreuve officielle CE1D Sciences 2024, dont le questionnaire comporte un dossier expérimental sur la digestion.

Cette livraison est documentaire : aucune question, réponse, explication, progression ou donnée Supabase n’est modifiée. Les constats distinguent les données de l’application, les attendus des Socles tels que repris dans la matrice fournie, et l’exemple historique vérifié en ligne.

## 1. Inventaire de la banque

- 23 activités : 15 QCM, 1 association, 1 mise en ordre, 1 QCM à réponses multiples, 2 réponses textuelles courtes, 2 réponses construites et 1 tableau.
- 15 QCM sont tous notés sur 1 point.
- Les activités non-QCM sont majoritairement notées de 1 à 3 points ; `corps-var05` vaut 3 points et `corps-var08` 2 points.
- Les niveaux encodés sont : 11 découverte, 9 application, 3 approfondissement.
- Les 23 activités ont des identifiants de taxonomie uniques.

## 2. Lecture de la théorie

Les sept sections couvrent : organisation fonctionnelle ; digestion et absorption ; respiration et circulation ; élimination et protection ; hygiène de vie ; relations organes-fonctions ; système locomoteur et commande des mouvements.

La progression théorique est assez cohérente : elle part des appareils, suit les trajets de substances et ajoute les relations entre systèmes. Elle couvre toutefois plus de notions que les exercices ne permettent d’évaluer.

## 3. Audit activité par activité

| Activité | Compétence réellement mobilisée | Diagnostic |
|---|---|---|
| `corps-q001` | Fonction générale du système digestif | Bonne entrée de chapitre, mais simple restitution. |
| `corps-q002` | Sens des échanges gazeux pulmonaires | Formulation désormais précise ; reste un rappel isolé, sans lecture de schéma alvéolaire ou de données. |
| `corps-q003` | Rôle de transport du sang | Connaissance fondamentale ; ne vérifie pas ce qui est transporté vers quels organes. |
| `corps-q004` | Habitudes de santé | Distracteurs très évidents ; mesure surtout la reconnaissance du bon comportement. |
| `corps-q005` | Fonction cardiaque | Rappel factuel, utile en prérequis. |
| `corps-q006` | Rôle des globules rouges | Préciser que l’hémoglobine fixe et transporte le dioxygène ; le QCM seul ne permet pas de suivre les échanges. |
| `corps-q007` | Début de digestion de l’amidon | Notion pertinente, mais ne couvre pas l’action des sucs digestifs ni l’effet de la mastication. |
| `corps-q008` | Coordination nerveuse | Le système nerveux est identifié, mais la chaîne stimulus–message nerveux–réponse n’est pas évaluée. |
| `corps-q009` | Rôle du sommeil | Connaissance de santé générale, avec distracteurs peu plausibles. |
| `corps-q010` | Prévention de la transmission microbienne | Pertinent en hygiène, mais ne vérifie pas la distinction entre microbes, infection et défenses de l’organisme. |
| `corps-q011` | Fonction rénale | Rappel utile ; ne demande pas d’expliquer filtration, urine ou élimination. |
| `corps-q012` | Glucides comme nutriments énergétiques | Correction antérieure pertinente ; éviter de laisser croire que tous les glucides ont la même vitesse de digestion. |
| `corps-q013` | Adaptation cardiaque à l’effort | Bonne relation fonctionnelle, mais réponse immédiatement reconnaissable. |
| `corps-q014` | Soutien et protection du squelette | Le rôle locomoteur est incomplet si l’élève n’explique pas le rôle des muscles et articulations. |
| `corps-q015` | Diversité des apports alimentaires | Redondance partielle avec `corps-q004` sur les habitudes favorables à la santé ; cible néanmoins les nutriments. |
| `corps-var01` | Association organe/fonction | Format adapté, mais vérifier que les associations ne réduisent pas les systèmes à un organe unique. |
| `corps-var02` | Trajet de l’air inspiré | Bonne tâche de séquençage ; ne constitue pas une investigation expérimentale C5. |
| `corps-var03` | Habitudes cardiovasculaires | Multi-sélection plus discriminante que les QCM simples, mais les raisons physiologiques ne sont pas demandées. |
| `corps-var04` | Dioxygène et respiration cellulaire | Réponse courte pertinente ; nécessite une distinction nette avec les échanges pulmonaires de `q002`. |
| `corps-var05` | Complémentarité digestion/circulation | Activité construite pertinente ; barème de 3 points cohérent avec les trois éléments attendus. Ne vérifie pas l’exploitation d’un document ou d’un protocole. |
| `corps-var06` | Variation du pouls avant/après effort | Tableau utile pour C8/C13 ; les données sont fournies, l’élève ne réalise pas la mesure. Le format doit expliciter les unités dans les en-têtes et distinguer valeur initiale, finale et variation. |
| `corps-var07` | Nom de l’ensemble des os | Très faible niveau cognitif ; redondance partielle avec `corps-q014` et le contenu du système locomoteur. |
| `corps-var08` | Lien entre effort et rythme respiratoire | Réponse construite pertinente ; pourrait exiger de relier besoins en dioxygène, production de CO₂ et ventilation. Barème de 2 points adapté si les formulations équivalentes sont acceptées. |

## 4. Confrontation aux Socles et à la matrice fournie

La matrice V10.65.0 rattache la majorité des activités au savoir 1.2 (fonctions des organes et appareils), et quelques-unes aux besoins nutritifs et énergétiques (1.1.3). Cette correspondance est globalement plausible, mais plusieurs compétences C sont indirectes :

- `corps-var02` est un séquençage de trajet anatomique, pas une conception de procédure expérimentale C5.
- `corps-var06` utilise des données fournies ; il ne certifie pas la mesure autonome, le choix de l’instrument ou la collecte (C6-C8).
- `corps-var05` et `corps-var08` mobilisent une explication causale et un réinvestissement, mais le niveau de transfert reste modéré car le contexte est familier et aucune donnée nouvelle n’est fournie.
- Aucun exercice ne demande de construire un schéma fonctionnel des relations entre appareils, malgré une théorie qui insiste sur leur complémentarité.

La taxonomie du chapitre est à clarifier : `domain` vaut `vivant` et `domainLabel` « Sciences du vivant », alors que son thème est « Corps humain et santé ». Le domaine parent peut rester `vivant` si la taxonomie globale le définit ainsi ; le thème précis existe déjà. En revanche, `theoryTypes` est vide malgré les sept sections de théorie. Il faut renseigner les types de théorie selon le vocabulaire contrôlé, sans inventer un nouveau domaine.

## 5. Confrontation à une épreuve historique vérifiée

Le questionnaire officiel CE1D Sciences 2024 comporte un dossier expérimental sur la digestion (item 11) :

- exploitation d’un texte historique décrivant une expérience de digestion ;
- extraction de phrases comme preuves ;
- identification du paramètre qui varie ;
- distinction entre paramètre variable et paramètres non cités/contrôlés ;
- comparaison de résultats obtenus avec de la viande mâchée et non mâchée ;
- interprétation de l’effet de la mastication sur la digestion.

La banque actuelle contient `corps-q007` sur le début de digestion de l’amidon et `corps-var05` sur la complémentarité digestion/circulation, mais aucune activité n’entraîne l’élève à exploiter un protocole, identifier les variables, citer une preuve textuelle et interpréter un résultat expérimental. C’est le principal écart avec l’exemple historique vérifié.

**Conséquence pédagogique :** le chapitre doit intégrer une activité de lecture d’un dossier expérimental de digestion, ou enrichir une activité existante, plutôt que multiplier les QCM de restitution. Cette activité devrait être construite à partir d’un nouveau contexte expérimental, sans reproduire le questionnaire officiel.

## 6. Lacunes de couverture et redondances

### Notions théoriques insuffisamment évaluées

1. **Absorption intestinale** : expliquée dans la théorie, mais aucune activité ne fait identifier le passage des nutriments à travers la paroi intestinale vers le sang dans un schéma ou un document.
2. **Élimination/excrétion** : le rein est évalué par un seul QCM ; le rôle de la peau et la formation de l’urine ne sont pas développés en tâche.
3. **Protection/immunité** : le système immunitaire est cité en théorie, mais aucun item n’évalue les défenses de l’organisme. `corps-q010` porte sur le lavage des mains, pas sur l’immunité.
4. **Locomotion** : la théorie explique os, articulations, muscles, contraction et muscles antagonistes ; les exercices évaluent essentiellement le squelette. C’est un déséquilibre net.
5. **Coordination nerveuse** : un QCM demande le nom du système, sans situation de commande motrice ou de réponse à un stimulus.

### Redondances

- `corps-q004`, `corps-q009`, `corps-q010` et `corps-q015` sont quatre QCM de santé/hygiène assez généraux, aux distracteurs souvent évidents.
- `corps-q014` et `corps-var07` évaluent tous deux le squelette à un niveau de rappel.
- `corps-q002` et `corps-var04` portent sur le dioxygène, mais peuvent être complémentaires si l’un traite les échanges pulmonaires et l’autre son utilisation par les cellules ; la distinction doit être explicitée dans le cours et les consignes.

## 7. Barèmes et progression

- Les QCM à 1 point sont adaptés aux rappels mais ne devraient pas représenter l’essentiel du score de maîtrise du chapitre.
- `corps-var05` : 3 points pour digestion/absorption, transport sanguin et distribution ; barème clair et aligné sur la réponse attendue.
- `corps-var08` : 2 points pour besoin accru en dioxygène et élimination du CO₂/augmentation de la ventilation ; accepter les formulations scientifiques équivalentes.
- `corps-var06` : le calcul 108 − 72 = 36 est simple et pertinent ; veiller à afficher « battements par minute » et à ne pas confondre différence absolue et fréquence finale.
- Les réponses ouvertes ne sont pas automatiquement corrigées : les grilles doivent être présentées comme autoévaluation ou correction guidée.
- Le niveau de difficulté est sous-déclaré pour certains QCM de santé aux distracteurs absurdes ; 15 activités sur 23 sont classées `very-high`, tandis que 8 sont `medium`. Cette hiérarchie est trop uniforme et ne reflète pas toujours leur valeur certificative.

## 8. Plan de consolidation recommandé

1. **Priorité 1 – digestion expérimentale :** créer une activité multi-étapes fondée sur un dossier inédit : document, question, variable modifiée, paramètres contrôlés, données, preuve, interprétation et conclusion prudente.
2. **Priorité 2 – locomotion :** transformer `corps-var07` ou compléter une activité existante pour faire relier os, articulation, muscle et mouvement, idéalement avec un schéma annotable.
3. **Priorité 3 – absorption et circulation :** enrichir `corps-var05` par un schéma de trajet des nutriments de l’intestin vers les cellules.
4. **Priorité 4 – excrétion et protection :** vérifier le périmètre exact des savoirs ; si retenu, construire une tâche sur un document relatif au rôle des reins ou de la peau.
5. **Priorité 5 – hiérarchie des priorités :** réduire le classement uniforme `very-high` en différenciant rappel, application et tâche intégrée, après validation du référentiel.

Ne pas ajouter mécaniquement des activités : privilégier la transformation d’une activité redondante ou le développement d’une activité construite existante.

## 9. Décision de l’audit

Le chapitre est une bonne base de mémorisation des fonctions des organes, mais il est moins abouti pour l’analyse de documents, l’investigation et les relations fonctionnelles complexes. L’épreuve 2024 fournit un exemple précis de tâche expérimentale sur la digestion qui n’est pas représenté dans la banque actuelle.

**Décision :** audit terminé, chapitre non clôturé pédagogiquement. Les prochaines modifications doivent cibler d’abord la digestion expérimentale et la locomotion, sans augmenter artificiellement les 23 activités.

## 10. Intégrité de la livraison

- 23 activités et identifiants conservés.
- Aucun énoncé, corrigé, réponse, barème ou champ de progression modifié.
- Autres chapitres Sciences et autres matières inchangés.
- Aucune migration ni modification Supabase.
- Version documentaire V12.2.0.
- Contrôles statiques JavaScript, manifeste JSON et archive ZIP réalisés ; aucun test navigateur réel n’est revendiqué.
