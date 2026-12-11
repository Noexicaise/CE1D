# Plan de reprise du contenu pédagogique — V17.35.0

## Décision de pilotage

Les prochaines évolutions ne doivent pas être uniquement fonctionnelles. Le coach, le suivi des compétences, les révisions espacées et le tableau de bord constituent désormais une base fonctionnelle. Le chantier prioritaire devient l'amélioration de la qualité, de la variété et de l'alignement pédagogique des contenus.

Ordre retenu :
1. **Néerlandais :** traduire systématiquement en français les consignes pédagogiques des items qui sont actuellement rédigés en néerlandais, sans traduire les supports-cibles que l'élève doit comprendre ou produire en néerlandais.
2. **Français :** renforcer les tâches authentiques de lecture documentaire, d'écoute standardisée et de production écrite complète.
3. **Sciences :** poursuivre de manière ciblée, sans augmenter artificiellement le volume ; compléter les compétences ou formats dont l'audit de couverture démontrera le besoin.

## 1. Néerlandais — priorité immédiate

L'audit transversal V16.76.0 documente 226 questions dans dix chapitres. Il identifie 60 QCM des cinq premiers chapitres dont les consignes sont encore formulées en néerlandais et ne disposent pas toutes d'une traduction française au niveau de chaque item. L'ajout d'une note générale dans les introductions ne règle pas ce problème.

### Travail à effectuer
- Examiner individuellement les 60 questions concernées dans le code source.
- Distinguer la consigne de l'exercice du contenu linguistique à apprendre ou à comprendre.
- Ajouter une consigne française claire, courte et fidèle.
- Conserver en néerlandais les phrases, dialogues, documents, choix et productions qui constituent l'objet de l'apprentissage.
- Ne pas simplifier involontairement la tâche ni révéler la réponse dans la traduction.
- Vérifier les réponses attendues, variantes acceptées, accents, ordre des mots et négation.
- Contrôler le rendu mobile et l'absence de doublon de consigne.

### Contrôle qualité
- 60/60 consignes relues individuellement.
- Aucune consigne pédagogique laissée uniquement en néerlandais lorsqu'elle doit guider l'élève en français.
- Aucune traduction des supports-cibles qui doivent rester en néerlandais.
- Vérification par chapitre et par type de question.

### Suite de l'enrichissement
L'audit V16.76.0 indique 226 questions, dont seulement 9 de niveau 3 (environ 4 %). Après confrontation aux épreuves officielles récentes, enrichir progressivement les tâches de niveau supérieur : textes plus longs, inférences, sélection d'informations, rédaction autonome et interaction. Ne pas ajouter de difficulté artificielle sans appui dans les attendus officiels.

## 2. Français — deuxième priorité

Les audits V16.75.0 et V15.74.0 montrent une banque substantielle, mais signalent des besoins qualitatifs.

### Lecture
- Construire de vrais dossiers multi-documents : article, tableau, graphique, affiche, témoignage ou extrait réglementaire.
- Demander de repérer, comparer, croiser et reformuler des informations provenant de plusieurs sources.
- Exiger une justification par indices localisables.
- Distinguer explicitement récit de fiction et lecture sélective d'un dossier informatif.

### Écoute
- Remplacer progressivement les scripts lus par synthèse vocale variable par des enregistrements audio originaux et stables.
- Maîtriser voix, débit, pauses, durée et nombre d'écoutes.
- Masquer le script à l'élève pendant l'écoute évaluative.
- Prévoir une écoute globale puis une écoute ciblée lorsque la tâche le justifie.

### Production écrite
- Proposer des situations complètes : destinataire, intention, genre, contexte et éventuels documents sources.
- Structurer le travail en planification, brouillon, révision guidée et version finale.
- Distinguer contenu, organisation/cohérence, adaptation à la situation et correction de la langue selon le barème explicite.
- Accepter les formulations alternatives recevables ; ne pas corriger uniquement par comparaison lexicale avec un modèle.
- Maintenir une validation humaine pour la reconnaissance de maîtrise d'une production complexe.

### Langue et outils linguistiques
- Enrichir les tâches contextualisées de grammaire, conjugaison, orthographe et ponctuation.
- Vérifier la mobilisation autonome des règles dans un texte, pas seulement leur reconnaissance en QCM.
- Ne pas créer de sous-compétences de suivi trop fines tant que les échantillons d'items sont insuffisants.

## 3. Sciences — troisième priorité, ciblée

La banque comporte déjà 197 questions et 15 missions documentaires dans la version de travail précédente. Le générateur et le suivi adaptatif ont été enrichis récemment.

La prochaine intervention Sciences doit donc être précédée d'un audit de couverture des savoir-faire et des formats. Les ajouts ne seront réalisés que si une lacune précise est démontrée, en privilégiant :
- exploitation de tableaux et graphiques ;
- conception et interprétation de protocoles expérimentaux ;
- distinction variables / résultats / conclusion ;
- justification à partir de documents ;
- transfert d'une notion à une situation nouvelle.

Les correspondances entre items et compétences du référentiel doivent rester explicitement qualifiées d'indicatives lorsqu'elles ne sont pas officielles.

## 4. Règles communes de production

- Conserver toutes les questions existantes et leurs identifiants, sauf correction justifiée et documentée.
- Distinguer les contenus officiels reproduits/référencés des exercices originaux.
- Donner une correction expliquée, des indices utiles et une remédiation spécifique à l'erreur.
- Vérifier les barèmes des réponses construites et leur somme exacte.
- Ne pas déclarer une compétence maîtrisée sur une seule réussite ponctuelle.
- Ne pas présenter un audit statique comme un test navigateur ou une validation pédagogique externe.
- Mettre à jour README, CHANGELOG, VERSION, matrices et rapport d'audit à chaque livraison.

## 5. Séquence de livraison proposée

| Étape | Périmètre | Livrable attendu |
|---|---|---|
| A | Néerlandais : 60 consignes | Items annotés, matrice 60/60, audit linguistique |
| B | Néerlandais : niveaux et formats | Exercices ciblés après comparaison aux CE1D 2022–2026 |
| C | Français : lecture documentaire | Dossiers multi-documents originaux et barèmes |
| D | Français : écoute | Corpus audio stable, scripts et questions |
| E | Français : production écrite | Parcours complets de rédaction et rubriques |
| F | Sciences | Compléments ciblés après audit, sans gonfler la banque inutilement |

## Sources internes consultées

- `AUDIT_TRANSVERSAL_NEERLANDAIS_V16.76.0.md`
- `AUDIT_TRANSVERSAL_FRANCAIS_V16.75.0.md`
- `AUDIT_APPROFONDI_FRANCAIS_V15.74.0.md`

Ces audits sont des analyses statiques des versions qu'ils nomment. Ils ne certifient pas à eux seuls l'état exact de chaque élément dans la version courante V17.34.0 ; une vérification dans le code courant est requise avant chaque modification.
