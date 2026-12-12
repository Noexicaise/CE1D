# Transformation des réussites mathématiques – V13.0.0

## Objectif

Exploiter les résultats par `competencyId` déjà enregistrés dans chaque tentative afin de rendre les réussites de mathématiques plus précises que le suivi global par chapitre.

## Affectation des activités

Les 255 questions des neuf chapitres mathématiques ont été réaffectées à une compétence principale construite à partir du premier thème explicitement déclaré dans leur taxonomie (`themeLabels`, ou à défaut `themes`). Chaque activité conserve sa taxonomie complète ; seule la compétence principale utilisée pour le calcul des réussites a été normalisée.

Cette règle donne 48 compétences thématiques réparties dans les neuf chapitres :

| Chapitre | Compétences suivies |
|---|---:|
| Nombres, numération et divisibilité | 5 |
| Calcul numérique et priorités opératoires | 6 |
| Calcul littéral et équations | 3 |
| Géométrie plane et transformations | 7 |
| Solides, vues, patrons et volumes | 7 |
| Grandeurs, mesures et proportionnalité | 3 |
| Fractions et nombres rationnels | 4 |
| Statistiques et traitement de données | 8 |
| Probabilités et expériences aléatoires | 5 |
| **Total** | **48** |

## Calcul d’une réussite individuelle

Pour chaque compétence :

1. Les tentatives d’entraînement du chapitre sont examinées ; les examens blancs sont exclus.
2. Une tentative ne compte que si elle contient effectivement la compétence.
3. Le pourcentage de cette compétence dans la tentative est utilisé, pas le score global du chapitre.
4. Les trois dernières tentatives où elle apparaît sont retenues, avec les poids 1, 2 et 3.
5. Le seuil configuré (75 % ou 85 %) et le minimum configuré (2 ou 3 tentatives) sont appliqués.
6. Si la compétence n’a pas assez de tentatives, elle reste « À confirmer » et n’est pas assimilée à une compétence non maîtrisée.

Les paramètres restent configurables par chapitre et s’appliquent à chacune des compétences de ce chapitre. Une configuration indépendante par sous-compétence pourrait être envisagée plus tard, mais n’est pas introduite dans cette première étape.

## Validation du chapitre

En mathématiques, une réussite de chapitre n’est confirmée que lorsque toutes les compétences qui composent ce chapitre sont confirmées. Le résumé affiche le nombre de compétences confirmées et le nombre total.

L’espace parent affiche le détail de chaque compétence, son résultat récent et son état. L’espace élève liste les réussites individuelles.

Les trois autres matières conservent la logique de réussite par chapitre dans cette version.

## Compatibilité des historiques

Les anciennes tentatives mathématiques peuvent contenir des identifiants génériques tels que `math_m04`. Il serait incorrect de répartir ces résultats historiques entre des sous-compétences sans connaître les questions exactes effectivement posées dans chaque tentative. Elles sont donc conservées, mais ne sont pas converties. Les nouvelles tentatives utilisent les nouveaux identifiants thématiques.

Aucun historique n’est supprimé, aucune progression n’est réinitialisée et aucune donnée Supabase n’est modifiée par cette transformation.

## Contrôles effectués

- 255 questions mathématiques parcourues.
- 48 compétences thématiques construites.
- 9 chapitres mathématiques couverts.
- Tous les exercices mathématiques possèdent une taxonomie de thème utilisable.
- Identifiants d’exercices et énoncés conservés.
- Seuils et minimums configurables conservés.
- Examens blancs exclus du calcul.
- Autres matières inchangées.
- Changelog, README, pied de page, manifeste et cache service worker mis à jour vers V13.0.0.

Le contrôle syntaxique JavaScript et le test de l’archive sont effectués séparément. Un test complet dans un navigateur et une vérification de bout en bout avec Supabase restent nécessaires avant mise en production.
