# Audit transversal des apprentissages et des contenus théoriques — V16.0.0

## Objet et périmètre

Audit statique des quatre matières de Cap-CE1D 2027, à partir de la version V15.99.0. Le périmètre couvre les cours, leurs sections, les objectifs, les compétences annoncées, les exemples guidés, les erreurs fréquentes, les méthodes, les vérifications de compréhension, les banques de questions et les métadonnées de progression.

**Résultat global :** 35 chapitres, 865 questions, 194 sections de leçon et environ 21 994 mots de théorie et de guidage pédagogique. Les 35 chapitres comportent les cinq éléments de guidage examinés : introduction, exemple, erreur fréquente, méthode et vérification de compréhension.

## 1. Vue quantitative par matière

| Matière | Chapitres | Questions | Sections de leçon | Mots de théorie et guidage | Sections sans taxonomie |
|---|---:|---:|---:|---:|---:|
| Français | 8 | 202 | 45 | 5 665 | 2 |
| Mathématiques | 9 | 285 | 46 | 5 789 | 0 |
| Sciences | 8 | 152 | 53 | 7 188 | 9 |
| Néerlandais | 10 | 226 | 50 | 4 535 | 10 |
| **Total** | **35** | **865** | **194** | **23 177** | **21** |

## 2. État de la théorie et du guidage

- Les 35 chapitres disposent d’un objectif, d’une description des compétences et d’une durée indicative.
- Les 35 chapitres ont un texte d’introduction (`lessonLead`), un exemple (`lessonExample`), une erreur fréquente (`lessonMistake`), une méthode (`lessonMethod`) et une question de vérification (`lessonCheck`).
- Chaque chapitre comporte entre 5 et 9 sections de leçon. Les contenus totalisent environ 21 994 mots en comptant les explications, les sections, les exemples, les méthodes et les erreurs fréquentes.
- Les volumes varient : les chapitres de sciences sont les plus développés dans l’ensemble ; plusieurs chapitres de néerlandais sont plus courts. Un nombre de mots ne mesure toutefois ni la clarté, ni la justesse, ni l’adéquation au niveau CE1D.
- Aucun chapitre n’a été automatiquement enrichi ou raccourci sur la seule base de sa longueur.

## 3. Constat majeur : la progression pédagogique n’est pas encore réellement démontrée

Les cinq étapes configurées dans la taxonomie sont Découvrir (`discover`), Comprendre (`understand`), S’entraîner (`practice`), Vérifier (`assess`) et Transférer (`transfer`). Elles sont annoncées au niveau des chapitres, mais les 865 questions portent toutes `learningStage: practice`. Cela décrit correctement leur usage actuel en banque d’exercices ; cela ne prouve pas qu’une progression distincte et complète existe dans l’expérience élève.

Les sections théoriques n’ont pas non plus une classification pédagogique homogène :
- Français : 45 sections, 2 sans objet `taxonomy`; aucune section ne porte `learningStage`.
- Mathématiques : 46 sections, toutes avec taxonomie de contenu, mais aucune ne porte `learningStage`.
- Sciences : 53 sections, 9 sans taxonomie ; une seule section porte `learningStage`.
- Néerlandais : 50 sections, 10 sans taxonomie ; 40 portent `learningStage: understand` et 10 n’ont pas de taxonomie.

**Décision :** ne pas attribuer artificiellement `discover`, `assess` ou `transfer` aux questions existantes. Une classification fondée uniquement sur la difficulté, le format QCM/réponse construite ou le titre de la section serait trompeuse. Il faut distinguer le rôle de la leçon, celui de l’activité formative, celui de l’entraînement et celui de l’évaluation autonome.

## 4. Analyse par matière

### Français

- 8 chapitres  202 questions  45 sections de leçon et 5 665 mots de théorie/guidage.
- Les huit banques sont désormais auditées individuellement. Les leçons comportent des exemples, des erreurs fréquentes, des méthodes et une vérification finale. Le principal besoin est d’améliorer la granularité des compétences de grammaire et d’orthographe et de relier chaque notion à des exercices ciblés.
- Vigilance : les sections de lecture utilisent par endroits un domaine taxonomique générique `grammaire`, et deux sections n’ont pas de taxonomie. À harmoniser dans un chantier dédié, sans toucher aux identifiants de compétences utilisés par les résultats.

### Mathématiques

- 9 chapitres  285 questions  46 sections de leçon et 5 789 mots de théorie/guidage.
- Les neuf chapitres disposent d’un guidage théorique structuré et d’exemples. Les ateliers dédiés (algèbre, constructions, fractions, mesures, probabilités, statistiques, solides) complètent les leçons.
- Les parcours affichent les cinq étapes, mais les questions restent toutes au stade `practice`. Il faut auditer l’enchaînement réel théorie → exemple guidé → entraînement progressif → vérification sans aide → transfert dans une situation nouvelle.
- Conserver la vigilance déjà formulée sur l’autorisation de la calculatrice dans les tâches où elle est nécessaire : la consigne doit le préciser explicitement.

