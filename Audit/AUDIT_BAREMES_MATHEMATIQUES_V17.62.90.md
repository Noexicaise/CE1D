# Audit structurel des barèmes de mathématiques — V17.62.90

## Périmètre

Contrôle des 44 entrées du fichier `validation/audit-detaille-baremes-mathematiques-v15.39.0.csv`. Le script reproductible est `scripts/audit-baremes-maths-v17.62.90.py`; les résultats détaillés sont dans `Audit/RESULTATS_AUDIT_BAREMES_MATHS_V17.62.90.csv`.

## Résultats

- 44 barèmes analysés.
- 0 anomalie structurelle sur la somme des points : le total des critères correspond au total annoncé pour chaque question.
- 0 anomalie sur le nombre de critères détectés par rapport au nombre déclaré.
- Les 44 entrées sont marquées pour une revue humaine : cohérence mathématique, caractère observable des critères, acceptation des démarches équivalentes et attribution des points partiels ne peuvent pas être certifiés par une simple analyse syntaxique.
- Les entrées dont l'éligibilité à l'examen est « non renseignée » restent à clarifier ; elles ne sont pas déclarées éligibles par cet audit.

## Interprétation et limites

Cet audit vérifie la cohérence arithmétique et la structure des barèmes, pas la justesse pédagogique de chaque corrigé. Il ne modifie aucun barème et n'attribue pas automatiquement de points partiels. Un critère qui regroupe plusieurs opérations doit être relu pour déterminer si ses sous-étapes méritent une ventilation explicite, en respectant le total officiel ou pédagogique de la question.

## Recommandations

1. Compléter l'éligibilité des questions encore non renseignées avant leur inclusion dans un examen blanc.
2. Revoir humainement les critères composites et les termes vagues afin de définir des indices de réussite observables.
3. N'activer les points partiels que lorsqu'un barème explicite décrit les étapes valorisables.
4. Rejouer le script après toute modification de la matrice.

Aucun exercice, corrigé, barème, identifiant élève, MP3 ou manifeste audio n'a été modifié dans cette version.
