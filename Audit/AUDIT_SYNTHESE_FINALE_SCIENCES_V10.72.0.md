# Synthèse finale de l’audit pédagogique — Sciences | V10.72.0

Date : 6 décembre 2026  
Base applicative inspectée : `index.html` de la V10.71.0.  
Périmètre : banque Sciences complète, huit chapitres, 151 activités. Cette synthèse rassemble les audits individuels V10.69.0 (C1-C8), V10.70.0 (C9-C11) et V10.71.0 (C12-C17), et vérifie l’inventaire directement dans le code.

## 1. Résultat de l’inventaire — chiffre faisant foi

L’extraction du bloc `DATA.sci.chapters[].questions` de `index.html` donne :

| Chapitre | Activités |
|---|---:|
| Démarche scientifique | 23 |
| Le vivant et les besoins des êtres vivants | 23 |
| Matière, mélanges et transformations | 23 |
| Énergie, chaleur et électricité | 23 |
| Corps humain et santé | 23 |
| L’air, l’eau et le sol | 12 |
| Les êtres humains et l’environnement | 12 |
| Histoire de la vie et des sciences | 12 |
| **Total** | **151** |

Contrôles effectués : 151 objets-question, 151 identifiants de taxonomie présents et uniques. Répartition des formats encodés : 75 QCM (`choice`), 21 réponses rédigées avec barème (`written`), 18 réponses construites (`text`), 14 associations (`matching`), 12 choix multiples (`multi`), 6 mises en ordre (`ordering`) et 5 tableaux (`table`). Deux questions portent un champ `visual` SVG : `energie-var08` et `air-eau-sol-var04`.

### Correction d’une incohérence documentaire

Le rapport V10.70.0 mentionnait 163 activités. Ce chiffre n’est pas confirmé par le code de la V10.71.0 : l’inventaire des huit banques totalise 151. La matrice V10.65.0 indiquait elle aussi 151. Pour cette synthèse, le décompte direct du code prévaut. L’écart de 12 n’est pas interprété comme 12 activités supplémentaires ou dynamiques : aucune source additionnelle n’est nécessaire pour expliquer l’inventaire de 151 dans le code contrôlé. La mention 163 doit être considérée comme une erreur du rapport précédent.

## 2. Diagnostic consolidé des 17 compétences

Les niveaux ci-dessous sont des appréciations éditoriales de ce que les tâches de l’application permettent d’observer. Ils ne constituent ni une certification officielle des Socles, ni une preuve de maîtrise individuelle de l’élève.

| Compétence | Diagnostic consolidé | Justification synthétique | Priorité de consolidation |
|---|---|---|---|
| C1 — Faire émerger une question | Absente explicitement | Aucune tâche ouverte identifiée ne demande de formuler une question scientifique à partir d’une observation. | Haute |
| C2 — Rechercher des indices/facteurs | Très partielle | Facteurs généralement déjà décrits et à identifier ; peu de recherche autonome. | Moyenne |
| C3 — Agencer des indices et formuler une hypothèse | Partielle | Reconnaissance d’hypothèses fréquente ; une proposition de protocole existe (`demarche-var02`). | Moyenne |
| C4 — Distinguer faits, hypothèses et jugements | Partielle | Quelques tâches pertinentes (`demarche-q015`, `demarche-var07`, histoire), mais peu de dossiers contradictoires. | Moyenne |
| C5 — Concevoir une procédure/dispositif | Partielle | Quelques propositions de procédures ; pas de réalisation pratique observable dans l’application. | Haute |
| C6 — Recueillir des informations | Partielle à faible | Données et observations sont surtout fournies dans les consignes ; collecte directe peu évaluée. | Haute |
| C7 — Choisir et utiliser un instrument | Très partielle | Association ponctuelle grandeur/instrument ; manipulation réelle non attestable par l’application. | Moyenne |
| C8 — Exprimer une mesure et comparer à une estimation | Partielle | Calculs de variations et unités présents ; estimation, encadrement et mesure autonome peu travaillés. | Moyenne |
| C9 — Exploiter un écrit scientifique | Insuffisante | Pas de texte-source scientifique distinct à exploiter dans les questions contrôlées. | Haute |
| C10 — Exploiter tableaux et graphiques | Partielle, biaisée | Tableaux à compléter et données textuelles ; pas de série robuste de graphiques déjà construits à lire. | Haute |
| C11 — Exploiter schémas, croquis, photos, audiovisuel | Insuffisante | Deux SVG seulement ; l’un est un appui limité, l’autre (forces) est réellement exploité. Pas de photo ou audiovisuel repéré. | Haute |
| C12 — Comparer, trier, classer | Partielle | Classements présents, souvent guidés par les catégories ; choix autonome des critères peu évalué. | Moyenne |
| C13 — Mettre en évidence des relations entre variables | Partielle, relativement présente | Relations qualitatives nombreuses, mais analyse de séries de données et contrôle des variables limités. | Moyenne |
| C14 — Organiser et communiquer des informations | Partielle | Tableaux à compléter présents ; construction autonome de graphiques et compte rendu structuré peu évalués. | Haute |
| C15 — Valider les résultats | Partielle à faible | Principes de validation reconnus ; confrontation effective d’hypothèses à des résultats diversifiés rare. | Haute |
| C16 — Construire un concept ou une loi | Faible / insuffisamment démontrée | Les notions sont surtout reconnues ou appliquées ; généralisation à partir d’exemples et contre-exemples peu demandée. | Haute |
| C17 — Réinvestir dans d’autres situations | Présente mais inégale | Plusieurs contextes sont proposés ; la nouveauté réelle et le transfert autonome ne sont pas toujours établis. | Moyenne |

