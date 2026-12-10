# Audit de couverture officielle et moteur d'examens blancs — V17.0.0

## Périmètre
Analyse de la banque intégrée dans V16.99.0, comparaison avec les questionnaires officiels 2026, 2025 et 2022 présents dans le dossier de travail, et contrôle du sélecteur d'examen long de mathématiques.

## Couverture actuelle des questions officielles

| Année | Items officiels dans la banque | Questions officielles représentées | Questions du questionnaire non encore représentées |
|---|---:|---:|---:|
| 2026 | 9 | 8 numéros (Q1–Q8) | Q9–Q41 |
| 2025 | 14 | 10 numéros (Q1–Q6, Q8, Q10, Q14, Q15) | Q7, Q9, Q11–Q13, Q16–Q42 |
| 2022 | 0 | 0 | Q1–Q41 |

Les nombres de questions sont ceux des questionnaires. Plusieurs items d'une même question peuvent être présents séparément dans la banque ; inversement, la présence d'un numéro ne signifie pas que tous ses sous-items sont couverts.

### Détail des items déjà intégrés
- 2026 : 5 items du livret 1 (Q1–Q5) et 4 items du livret 2 (Q6–Q8, avec plusieurs sous-items).
- 2025 : 5 items du livret 1 (Q1–Q5) et 9 items du livret 2 (Q6, Q8, Q10, Q14, Q15).
- 2022 : aucun item officiel n'est actuellement marqué `official-verbatim`.

## Conclusion pédagogique
La couverture 2026 et 2025 est encore partielle : les items actuels ne permettent pas de représenter suffisamment la variété des compétences évaluées dans les questionnaires complets. La couverture 2022 est absente, alors que l'année 2022 doit contribuer à la pondération historique (rang 1). Il serait incorrect de présenter la pondération 2026×5, 2025×4, 2024×3, 2023×2, 2022×1 comme pleinement opérationnelle sur les sources officielles tant que des questions 2022 ne sont pas intégrées.

## Contrôle du moteur d'examens blancs
Le moteur construit un examen long de 41 questions : 5 questions de premier livret, puis 36 questions réparties dans les deux autres livrets. Le premier livret est limité au domaine Nombres et à 15 % du total de points. Les sélecteurs filtrent les questions `practice-only` et utilisent `mathSourcePriority()` dans le classement.

### Ajustement V17.0.0
Le bonus de priorité historique dans le sélecteur du reliquat était faible (`rang × 0,025`). Il est renforcé à `rang × 0,06`, tout en maintenant un petit bonus de diversité aux exercices originaux (0,015). L'ordre reste strictement :
- 2026 : rang 5 ;
- 2025 : rang 4 ;
- 2024 : rang 3 ;
- 2023 : rang 2 ;
- 2022 : rang 1.

Cet ajustement influence la sélection sans imposer de quotas rigides qui pourraient nuire à la couverture des domaines, aux formats ou aux profils de tâches. Il ne compense pas l'absence de questions 2022.

## Suite recommandée
1. Compléter prioritairement les livrets 2 et 3 de 2026, en reprenant les supports visuels et barèmes.
2. Compléter 2025, notamment les questions non encore représentées des livrets 2 et 3.
3. Intégrer ensuite un premier lot représentatif de questions officielles 2022, pour activer réellement le cinquième rang de pondération.
4. Relancer une simulation statistique de nombreux examens blancs après ces intégrations, afin de mesurer la fréquence réelle des questions par année, domaine, chapitre et type de tâche.

## Contrôles et limites
L'audit repose sur les questionnaires PDF officiels 2026, 2025 et 2022 disponibles localement et sur les métadonnées de la banque. Les numéros manquants sont un audit de présence au niveau question, pas une validation complète de chaque sous-item ou barème.

Aucun test navigateur, aucune exécution réelle du moteur dans le contexte utilisateur, aucun appel Supabase et aucune validation enseignante ne sont revendiqués.
