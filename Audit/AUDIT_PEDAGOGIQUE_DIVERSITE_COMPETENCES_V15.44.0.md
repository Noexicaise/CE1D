# Audit pédagogique des réussites et compétences — V15.44.0

## Périmètre et prudence
Audit statique des 4 matières, 35 chapitres et compétences dérivées des questions de la banque. Il contrôle l'identification des compétences, la diversité des preuves d'apprentissage et les conditions de confirmation. Il ne prétend pas certifier l'équivalence de chaque libellé interne avec une formulation officielle du Socle de compétences : cette validation doit être faite avec les référentiels disciplinaires et les consignes officielles applicables au CE1D.

## Référentiel externe
La page officielle des Jurys CE1D présente quatre épreuves externes certificatives : français, mathématiques, sciences et langues modernes ; elle renvoie aux programmes et consignes spécifiques de chaque matière. La circulaire 9668 précise que ces épreuves portent sur la maîtrise des compétences décrites dans le référentiel Socles de compétences. L'application suit bien ces quatre domaines d'épreuves, mais son vocabulaire de compétences reste une taxonomie pédagogique interne à confronter ligne par ligne aux documents officiels.

## Défaut corrigé
Avant V15.44.0, une compétence pouvait être confirmée avec plusieurs tentatives portant toujours sur la même question. Les tentatives successives mesuraient alors surtout la répétition et la mémorisation de cet item, pas le transfert vers une autre situation.

## Nouvelle règle
- Au moins deux tentatives non-examen (réglage parent : 2 ou 3).
- Au moins deux questions distinctes rattachées à la compétence, quel que soit le nombre de répétitions.
- Seuil de points conservé : 75 % ou 85 %, sur les trois tentatives les plus récentes, pondérées en faveur des plus récentes.
- Toutes les compétences d'un chapitre doivent être confirmées pour confirmer le chapitre.
- Les réponses écrites continuent d'utiliser les points attribués par le correcteur IA ; l'autoévaluation ne contribue pas au score.
- Les examens blancs ne certifient pas directement la maîtrise en entraînement.

## Constat sur la banque

- **fr** : 8 chapitres, 199 questions, 25 compétences ; 0 compétence(s) avec une seule question associée.
- **math** : 9 chapitres, 281 questions, 25 compétences ; 0 compétence(s) avec une seule question associée.
- **sci** : 8 chapitres, 152 questions, 18 compétences ; 0 compétence(s) avec une seule question associée.
- **nl** : 10 chapitres, 226 questions, 11 compétences ; 0 compétence(s) avec une seule question associée.

Sept compétences mathématiques n'ont qu'une question associée dans la banque. Elles ne peuvent donc pas obtenir automatiquement une confirmation fondée sur deux questions distinctes. C'est volontaire : il vaut mieux signaler un manque de variété que présenter une compétence comme maîtrisée sur une seule question répétée.

## Limites de l'audit
- Les identifiants et libellés de compétence proviennent de la taxonomie interne des questions.
- Les correspondances précises entre ces libellés et les attendus détaillés du Socle CE1D ne sont pas déclarées officiellement validées par cet audit.
- La quantité de questions distinctes ne garantit pas à elle seule une diversité cognitive suffisante : il faudra aussi examiner les tâches, contextes, niveaux de difficulté et formats de réponse.
- La validation humaine demeure nécessaire pour les productions orales/écrites ou les compétences que le chapitre signale comme nécessitant un regard adulte.

## Contrôles automatisés

- [x] **two distinct question guard** — La réussite exige deux questions distinctes
- [x] **attempt minimum** — Le nombre minimal de tentatives reste exigé
- [x] **recent weighted score** — Moyenne pondérée des trois tentatives les plus récentes
- [x] **exam exclusion** — Les examens blancs ne certifient pas les compétences de pratique
- [x] **question identity stored twice** — Identifiant enregistré dans les réponses QCM et écrites
- [x] **legacy question identity fallback** — Les anciennes réponses avec questionIndex peuvent retrouver l'identifiant de la banque
- [x] **chapter requires all skills** — Un chapitre suivi par compétences n'est confirmé que si toutes le sont
- [x] **UI explains diversity** — La règle et les blocages sont visibles dans l'espace parent
- [x] **four CE1D subjects** — Français, mathématiques, sciences et néerlandais couverts
- [x] **competency IDs complete** — Chaque question possède un competencyId
- [ ] **seven one-question math skills** — Les sept compétences mathématiques à question unique sont signalées
- [x] **no single-question skills in other subjects** — Aucune compétence à question unique dans les trois autres matières

## Détail par compétence
Voir `validation/audit-diversite-competences-v15.44.0.csv`.
