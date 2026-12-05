# Audit de fiabilité pédagogique — Mathématiques

## État vérifié après V10.10.0

La banque intégrée contient **255 questions** réparties dans neuf modules. Les chiffres ci-dessous sont recalculés directement à partir des données embarquées dans `index.html` (type principal déclaré dans la taxonomie).

| Module | Questions |
|---|---:|
| nombres — Nombres, numération et divisibilité | 23 |
| calcul — Calcul numérique et priorités opératoires | 24 |
| algebre — Calcul littéral et équations | 23 |
| geometrie — Géométrie plane et transformations | 46 |
| solides — Solides, vues, patrons et volumes | 34 |
| proportion — Grandeurs, mesures et proportionnalité | 26 |
| fractions — Fractions et nombres rationnels | 22 |
| donnees — Statistiques et traitement de données | 37 |
| probabilites — Probabilités et expériences aléatoires | 20 |
| **Total** | **255** |

### Répartition des formats

| Format | Questions | Part |
|---|---:|---:|
| QCM | 120 | 47.1 % |
| Construction géométrique | 10 | 3.9 % |
| Justification | 5 | 2.0 % |
| Choix multiples | 10 | 3.9 % |
| Réponse numérique | 45 | 17.6 % |
| Tableau à compléter | 15 | 5.9 % |
| Réponse construite | 24 | 9.4 % |
| Réponse rédigée avec barème | 26 | 10.2 % |

## Contrôles automatisés effectués

- Comptage des questions par module et par type principal.
- Présence des champs `prompt`, `points`, `difficulty`, `explanation`, `hint` et `remediation`.
- Contrôle des réponses indexées pour les QCM et des listes de réponses pour les choix multiples.
- Unicité des identifiants de taxonomie.
- Présence des champs de classification nécessaires aux filtres futurs.
- Vérification de la cohérence des neuf problèmes multi-étapes ajoutés en V10.8.0, notamment des résultats numériques, des unités et des étapes de calcul.

### Anomalies corrigées en V10.10.0

- Plusieurs questions partageaient un identifiant de taxonomie, ce qui pouvait rendre les futures recherches ou statistiques ambiguës. Les identifiants en doublon ont été rendus uniques.
- Treize questions rédigées ne disposaient pas de thèmes taxonomiques exploitables ; leurs thèmes et libellés ont été complétés.
- Les anciens documents annonçaient 249 questions et une répartition de formats obsolète. Les chiffres ont été recalculés depuis la banque réellement intégrée.
- Les répétitions de sections V10.9.0 dans l'audit et la documentation ont été supprimées.

## Limites de cet audit

Cet audit automatisé ne remplace pas une relecture pédagogique humaine exhaustive des 255 énoncés, schémas et corrections. Il ne prouve pas non plus une couverture exhaustive du Socle ou une prédiction des sujets du CE1D. Les priorités CE1D restent des estimations pédagogiques fondées sur le périmètre documentaire retenu (épreuves 2022–2026, pondération décroissante de 2026 à 2022) et le Socle fourni. Aucune session antérieure à 2022 n'est utilisée.

## Suite recommandée

1. Relecture pédagogique approfondie des questions à réponses construites et des barèmes.
2. Contrôle visuel des constructions et tableaux interactifs dans le navigateur.
3. Vérification de l'équilibre réel des examens blancs à partir des 255 questions.
4. Stabilisation des mathématiques avant d'appliquer la même méthode au français, aux sciences et au néerlandais.
