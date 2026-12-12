# Audit ciblé des rattachements Socles manquants — Mathématiques — V16.82.0

## Objet

Compléter les 13 rattachements numériques absents repérés dans l’audit V16.81.0. Le travail s’appuie exclusivement sur la matrice de correspondance des Socles de mathématiques déjà incluse dans l’archive (`MATRICE_SOCLES_MATHEMATIQUES_V10.61.0.md`), en conservant la distinction entre correspondance directe et rattachement indirect.

## Résultat

- 285 questions mathématiques conservées.
- 13 questions précédemment sans code numérique disposent désormais d’un rattachement explicite.
- 11 rattachements directs et 2 rattachements indirects.
- Aucune question n’a été ajoutée ou supprimée ; aucun énoncé, corrigé, barème, niveau, format, politique calculatrice ou identifiant pédagogique n’a été modifié.

## Décisions item par item

| Item | Code(s) | Type | Justification |
|---|---|---|---|
| Algèbre Q26 | 23 | Direct | Résoudre et vérifier une équation du premier degré. |
| Algèbre Q27 | 21 | Direct | Transformer et réduire une expression littérale ; analyse d’une erreur de signe dans la distributivité. |
| Algèbre Q28 | 22, 23 | Direct | Modéliser une situation par une équation, puis la résoudre et vérifier. |
| Grandeurs Q31 | 40 | Direct | Agrandissement et effet sur longueurs et aire. |
| Grandeurs Q32 | 40 | Direct | Réduction et effet sur longueurs, périmètre et aire. |
| Grandeurs Q33 | 56 | Direct | Résoudre un problème de proportionnalité directe. |
| Grandeurs Q34 | 56 | Indirect | La situation est non proportionnelle ; le code 56 décrit les problèmes de proportionnalité directe. Il sert de point de comparaison, pas de preuve de couverture directe. |
| Grandeurs Q37 | 40 | Direct | Agrandissement et effet sur longueurs et périmètre. |
| Fractions Q23 | 52 | Direct | Déterminer une fraction d’une quantité/ensemble. |
| Fractions Q24 | 18, 55f | Direct | Relier fraction, écriture décimale et pourcentage dans un contexte fractionnaire. |
| Données Q39 | 64 | Direct | Ordonner une série et déterminer sa médiane. |
| Données Q40 | 64 | Direct | Calculer et comparer médiane et moyenne. |
| Probabilités Q21 | 65 | Indirect | Distinguer fréquence observée et probabilité théorique ; rattachement pédagogique prudent, sans déclarer la compétence directement couverte. |

## Points de vigilance maintenus

- Le code 65 reste indirect : l’item ne doit pas être compté comme une tâche directe d’estimation de fréquence expérimentale.
- La question taxi reste indirecte : une situation non proportionnelle ne doit pas être présentée comme une résolution de proportionnalité directe.
- Le rattachement au code 40 des agrandissements/réductions décrit le contenu mathématique ; il ne signifie pas que les items suffisent à eux seuls à couvrir toutes les modalités de construction et d’utilisation d’échelles.
- La matrice historique V10.61.0 est une matrice de travail interne, pas une certification officielle. Les libellés de compétences sont ceux de cette matrice ; une validation finale doit rester adossée au document original des Socles et aux consignes CE1D applicables.

## Contrôles

- 285 questions présentes après modification.
- 13 identifiants ciblés retrouvés et renseignés.
- 0 question mathématique sans code numérique dans le champ `soclesCompetencies` après cette passe.
- Les deux rattachements indirects sont conservés comme tels dans `soclesMappingType`, `soclesRelatedCompetencies` et la matrice CSV.
- Aucun changement du schéma Supabase, des données de progression ou du système de connexion.
- Contrôles statiques uniquement : aucun test navigateur, Supabase, authentification, correction IA, audio ou impression n’est revendiqué.