## 3. Forces à préserver

1. **Socle de connaissances assez étendu.** Les huit chapitres couvrent les grands domaines présents dans la banque : démarche scientifique, vivant, matière, énergie, corps humain, air/eau/sol, environnement et histoire des sciences.
2. **Diversité supérieure au seul QCM.** La banque comprend des réponses rédigées, des réponses construites, des associations, des classements/mises en ordre et des tableaux. Il faut préserver cette diversité et ne pas la réduire lors d’une refonte.
3. **Plusieurs activités à potentiel multi-compétences.** `demarche-var02` (protocole), `demarche-var07` (prudence causale), `air-eau-sol-var06` (données de filtration), `corps-var06` (mesures de pouls), `matiere-var05`/`var08` (procédures de séparation), `histoire-var05`/`var11` (hypothèses et preuves) constituent des bases à enrichir plutôt qu’à remplacer automatiquement.
4. **Supports SVG existants à conserver.** `energie-var08` est le support visuel le plus probant. `air-eau-sol-var04` peut être amélioré pour demander une véritable lecture du schéma, au-delà de l’ordre des étapes.
5. **Quelques réponses ouvertes utiles.** Elles permettent d’observer un raisonnement que le QCM ne révèle pas, à condition que le barème accepte les formulations équivalentes et explicite les critères.

## 4. Plan de consolidation hiérarchisé

### Lot A — Construire une investigation complète (priorité très haute)

**Objectif :** passer de la reconnaissance des étapes à une investigation que l’élève doit réellement concevoir et interpréter.

- Transformer `demarche-var02` en activité guidée en plusieurs étapes : observation initiale, formulation d’une question, hypothèse, variable testée, variables contrôlées, protocole, résultats simulés, conclusion.
- Ajouter une variante où l’élève doit repérer une variable oubliée ou un biais dans un protocole et proposer une correction.
- Ajouter une question d’ouverture à partir d’un phénomène concret afin d’évaluer C1.
- Prévoir des données de résultats cohérentes avec le protocole ; l’élève confronte la prédiction aux observations et nuance sa conclusion.
- Ne pas présenter une expérience simulée dans l’application comme une manipulation réelle en laboratoire.

**Compétences principalement renforcées :** C1 à C6, C13 et C15.

### Lot B — Apprendre à exploiter de vrais documents scientifiques (priorité très haute)

**Objectif :** donner à l’élève des documents qui constituent réellement la source des réponses.

- Créer un court texte scientifique informatif avec titre, sous-titres et données à repérer/reformuler (C9).
- Fournir un tableau de résultats déjà construit et demander lecture des titres, unités, valeurs, comparaisons et tendances (C10).
- Fournir un graphique avec axes, échelle, unités et légende ; demander extraction de valeurs, description de l’évolution et interprétation prudente (C10).
- Ajouter un schéma scientifique avec légendes et relations à expliquer, puis une photographie/croquis comparatif pertinent (C11).
- Éviter les pseudo-supports : une consigne qui cite des nombres n’est pas un tableau source ; un exercice de classement n’est pas une lecture de frise si aucune frise n’est affichée.

**Compétences principalement renforcées :** C9, C10, C11, C13, C14 et C15.

### Lot C — Organiser, représenter et communiquer (priorité haute)

**Objectif :** évaluer une chaîne de traitement de données complète.

- À partir d’un petit jeu de mesures, faire compléter un tableau avec titres et unités.
- Demander de choisir entre diagramme en bâtons et graphique d’évolution, avec justification du choix.
- Faire construire ou compléter la représentation, avec titre, axes, échelle et légende.
- Demander deux ou trois phrases qui décrivent les résultats sans dépasser ce que les données autorisent.
- Prévoir un barème séparant exactitude, organisation, représentation et interprétation.

**Compétences principalement renforcées :** C8, C10, C13, C14 et C15.

### Lot D — Construire des concepts et justifier des classements (priorité haute)

**Objectif :** faire émerger une règle à partir d’exemples plutôt que demander seulement de reconnaître une définition.

