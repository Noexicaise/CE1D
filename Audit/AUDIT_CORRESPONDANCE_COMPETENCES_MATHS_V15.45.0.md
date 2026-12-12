# Audit de correspondance des compétences mathématiques — V15.45.0

## Sources et cadre de lecture

Cet audit rapproche la taxonomie interne des exercices de mathématiques avec les rubriques du Socle de compétences utilisées dans les documents CE1D consultés.

Sources institutionnelles consultées :
- Fédération Wallonie-Bruxelles, **Épreuves du CE1D en mathématiques – versions standards** : archives officielles, questionnaires et guides de correction, dont 2026. https://www.enseignement.be/epreuves-ce1d-mathematiques-standard
- Jurys de l'enseignement secondaire, **Matières du CE1D** : programme et consignes spécifiques de mathématiques ; rappel que les exemples antérieurs ne suffisent pas à eux seuls à préparer l'épreuve. https://jurys.cfwb.be/jurys-secondaires/obtenir-mon-diplome/certificat-denseignement-secondaire-du-1er-degre-ce1d/matieres-du-ce1d/
- Guide officiel CE1D mathématiques 2022, tableau des compétences évaluées : rubriques N1/N2/N3, FS1/FS2/FS3, G1/G2 et T. Référence consultée via la copie documentaire : https://www.ce1d-math.be/download/ce1d-theme-dossier-complet-2021.pdf

**Précaution :** les rubriques du Socle servent ici de grille de correspondance, pas de certification officielle des libellés de l'application. La correspondance détaillée doit être confirmée avec le programme et les consignes applicables à la session CE1D 2027, notamment pour les probabilités.

## Périmètre observé

- 9 chapitres de mathématiques.
- 281 questions.
- 25 groupes de compétences internes après regroupement.
- Les sept groupes qui ne comportaient qu'une seule question ont été absorbés dans une compétence parente cohérente ; aucun groupe mathématique ne reste isolé avec une seule question.

## Reclassements effectués

| Libellé spécifique conservé sur la question | Compétence parente | Rubrique Socle proposée |
|---|---|---|
| Analyser une erreur de signe dans un développement | Expressions littérales | N3 — Calculer |
| Traduire un énoncé en équation et résoudre | Équations | N3 — Calculer |
| Propriétés des figures géométriques | Triangles et quadrilatères | FS2 — Reconnaître, comparer, construire, exprimer |
| Pourcentages et évolution de grandeurs | Proportionnalité et pourcentages | G2 — Opérer, fractionner |
| Calculer des pourcentages et comparer des offres | Proportionnalité et pourcentages | G2 — Opérer, fractionner |
| Relier fractions, nombres décimaux et pourcentages | Comprendre, représenter et comparer les fractions | G2 — Opérer, fractionner |
| Interpréter et justifier une conclusion à partir de données | Lire et organiser des données statistiques | T — Lire, interpréter et représenter des données |

Les identifiants de compétence parentale sont utilisés pour l'agrégation des preuves de maîtrise. Le libellé précis d'origine est conservé dans `competencyDetailName` ; la question n'est donc pas rendue anonyme ni remplacée par une formulation générique.

## Effet sur la validation des compétences

La règle V15.44.0 — au moins deux questions distinctes, en plus du seuil de réussite et du nombre minimal de tentatives — devient désormais applicable à ces sous-compétences reclassées. Elles ne restent donc plus bloquées artificiellement par un identifiant isolé alors qu'elles relèvent clairement d'une compétence parente déjà exercée.

Après reclassement :
- les 281 questions restent présentes ;
- aucun groupe de compétence mathématique n'est plus limité à une seule question ;
- les 25 groupes ont au moins deux questions distinctes ;
- aucune question, réponse attendue, explication, rubrique de correction ou valeur de points n'a été modifiée.

## Points restant à confirmer

1. **Probabilités :** les 21 questions restent dans leurs trois groupes internes actuels. Leur rattachement à la rubrique T est indiqué comme provisoire ; il doit être contrôlé dans les consignes CE1D 2027 et les documents de référence correspondants.
2. **Échelles et agrandissements :** ces notions peuvent mobiliser simultanément grandeurs, proportionnalité et géométrie. Le CSV les signale comme correspondances mixtes.
3. **Diversité cognitive :** avoir deux questions distinctes n'assure pas à lui seul que les tâches sollicitent des raisonnements suffisamment différents. Une prochaine passe devra comparer les contextes, niveaux, démarches attendues et types de réponses.

## Contrôles automatisés

Le script `scripts/audit-math-competency-crosswalk-v15.45.0.py` vérifie les 281 questions, les 25 groupes, l'absence de groupe à question unique, les sept libellés détaillés conservés, l'alignement des identifiants reclassés et les 25 lignes du tableau de correspondance.

Le détail complet par chapitre et compétence se trouve dans `validation/correspondance-competences-maths-socle-v15.45.0.csv`.

## Limites

Cet audit ne prouve pas que chaque question est une reproduction fidèle d'un item officiel, ni que le corpus couvre exhaustivement le programme 2027. Il s'agit d'une mise en cohérence de la taxonomie de l'application avec les rubriques de référence accessibles, avec les réserves explicitement indiquées ci-dessus.
