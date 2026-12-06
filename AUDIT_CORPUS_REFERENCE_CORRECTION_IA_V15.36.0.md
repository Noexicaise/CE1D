# Audit du corpus de référence de correction IA — V15.36.0

## Résultat
Le corpus passe de 6 à **14 cas**, répartis entre français, mathématiques, sciences et néerlandais. Les 8 nouveaux cas sont construits à partir de questions, critères et supports réellement présents dans la banque de l'application.

| Matière | Nouveaux cas | Exemples couverts |
|---|---:|---|
| Français | 2 | Inférence, sélection d'indices, lien explicatif |
| Mathématiques | 2 | Contre-exemple géométrique alternatif, pourcentages successifs |
| Sciences | 2 | Analyse de protocole, communication de résultats expérimentaux |
| Néerlandais | 2 | Compréhension orale, restitution en français |

## Contrôles effectués
- 115 contrôles structurels réussis sur le corpus (correspondance à une question source, nombre de critères, maxima, total, justification et statut de revue).
- 55 lignes de critères dans la grille CSV, une ligne par critère.
- 858 questions dans la banque, 858 identifiants uniques.
- Audit des 175 questions à réponse construite et de leurs 626 critères : aucune anomalie.
- Audit du contrat de correction IA : aucune anomalie.
- Audit linguistique du mode rubric : aucune anomalie.
- Audit statique des garde-fous de correction : 11/11.
- Syntaxe JavaScript des trois blocs inline et du service worker : valide.

## Limites
Ces vérifications sont statiques. Elles ne constituent pas un test navigateur, un test de bout en bout Supabase/OpenAI, ni une validation pédagogique humaine. Les points proposés dans le JSON sont des annotations de travail ; ils ne modifient pas les notes en production. En particulier, les critères composites ou les réponses partielles doivent être arbitrés par un enseignant.

**Aucun appel à l'API OpenAI ou à Supabase n'a été effectué.**
