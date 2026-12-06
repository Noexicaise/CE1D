# V13.8.0 – Audit de granularité : conjugaison, accords et système des temps

## Périmètre
Chapitre français `conjugaison` : 23 exercices (15 QCM, 6 choix ciblés, 1 réponse courte et 1 réponse construite).

## Décision
Activation du suivi par compétence en trois groupes cohérents, tous suffisamment représentés :

| Compétence | Exercices | Numéros |
|---|---:|---|
| Conjuguer les verbes et construire les formes verbales | 9 | 2, 5, 6, 10, 11, 12, 14, 15, 21 |
| Comprendre les valeurs des temps et organiser la chronologie | 6 | 4, 9, 16, 17, 20, 23 |
| Appliquer les accords dans le groupe nominal et avec le verbe | 8 | 1, 3, 7, 8, 13, 18, 19, 22 |

## Justification pédagogique
- La construction des formes verbales rassemble les conjugaisons simples et composées, les formes irrégulières et le conditionnel.
- Les valeurs des temps et la chronologie regroupent l'identification des temps, l'habitude dans le passé, l'antériorité et la progression d'un récit.
- Les accords regroupent l'accord sujet-verbe, l'accord dans le groupe nominal et les participes passés avec être/avoir. Le groupe de huit exercices est assez large pour ne pas isoler artificiellement l'accord adjectif, qui n'est représenté que par une question.

## Limites constatées
- Le chapitre comporte une seule production écrite de correction d'accords (question 22) et une seule réponse courte (question 21). Les compétences ne doivent donc pas être interprétées comme une évaluation exhaustive de la production écrite.
- La question 5 combine la formation du passé composé avec l'accord du participe passé avec être ; elle est classée dans la construction des formes verbales car son objectif principal est de choisir la forme verbale correcte.
- Les résultats restent dépendants de la nature des exercices présents et ne remplacent pas une rédaction longue ni une évaluation de transfert.

## Implémentation
- Les 23 exercices ont reçu un `competencyId` et un `competencyName` cohérents.
- L'ancien identifiant est conservé dans `competencySourceId`.
- `taxonomy.competency` est aligné sur le nouvel identifiant.
- Le moteur de suivi par compétence est activé pour `fr:conjugaison`.
- Les règles de calcul communes sont conservées : trois dernières tentatives pertinentes, pondération croissante 1/2/3, seuils et nombre minimal de tentatives configurables, examens blancs exclus.
- Les anciennes tentatives génériques ne sont pas ventilées artificiellement entre les trois nouvelles compétences.
- Aucune donnée Supabase, progression, question, réponse ou barème n'a été supprimé.

## Correction IA
Aucune modification au module de correction IA. Les scores indicatifs générés par l'IA ne sont pas automatiquement injectés dans les tentatives ni dans les réussites ; ils restent distincts du score calculé par l'exercice.

## Contrôles
À effectuer/confirmés lors de la génération : cohérence JSON, syntaxe JavaScript des scripts intégrés, présence de la version 13.8.0 dans les métadonnées et intégrité de l'archive.
