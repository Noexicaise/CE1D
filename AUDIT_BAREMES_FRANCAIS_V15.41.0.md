# Audit des barèmes de français — V15.41.0

## Périmètre et méthode

Audit du contenu réel de la banque française de Cap-CE1D 2027 :
- **24 questions à réponse construite**, réparties dans 8 chapitres ;
- **106 critères de correction**, pour un total de **153 points** dans les rubriques ;
- **35 exercices** du chapitre « Comprendre un récit et un dossier documentaire », relus au niveau de leur consigne, de leur type et de leur réponse attendue.

La revue a porté sur l'alignement consigne–réponse de référence–critères, la précision des critères, les risques de double pénalisation, la distinction entre contenu et correction linguistique, la possibilité de réponses alternatives et les contraintes de longueur.

## Résultats

### 1. Questions à réponse construite

| Chapitre | Questions | Critères | Points |
|---|---:|---:|---:|
| Comprendre un récit et un dossier documentaire | 1 | 4 | 4 |
| Grammaire, classes et fonctions | 1 | 3 | 3 |
| Conjugaison, accords et système des temps | 1 | 4 | 4 |
| Orthographe grammaticale, lexicale et ponctuation | 1 | 5 | 5 |
| Produire un texte : raconter, informer et argumenter | 14 | 71 | 118 |
| Compréhension à l’écoute | 3 | 10 | 10 |
| Organisation et cohérence des textes | 2 | 6 | 6 |
| Vocabulaire, lexique et intention des textes | 1 | 3 | 3 |
| **Total** | **24** | **106** | **153** |

Les sommes des points des critères correspondent aux points annoncés pour chacune des 24 questions. Les critères sont présents et non vides. Les tâches de lecture, grammaire, orthographe, écoute, cohérence et vocabulaire ont été contrôlées dans leur contexte.

### 2. Points de vigilance pédagogiques

**Respect de la longueur : 3 productions à examiner.** Les consignes imposent une longueur indicative ou chiffrée, mais le barème ne la nomme pas explicitement. Les questions concernées sont :
- `fr-redaction-q021` — la consigne demande explicitement un nombre de mots ; aucun critère n'évalue directement cette contrainte.
- `fr-redaction-q022` — la consigne demande explicitement un nombre de mots ; aucun critère n'évalue directement cette contrainte.
- `fr-redaction-q029` — la consigne demande explicitement un nombre de mots ; aucun critère n'évalue directement cette contrainte.

Il ne faut pas ajouter mécaniquement une pénalité : il reste à décider si la longueur est un indicateur de respect de la consigne, un élément de la qualité globale, ou une simple indication. Une pénalité autonome risquerait de compter deux fois une faiblesse déjà reflétée dans le développement ou l'organisation.

**Contenu vs langue.** Plusieurs barèmes de production distinguent les idées, l'organisation et la langue. C'est une base utile pour éviter de sanctionner une même faiblesse dans plusieurs critères. Les formulations globales telles que « langue correcte » ou « cohérence et correction de la langue » restent toutefois moins discriminantes que des critères séparant syntaxe, ponctuation, vocabulaire et orthographe. Elles sont signalées comme pistes d'amélioration, sans réécriture automatique.

**Risque de double pénalisation.** Les critères portant sur la cohérence, l'organisation, les connecteurs et la syntaxe peuvent se recouper dans certaines productions. Le correcteur IA doit attribuer chaque défaut au critère le plus directement concerné et ne pas retirer plusieurs fois des points pour une seule erreur. Le corpus de critères ne suffit pas à définir toutes les frontières de notation : une validation humaine demeure nécessaire.

**Réponses alternatives.** Les réponses ouvertes de lecture et de production doivent accepter toute formulation qui exprime le sens attendu et s'appuie sur le texte. Les exemples de réponses ne doivent pas devenir des formulations obligatoires. Pour les questions d'inférence, une interprétation différente doit pouvoir être acceptée si les indices cités la soutiennent réellement.

### 3. Compréhension de lecture : 35 exercices

- 35 exercices dans le chapitre ciblé.
- Types recensés : {", ".join(f"{k} : {v}" for k,v in reading_types.items())}.
- Le chapitre comporte une question rédigée avec barème, six questions de type choix explicite, une question texte et des exercices à choix implicite.
- La question rédigée sur l'attitude de Mila comporte quatre critères distincts : interprétation, deux indices, puis lien entre indices et interprétation. Cette décomposition est cohérente avec la consigne et limite la confusion entre réponse et justification.
- Les exercices abordent les informations explicites, les inférences, le point de vue, les connecteurs, le résumé, les documents croisés et la prudence face aux sources.

La présente passe est un audit de structure et d'alignement des 35 exercices. Elle ne remplace pas une validation exhaustive de chaque distracteur par un enseignant ni une confrontation ligne à ligne avec les épreuves officielles 2022–2026.

## Décisions de cette version

- Aucun point, réponse de référence ou critère n'a été modifié automatiquement : les réserves identifiées nécessitent un arbitrage pédagogique, en particulier sur la pondération de la longueur.
- Ajout d'une matrice détaillée de 106 critères pour permettre une validation humaine ciblée.
- Aucun appel à l'API OpenAI, aucune requête Supabase et aucun test de correction IA en direct.

## Limites des vérifications

Les contrôles réalisés sont des vérifications statiques de la banque et des scripts. Ils ne constituent pas un test navigateur, un test E2E, ni une validation en conditions réelles du modèle de correction.