- Choisir un concept réellement présent dans les savoirs travaillés ; présenter plusieurs exemples et contre-exemples.
- Demander à l’élève de proposer des critères communs, de classer les cas et de formuler une règle.
- Tester cette règle sur un cas inédit et demander de corriger la généralisation si nécessaire.
- Pour C12, distinguer le choix du critère, la justesse du classement et la justification des cas limites.

**Compétences principalement renforcées :** C12, C16 et C17.

### Lot E — Consolider le transfert (priorité moyenne)

- Choisir une situation nouvelle par grand domaine, sans simplement changer les noms ou les nombres d’un exercice existant.
- Donner des données ou un document inédit et demander à l’élève de sélectionner les connaissances utiles.
- Exiger une justification du choix de la notion et un raisonnement adapté au contexte.
- Contrôler que le contexte n’introduit pas de connaissances hors programme.

**Compétences principalement renforcées :** C3, C4, C13, C15 et C17.

## 5. Activités existantes : décisions éditoriales

| Décision | Activités / familles | Action recommandée |
|---|---|---|
| Conserver comme entraînement de connaissances | La majorité des QCM de notions dans les chapitres vivant, matière, énergie, corps, air/eau/sol et environnement | Garder comme rappels et vérifications rapides ; ne pas leur attribuer seuls une compétence complexe. |
| Conserver et enrichir | `demarche-var02`, `demarche-var07`, `air-eau-sol-var06`, `corps-var06`, `matiere-var05`, `matiere-var08`, `histoire-var05`, `histoire-var11` | Ajouter une étape d’analyse, de justification ou de transfert, sans casser les identifiants historiques si l’activité est transformée. |
| Corriger le support / l’intitulé | `histoire-var07`, `demarche-q013`, `air-eau-sol-var04` | Aligner ce que la consigne annonce avec le support réellement affiché et la tâche demandée. |
| Ajouter de vrais supports | C9-C11 | Créer des textes, tableaux, graphiques, schémas et photos qui sont indispensables à la réponse. |
| Ne pas supprimer à ce stade | QCM proches ou redondants | La répétition peut avoir une valeur d’apprentissage ; vérifier l’utilité et le niveau avant toute suppression. |

## 6. Ordre de travail recommandé

1. **Démarche scientifique :** transformer une activité existante en investigation complète, puis ajouter une tâche ouverte de formulation de question.
2. **Lecture de documents :** créer un mini-dossier scientifique combinant un texte, un tableau, un graphique et un schéma, avec des questions graduées.
3. **Analyse et communication de données :** bâtir une activité de bout en bout avec tableau, graphique et conclusion.
4. **Construction de concepts :** créer une activité exemples/contre-exemples avec généralisation et vérification.
5. **Transfert :** ajouter des situations nouvelles dans les chapitres disciplinaires, après validation des savoirs réellement enseignés.

Ce séquencement permet de renforcer plusieurs compétences par activité sans multiplier inutilement les questions.

## 7. Ce qui ne doit pas être fait

- Ne pas augmenter mécaniquement le nombre de questions.
- Ne pas transformer tous les QCM en réponses longues : les QCM gardent leur utilité pour la mémorisation et les automatismes.
- Ne pas attribuer C1-C17 à une question sur la seule base de mots-clés dans sa métadonnée.
- Ne pas confondre une donnée fournie dans un énoncé avec une mesure recueillie, ni une consigne avec un écrit scientifique support.
- Ne pas confondre un tableau à compléter avec la lecture d’un tableau de résultats déjà construit.
- Ne pas revendiquer une manipulation expérimentale ou instrumentale que l’application ne fait pas réellement réaliser.
- Ne pas supprimer des activités proches avant d’avoir vérifié leur niveau, leur fonction dans la répétition et leurs historiques de progression.

## 8. Limites et validation requise

- Les diagnostics sont des analyses éditoriales des activités présentes dans l’application, fondées sur les audits individuels. Ils doivent être confrontés aux attendus officiels applicables à la cohorte CE1D concernée et validés par un enseignant.
- L’application peut entraîner le raisonnement sur un protocole, mais ne remplace pas la manipulation, l’observation en laboratoire, l’usage réel d’instruments ni la communication orale en classe.
- Le niveau de transfert dépend des contenus réellement vus en classe ; il ne peut pas être certifié sans connaître cette progression.
- Cette version est documentaire : aucune question, réponse, explication, priorité, progression, compte élève ou donnée Supabase n’est modifié.

## 9. Décision de fin d’audit

La banque Sciences ne nécessite pas une reconstruction complète. Elle nécessite une **consolidation ciblée** : préserver les exercices de connaissances utiles, enrichir quelques activités à fort potentiel et créer un petit nombre de tâches intégrées qui couvrent réellement C1, C5-C6, C9-C11, C14-C16.

La priorité n’est donc pas « ajouter beaucoup d’exercices », mais **faire en sorte que chaque compétence complexe soit réellement mobilisée, observable et corrigée selon un barème clair**.
