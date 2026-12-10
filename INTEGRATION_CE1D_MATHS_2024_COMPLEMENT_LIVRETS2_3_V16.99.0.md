# Intégration CE1D Mathématiques 2024 — V16.99.0

## Bilan de la session 2024

La banque contient maintenant 72 sous-items officiels 2024, répartis entre les trois livrets. Les 31 items des intégrations antérieures (livrets 1 et 2) ont été conservés ; 41 nouveaux items sont ajoutés dans cette version.

| Livret | Contenu intégré dans cette version | Statut |
|---|---|---|
| 1 | Questions 1 à 5 et 9 à 10, déjà présentes | Conservé |
| 2 | Q6a (nombre de cubes et choix de vue), Q8 (reconnaissance géométrique et prisme droit), plus Q11 à Q17 déjà présents | Complété partiellement |
| 3 | Réponses numériques, algébriques et justifications des Q21 à Q32, Q34 à Q39 | 36 nouveaux sous-items |

## Nouveaux items ajoutés

### Livret 2
- Q6 : nombre de cubes (15) et choix de la première vue.
- Q8 : quadrilatère AFGD (rectangle), face ABF (triangle rectangle) et justification du prisme droit (faces latérales rectangulaires).

### Livret 3
- Q21–Q23 : lecture d’abscisses et coordonnées.
- Q24 : probabilité de tirer une boule noire et minimum de points (9).
- Q25 : lecture du diagramme des deux classes, nombre de réussites (21) et justification de 18 %.
- Q26 : trois équations, solutions −1/3, −5/4 et 4, avec rubriques de démarche.
- Q27 : modélisation du périmètre et résolution, x = 2.
- Q28 : justification de deux décompositions en facteurs premiers incorrectes.
- Q29 : PGCD et groupement, 12 élèves par groupe et 23 groupes.
- Q30 : divisibilité et parité d’expressions en n.
- Q31 : solde de consommation 1,6 GB et moyenne 2,8 GB.
- Q32 : diagramme circulaire, 70 % de femmes et 56 femmes.
- Q34 : longueur AE = 3 et justification de l’angle BDC = 60°, avec barème de 4 points pour les justifications.
- Q35 : aire du parallélogramme blanc, 60 − 6a.
- Q36 : quatre opérations sur les puissances et les monômes.
- Q37 : coûts de 1,75 € pour 5 minutes et 2,50 € pour 10 minutes ; justification de la non-proportionnalité.
- Q38 : 40 litres.
- Q39 : évolution successive de prix, montant final 84,10 €, avec barème par étapes.

## Supports visuels originaux

Les pages officielles sont conservées dans `assets/official/2024/` pour :
- Livret 2 : Q6 et Q8.
- Livret 3 : Q21–Q23, Q25, Q26–Q27, Q28–Q29, Q32, Q33, Q34 et Q35–Q36.

Les figures et graphiques utilisés par les exercices sont présentés avec leur page source. La figure de Q33 est conservée pour une future activité de construction.

## Éléments laissés en attente d'un véritable mode de tracé

Ces tâches ne sont pas transformées en réponses textuelles auto-corrigées :
- Livret 2 : Q6b (dessiner la vue de face), Q7 (compléter le développement du cube), Q18 (bissectrice et médiatrice), Q19 (construction d'un parallélogramme), Q20 (construction de deux cercles).
- Livret 3 : placements de points S, U, M et B dans les repères ; Q33 (lieux géométriques sur le plan de l'île).

Leur évaluation nécessite un tracé géométrique réel ou un dépôt de construction. Les présenter comme une simple réponse de texte serait pédagogiquement trompeur.

## Calculatrice

Le guide officiel de passation/correction précise :
- Livret 1 : calculatrice interdite.
- Livrets 2 et 3 : calculatrice autorisée.

Les métadonnées des 72 items officiels 2024 ont été harmonisées en conséquence.

## Barèmes et correction

Les rubriques de points partiels ont été ajoutées aux questions construites lorsque le guide donne des critères explicites, notamment Q24B, Q25B, Q26A–C, Q27A, Q29A–B, Q32A, Q34B, Q37B, Q38 et Q39. Les résultats numériques conservent les tolérances propres à l'application, sans neutraliser les valeurs attendues.

## Pondération des examens blancs

La fonction `mathSourcePriority` conserve la hiérarchie :
- 2026 : ×5
- 2025 : ×4
- 2024 : ×3
- 2023 : ×2
- 2022 : ×1

Aucune modification de cette pondération n'a été nécessaire : les items ajoutés sont automatiquement reconnus comme sources 2024.

## Fichiers de suivi

- Matrice : `MATRICE_QUESTIONS_OFFICIELLES_MATHS_V16.99.0.csv`
- Rapport : `INTEGRATION_CE1D_MATHS_2024_COMPLEMENT_LIVRETS2_3_V16.99.0.md`
- Sources : questionnaire officiel CE1D Mathématiques 2024 et guide officiel de passation/correction 2024.

## Contrôles et limites

Contrôles prévus avant livraison : unicité des identifiants, cohérence des références visuelles, validité JSON, syntaxe JavaScript, cohérence des versions et intégrité ZIP.

Aucun test réel dans un navigateur, aucune connexion à Supabase et aucune validation enseignante ne sont revendiqués.
