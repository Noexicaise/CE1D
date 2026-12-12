# Audit pédagogique et fonctionnel approfondi — V10.29.0

## Périmètre

**Mise à jour V10.30.0 :** le comptage d’exécution inclut les 9 activités ajoutées par `FR_VARIETY_QUESTIONS`. Le tableau principal `DATA` contient 199 exercices français, mais l’application en exécute 208 après injection. Le total réel passe donc de 831 à 840.

Cette passe poursuit l’audit des quatre matières et corrige un défaut fonctionnel détecté dans le parcours adaptatif. Elle ne modifie pas les contenus pédagogiques ni les résultats des élèves.

## Inventaire vérifié dans la banque embarquée

| Matière | Chapitres | Activités | Sections guidées par chapitre |
|---|---:|---:|---|
| Français | 8 | 208 | 5 à 7 |
| Mathématiques | 9 | 255 | 5 à 6 |
| Sciences | 8 | 151 | 6 à 7 |
| Néerlandais | 10 | 226 | 5 |
| **Total** | **35** | **840** | **5 à 7** |

Chaque chapitre possède au moins 12 activités. Les 35 chapitres possèdent au moins cinq sections guidées. Les contrôles de structure ne prouvent toutefois pas l’exhaustivité du référentiel.

## Variété des activités

- Mathématiques : QCM, réponses numériques, tableaux, constructions, réponses rédigées et interprétation de documents.
- Sciences : QCM, associations, classements, tableaux, interprétation et réponses rédigées.
- Français : compréhension, réponses courtes et productions écrites ; les chapitres de rédaction comportent davantage de productions longues.
- Néerlandais : compréhension écrite et orale, associations, réponses courtes, rédaction et scénarios de prise de parole/interactions.

Les activités orales néerlandaises restent des supports de préparation et ne certifient pas la prononciation ou la spontanéité. Une validation humaine demeure nécessaire.

## Priorités CE1D

Les 35 identifiants de chapitres sont couverts par une priorité. Les niveaux restent des repères pédagogiques internes, pas un classement officiel ni une prédiction des sujets d’examen.

## Défaut fonctionnel corrigé

`weakChapterCandidates()` transmettait auparavant l’objet complet du chapitre à `chapterCompetency()`, alors que cette fonction attend un identifiant. La recherche ne retrouvait donc aucun chapitre candidat. La fonction transmet maintenant `chapter.id`. Cela rétablit les recommandations de révision sur l’accueil et la sélection du chapitre du parcours adaptatif.

## Contrôles automatisés

- 35 chapitres analysés, 840 activités.
- Aucune activité sans champ de réponse attendu détectée par l’inventaire structurel, en incluant les 9 activités complémentaires de français.
- Aucun index de réponse QCM hors limites détecté.
- Tous les chapitres ont au moins 5 sections guidées et au moins 12 activités.
- Les priorités sont définies pour les 35 chapitres.
- Aucune modification du schéma Supabase, aucune migration, aucune remise à zéro et aucune réécriture des tentatives.

## Limites de cet audit

La validation automatisée vérifie la structure et certains invariants, mais pas la justesse de chaque correction, la qualité de chaque distracteur, la progressivité réelle ni l’adéquation complète à la matière effectivement enseignée. Une relecture humaine chapitre par chapitre et une confrontation aux documents officiels restent nécessaires avant la clôture pédagogique.

## Compléments V10.30.0

- Grammaire : ajout d’une section sur les expansions du nom et les fonctions des pronoms relatifs.
- Conjugaison : ajout d’une section distinguant les accords des participes passés des verbes pronominaux (COD, COI et COD postposé).
- Les contrôles de structure et la relecture pédagogique doivent rester distincts : ces enrichissements ne prouvent pas à eux seuls l’exhaustivité du programme.