### Sciences

- 8 chapitres  152 questions  53 sections de leçon et 7 188 mots de théorie/guidage.
- Les huit chapitres couvrent démarche scientifique, vivant, matière, énergie, corps humain, air/eau/sol, environnement et histoire des sciences. Les contenus sont denses et plusieurs chapitres possèdent 6 à 9 sections.
- Certaines sections récemment enrichies ne possèdent pas de métadonnées taxonomiques. L’audit doit aussi contrôler que chaque explication scientifique distingue observation, hypothèse, modèle et conclusion, et que les schémas/expériences sont accompagnés d’une interprétation exploitable.
- Vérifier l’équilibre entre mémorisation des notions et démarche expérimentale : observer, formuler une hypothèse, identifier les variables, proposer un protocole, interpréter les résultats et communiquer une conclusion.

### Néerlandais

- 10 chapitres  226 questions  50 sections de leçon et 4 535 mots de théorie/guidage.
- Les dix chapitres couvrent ressources linguistiques, lecture, écoute, écriture, expression orale et interaction. Les cours contiennent des exemples en néerlandais accompagnés d’explications en français.
- Le principal point de vigilance est la preuve de compétence orale : des réponses saisies ou des jeux de rôle écrits préparent l’expression et l’interaction, mais ne permettent pas d’évaluer la prononciation, la fluidité, la prise de tour ou l’adaptation à un interlocuteur réel.
- Les sections sont plus courtes que dans plusieurs autres matières ; cela n’est pas automatiquement un défaut, mais impose de vérifier que chaque notion est illustrée, réutilisée et reliée à une situation de communication de niveau attendu.

## 5. Contrôle de l’architecture d’apprentissage

Le parcours devrait rendre visibles et distinctes les étapes suivantes :
1. **Découvrir :** situation de départ, observation, question-problème ou exemple qui fait émerger la notion.
2. **Comprendre :** explication accessible, vocabulaire précis, règle/propriété, représentation ou schéma, exemple entièrement résolu.
3. **S’entraîner :** exercices gradués avec indices, rétroaction explicative et remédiation ciblée.
4. **Vérifier :** courte évaluation autonome, sans indice ni affichage prématuré du corrigé, avec bilan par compétence.
5. **Transférer :** tâche nouvelle qui exige de sélectionner ou d’adapter une stratégie, avec justification ; le contexte doit réellement différer des exemples travaillés.

Le code actuel présente des boutons et libellés de parcours, mais cet audit statique ne démontre pas à lui seul que chaque étape possède son activité propre, ses règles d’aide, ses conditions de validation et son suivi. Une vérification fonctionnelle dans le navigateur reste indispensable avant d’affirmer que le parcours complet est opérationnel.

## 6. Chantiers recommandés et ordre de priorité

| Priorité | Chantier | Résultat attendu |
|---|---|---|
| 1 | Revue de justesse et de clarté des 35 cours | Définitions, règles, exemples et schémas exacts, compréhensibles et adaptés au CE1D |
| 2 | Progression réelle en cinq étapes | Activités distinctes et conditions de passage observables, sans reclassement artificiel des questions |
| 3 | Correspondance théorie ↔ compétences ↔ exercices | Chaque objectif de cours renvoie à des exercices et remédiations ciblés |
| 4 | Granularité des compétences | Statistiques et réussites identifient la notion précise, sans casser les historiques |
| 5 | Oral en néerlandais | Modalité d’enregistrement ou observation humaine, avec grille adaptée |
| 6 | Contrôle des supports visuels et expérimentaux | Schémas lisibles, légendés, scientifiquement corrects et utiles au raisonnement |

## 7. Limites de l’audit

- Il s’agit d’un audit statique de structure et de couverture, complété par une revue transversale des objectifs et des formats. Il ne constitue pas une relecture scientifique indépendante ligne par ligne par des enseignants spécialistes.
- Les nombres de mots ne constituent pas une mesure de qualité pédagogique.
- Aucun test navigateur réel, aucune passation élève chronométrée, aucun enregistrement oral, aucun appel en direct au modèle OpenAI et aucune intégration Supabase/RLS n’ont été réalisés.
- Les correspondances avec les référentiels doivent être validées en fonction du référentiel effectivement applicable à la cohorte CE1D 2027 ; les anciens sujets 2022–2026 restent pondérés de façon dégressive, 2026 étant la référence prioritaire.
- Aucune modification des profils, des progressions sauvegardées, des seuils de réussite, des barèmes, des examens ou de Supabase/RLS n’a été réalisée dans cette version.

## 8. Fichiers associés

- `MATRICE_AUDIT_THEORIE_APPRENTISSAGE_V16.0.0.csv` : inventaire des 35 chapitres et de leurs éléments de guidage.
- `scripts/audit-theory-learning-v16.0.0.py` : contrôles reproductibles de couverture et de cohérence structurelle.
- `AUDIT_TRANSVERSAL_THEORIE_APPRENTISSAGE_V16.0.0.md` : présent rapport.
