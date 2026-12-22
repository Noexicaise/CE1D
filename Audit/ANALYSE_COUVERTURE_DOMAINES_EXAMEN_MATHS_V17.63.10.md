# Analyse de couverture des domaines dans les examens blancs de Mathématiques — V17.63.10

## Objet et périmètre

Analyse statique de la banque et du générateur de l'examen long de 41 questions présent dans V17.63.9. Aucun examen n'a été exécuté dans un navigateur et aucune question n'a été modifiée dans cette version. Les résultats décrivent le vivier admissible au générateur, pas la composition garantie de chaque passation aléatoire.

## Vivier admissible

455 questions sont admissibles au générateur après exclusion des éléments explicitement marqués `practice-only`. Les 9 chapitres sont ramenés aux quatre domaines des Socles utilisés par le générateur :

| Domaine | Questions admissibles | Points cumulés dans la banque | Cible de référence du générateur |
|---|---:|---:|---:|
| Nombres | 196 | 326 | 53/130 = 40,8 % |
| Solides et figures | 129 | 205 | 39/130 = 30,0 % |
| Grandeurs | 41 | 71 | 18/130 = 13,8 % |
| Traitement de données | 89 | 128 | 20/130 = 15,4 % |
| **Total** | **455** | **730** | **100 %** |

La banque est donc particulièrement fournie en Nombres et en Solides et figures. Le domaine Grandeurs constitue le plus petit vivier (41 questions), devant Traitement de données (89). Cela ne signifie pas automatiquement que les examens sous-échantillonnent ces domaines : le générateur applique une pondération en points et non une simple répartition par nombre de questions.

## Répartition par chapitre

| Chapitre | Questions admissibles | Points cumulés |
|---|---:|---:|
| Nombres, numération et divisibilité | 54 | 91 |
| Calcul numérique et priorités opératoires | 46 | 71 |
| Calcul littéral et équations | 66 | 116 |
| Géométrie plane et transformations | 87 | 143 |
| Solides, vues, patrons et volumes | 42 | 62 |
| Grandeurs, mesures et proportionnalité | 41 | 71 |
| Fractions et nombres rationnels | 30 | 48 |
| Statistiques et traitement de données | 65 | 99 |
| Probabilités et expériences aléatoires | 24 | 29 |

## Logique du générateur vérifiée dans le code

- 41 questions sont sélectionnées en trois livrets : 5, 16 et 20 questions.
- Le premier livret est limité aux Nombres, sans calculatrice, avec un plafond calculé à 15 % du total projeté ; une question ciblée est imposée lorsqu'elle est disponible.
- Les 36 autres questions sont sélectionnées à partir des quatre domaines et pondérées par les cibles officielles de référence en points (53, 39, 18 et 20 sur 130).
- Le score de sélection tient également compte des profils de tâches, de la diversité des chapitres, des modèles d'énoncés et de la provenance officielle des questions.
- Les profils de tâches de référence codés sont 75/130 ressources, 27/130 tâches simples, 14/130 tâches complexes et 14/130 justification/argumentation.
- Le total réel d'une sélection reste propre aux questions retenues ; le code précise qu'il ne s'agit pas d'un barème officiel de 130 points.

## Points d'attention constatés

1. Le domaine Grandeurs repose sur un vivier réduit. Une sélection aléatoire peut donc présenter moins de variété de contextes ou de modèles d'items, même si sa pondération en points est correcte.
2. Le domaine Traitement de données est réparti entre Statistiques (65 questions) et Probabilités (24). La couverture globale ne garantit pas à elle seule une présence équilibrée des deux sous-domaines dans chaque passation.
3. Le code regroupe Fractions dans Nombres, et Proportionnalité dans Grandeurs. Cette correspondance est explicite et cohérente avec la fonction `mathSocleDomain`, mais elle mérite d'être conservée dans les futurs audits pour éviter de confondre chapitre pédagogique et domaine des Socles.
4. La sélection comporte une part d'aléatoire (`shuffled` et faible bruit aléatoire dans le classement). Une seule simulation ne suffit donc pas à valider la stabilité de la couverture.

## Décision pédagogique

Ne pas ajouter artificiellement des questions dans les domaines déjà abondants et ne pas modifier les pondérations sans comparaison avec les sujets officiels. La prochaine étape utile est un contrôle automatisé sur un grand nombre de sélections simulées : mesurer les points par domaine, les profils de tâches, les chapitres représentés, les règles calculatrice et les répétitions de modèles. Ensuite seulement, créer des exercices ciblés si une sous-couverture récurrente est démontrée.

## Limites

Cette analyse est une lecture statique du code et des métadonnées de V17.63.9. Elle ne constitue ni une validation officielle du CE1D, ni une passation réelle, ni un test de navigateur. Les nombres décrivent le vivier admissible au générateur et non les résultats d'élèves.
