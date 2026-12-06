# Audit transversal des compétences et de la maîtrise — V15.48.0

## Référentiel et périmètre
L’épreuve externe CE1D porte sur quatre disciplines et vise la maîtrise des compétences décrites dans les Socles de compétences. Les consignes, modalités de passation et critères de correction sont communs. Cette base officielle justifie un contrôle transversal des quatre matières, mais ne valide pas à elle seule la taxonomie interne de l’application.

## Inventaire de la banque
- **Français** : 199 questions.
- **Mathématiques** : 281 questions.
- **Sciences** : 152 questions.
- **Néerlandais** : 226 questions.
- **Total** : 858 questions, 35 chapitres.

## Constat sur la granularité
- Aucun groupe de compétence ne contient une seule question dans la banque de chaque matière.
- Les compétences internes restent des regroupements de travail de l’application : leur absence de singleton ne démontre ni leur couverture complète du référentiel officiel ni une variété cognitive suffisante.
- Deux compétences mathématiques ne disposent que de deux questions chacune (`math_grandeurs_echelles` et `math_grandeurs_agrandissements`) : elles sont donc particulièrement sensibles à une réussite fondée sur un petit échantillon.
- Les types d’exercices sont variés dans les quatre matières, mais leur répartition n’est pas directement comparable : un type technique (`choice`, `written`, `construction`, etc.) ne décrit pas à lui seul la compétence cognitive évaluée.
- Le contrôle des répétitions porte sur l’identité textuelle exacte du prompt dans une même compétence ; il ne prétend pas détecter toutes les variantes sémantiques ou les exercices de même raisonnement.

## Correction appliquée
Avant cette version, la moyenne de maîtrise portait sur les trois tentatives les plus récentes, tandis que le critère de deux questions distinctes portait sur toute l’histoire des tentatives. La diversité pouvait donc être acquise dans le passé puis rester valide même si les tentatives récentes ne mobilisaient qu’une seule question. V15.48.0 aligne les deux critères : les deux questions distinctes doivent désormais apparaître dans les trois tentatives les plus récentes.
- Les seuils restent internes à l’application : 75 % ou 85 %, avec 2 ou 3 tentatives selon le réglage.
- La maîtrise d’un chapitre exige toujours que toutes ses compétences suivies soient maîtrisées, avec validation humaine lorsqu’elle est requise.
- Aucun exercice, réponse attendue, barème, rubrique ou identifiant de question n’a été modifié.

## Limites
- Une question distincte par identifiant n’est pas nécessairement une tâche cognitivement différente.
- Les deux compétences mathématiques à deux questions demandent un enrichissement ultérieur avant de pouvoir fournir une preuve robuste de maîtrise.
- Les anciens enregistrements sans détail de réponses ne permettent pas toujours de reconstituer les questions réellement traitées.
- Audit statique du contenu et du code : aucun test navigateur, aucune simulation de données utilisateur et aucun appel OpenAI/Supabase.

## Contrôles automatisés
- [x] **fr: questions/chapter inventory** — 199 questions dans 8 chapitres
- [x] **fr: competency IDs** — 25 identifiants, 0 singleton(s)
- [x] **fr: question identifiers** — 199 identifiants présents, 0 doublon(s), 0 manquant(s)
- [x] **fr: exact prompt duplicates** — 0 répétition(s) exactes du prompt dans une même compétence
- [x] **math: questions/chapter inventory** — 281 questions dans 9 chapitres
- [x] **math: competency IDs** — 25 identifiants, 0 singleton(s)
- [x] **math: question identifiers** — 281 identifiants présents, 0 doublon(s), 0 manquant(s)
- [x] **math: exact prompt duplicates** — 0 répétition(s) exactes du prompt dans une même compétence
- [x] **sci: questions/chapter inventory** — 152 questions dans 8 chapitres
- [x] **sci: competency IDs** — 18 identifiants, 0 singleton(s)
- [x] **sci: question identifiers** — 152 identifiants présents, 0 doublon(s), 0 manquant(s)
- [x] **sci: exact prompt duplicates** — 0 répétition(s) exactes du prompt dans une même compétence
- [x] **nl: questions/chapter inventory** — 226 questions dans 10 chapitres
- [x] **nl: competency IDs** — 11 identifiants, 0 singleton(s)
- [x] **nl: question identifiers** — 226 identifiants présents, 0 doublon(s), 0 manquant(s)
- [x] **nl: exact prompt duplicates** — 0 répétition(s) exactes du prompt dans une même compétence
- [x] **Global: question IDs unique** — 858 IDs, 0 doublon(s)
- [x] **Mastery diversity window** — La diversité est calculée sur les mêmes trois tentatives récentes que la moyenne
- [x] **Mastery recent average** — Moyenne pondérée temporellement sur les trois tentatives récentes
- [x] **Mastery minimums** — Au moins 2/3 tentatives et 2 questions distinctes dans la fenêtre récente
- [x] **Mastery thresholds** — Seuils internes configurables 75 % ou 85 %
- [x] **No self-scoring** — Autoévaluation écrite explicitement non notante

## Détail par compétence
Voir `validation/audit-transversal-competences-v15.48.0.csv`.
