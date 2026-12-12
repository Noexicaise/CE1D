# Audit statistique des examens blancs — V15.27.0

## Méthode

Simulation de 500 tirages du format long de mathématiques (41 questions) à partir des 245 questions éligibles de la banque V15.26.0. Les règles de sélection ont été reproduites : question imposée au livret 1, cinq questions de Nombres sans calculatrice, puis sélection pondérée des 36 questions restantes. Les valeurs sont calculées en points, et non en nombre de questions.

Les références sont les pondérations déjà intégrées à l'application : domaines 53/130, 39/130, 18/130 et 20/130 ; profils de tâches 75/130, 27/130, 14/130 et 14/130.

## Résultats avant ajustement

Sur 500 tirages, la moyenne des domaines était proche des cibles : Nombres 40,35 %, Solides et figures 29,10 %, Grandeurs 14,84 %, Traitement de données 15,70 %. En revanche, les tâches complexes étaient en moyenne à 8,91 % pour une cible de 10,77 %, et les justifications à 10,50 % pour une cible de 10,77 %.

## Ajustement

Le score de sélection attribue désormais 40 % à l'équilibre des domaines et 60 % à l'équilibre des profils de tâches, contre 62 % / 38 % précédemment. Cette pondération est un compromis empirique issu des simulations, pas une nouvelle norme officielle.

## Résultats après ajustement

| Dimension | Cible | Moyenne simulée |
|---|---:|---:|
| Nombres | 40,77 % | 40,17 % |
| Solides et figures | 30,00 % | 29,18 % |
| Grandeurs | 13,85 % | 15,05 % |
| Traitement de données | 15,38 % | 15,61 % |
| Ressources | 57,69 % | 57,85 % |
| Tâches simples | 20,77 % | 21,03 % |
| Tâches complexes | 10,77 % | 10,28 % |
| Justifications | 10,77 % | 10,84 % |

## Stabilité structurelle

- 500/500 examens comportaient 41 questions.
- Les cinq premières questions correspondaient au livret 1.
- Le livret 1 totalisait 6 points dans les 500 tirages, sous le plafond de 15 % du barème projeté.
- Les 41 clés de modèles étaient distinctes dans chaque tirage selon la normalisation actuelle (`mathExamTemplateKey`).
- Les neuf chapitres de mathématiques étaient représentés dans les 500 tirages.

## Interprétation et limites

Les écarts moyens restent modestes. La proportion de Grandeurs est légèrement supérieure à sa cible et celle des tâches complexes légèrement inférieure. Le générateur reste stochastique : les valeurs d'un examen individuel peuvent s'écarter de ces moyennes.

L'indicateur de diversité des modèles repose sur une normalisation textuelle des énoncés ; il ne prouve pas à lui seul l'absence de doublons pédagogiques ou de méthodes de résolution proches. Une revue humaine des familles d'exercices reste nécessaire.

Ces simulations vérifient la logique de composition. Elles ne constituent ni un test en navigateur, ni une validation des appels réels Supabase/OpenAI, ni une correction pédagogique exhaustive des 500 examens virtuels.

## Conclusion

L'ajustement 40 % / 60 % rapproche sensiblement les profils de tâches des pondérations de référence tout en conservant une bonne proximité des domaines. La version V15.27.0 retient ce compromis et documente les limites de l'indicateur de diversité.
