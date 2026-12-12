# Audit du lien théorie–exercices en mathématiques — V16.8.0

## Périmètre

- 9 chapitres et 285 exercices examinés.
- Vérification structurelle des sections de leçon, exemple guidé, erreur fréquente, méthode et contrôle de compréhension.
- Croisement des thèmes déclarés sur les questions et des thèmes déclarés dans les sections de théorie.

## Couverture par chapitre

| Chapitre | Exercices | Sections de théorie | Thèmes avec correspondance exacte | Sans correspondance exacte | Exemple | Erreur fréquente | Méthode | Vérification |
|---|---:|---:|---:|---:|---|---|---|---|
| Nombres, numération et divisibilité | 24 | 6 | 18 | 6 | Oui | Oui | Oui | Oui |
| Calcul numérique et priorités opératoires | 25 | 6 | 20 | 5 | Oui | Oui | Oui | Oui |
| Calcul littéral et équations | 28 | 6 | 20 | 8 | Oui | Oui | Oui | Oui |
| Géométrie plane et transformations | 51 | 7 | 39 | 12 | Oui | Oui | Oui | Oui |
| Solides, vues, patrons et volumes | 34 | 7 | 27 | 7 | Oui | Oui | Oui | Oui |
| Grandeurs, mesures et proportionnalité | 38 | 6 | 24 | 14 | Oui | Oui | Oui | Oui |
| Fractions et nombres rationnels | 24 | 8 | 18 | 6 | Oui | Oui | Oui | Oui |
| Statistiques et traitement de données | 40 | 7 | 30 | 10 | Oui | Oui | Oui | Oui |
| Probabilités et expériences aléatoires | 21 | 5 | 18 | 3 | Oui | Oui | Oui | Oui |

## Interprétation et décisions

- Les neuf chapitres possèdent une séquence de leçon structurée, un exemple guidé, une erreur fréquente, une méthode et une vérification de compréhension.
- La matrice fournit, pour chaque exercice, les thèmes déclarés et les sections de théorie partageant exactement un identifiant de thème.
- Une absence de correspondance exacte n’est pas automatiquement une lacune pédagogique : les taxonomies peuvent être formulées différemment. Elle constitue un point de revue manuelle.
- Une correspondance exacte ne prouve pas à elle seule que l’explication prépare suffisamment à l’exercice. La lecture du contenu reste nécessaire.
- Aucun exercice, corrigé, barème, niveau, examen, compétence, profil ou progression n’a été modifié dans cette version.

## Livrables

- `MATRICE_LIEN_THEORIE_EXERCICES_MATHS_V16.8.0.csv` : correspondance par exercice.
- `scripts/audit-lien-theorie-exercices-v16.8.0.py` : contrôle structurel reproductible.

## Limites

- Audit statique, sans observation d’élèves ni validation humaine exhaustive des 285 correspondances.
- Les documents officiels de mathématiques CE1D 2022–2026 ne sont pas disponibles dans le corpus exploitable de cette passe ; aucune nouvelle conformité item par item n’est revendiquée.
- Aucun test E2E navigateur, OpenAI ou Supabase n’a été exécuté.
