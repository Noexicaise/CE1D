# Audit des examens blancs — V10.36.0

## Inventaire de la banque actuelle

| Matière | Chapitres | Questions disponibles | Identifiants uniques |
|---|---:|---:|---:|
| Français | 8 | 199 | 199 |
| Mathématiques | 9 | 255 | 255 |
| Sciences | 8 | 151 | 151 |
| Néerlandais | 10 | 226 | 226 |

L’inventaire a été calculé à partir de la structure `DATA` livrée dans cette version. Les identifiants de questions sont présents et uniques à l’intérieur de chaque matière.

## Formats longs et sélection

- **Mathématiques :** 41 questions réparties en 3 livrets (5 + 16 + 20), avec calculatrice interdite au premier livret et autorisée ensuite.
- **Français :** 40 questions en deux blocs de 20 : écoute/récit de fiction, puis dossier informatif/écriture.
- **Sciences :** 30 questions en deux blocs de 20 et 10, soit 100 puis 50 minutes.
- **Néerlandais :** 22 questions en deux blocs : 10 tâches d’audition, 10 de lecture et 2 productions écrites. Le format existait dans le code mais n’était pas proposé dans l’écran de sélection ; il est désormais accessible.

## Répartition des formats et limites de correction

Les banques contiennent plusieurs formats (QCM, réponses numériques/construites, tableaux, associations, mises en ordre, constructions et productions écrites). Les questions `written` de l’examen sont corrigées via une grille d’auto-évaluation cochée par l’élève ; le score correspondant reste déclaratif. La correction IA des productions est facultative et indicative.

Le format long néerlandais ne remplace pas l’expression orale : celle-ci reste une activité distincte qui doit être appréciée par un adulte/enseignant.

## Ce que cet audit ne certifie pas

- L’unicité des identifiants et la cohérence structurelle ne prouvent pas l’exactitude pédagogique de chaque question ou corrigé.
- Les banques sont originales et ne constituent pas une reproduction officielle ni une garantie de prédiction du sujet CE1D.
- Une validation question par question nécessite une relecture humaine, idéalement avec les référentiels et les épreuves officielles sources.
- L’audit ne constitue pas un test complet en navigateur ni une validation externe des durées et niveaux.

Aucun changement du schéma Supabase, aucune migration et aucune réinitialisation de progression. L’application reste en environnement de test.
