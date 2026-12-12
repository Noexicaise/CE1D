# Audit espace parent — V16.57.0

## Objectif
Rendre les examens blancs lisibles séparément des entraînements quotidiens, sans modifier les règles de réussite ni le stockage.

## Constat
Les tentatives portent un booléen `exam`. Les examens terminés stockent `percent`, `score`, `total`, `questionCount` et une ventilation `subjects` comportant le nom, les points obtenus, les points possibles et le pourcentage. Les fonctions de statistiques d'entraînement excluent déjà les examens via `getExerciseAttempts`.

## Modification
Un panneau dédié est ajouté à l'espace parent :
- nombre d'examens terminés ;
- moyenne globale pondérée par les points (score cumulé / total cumulé) ;
- résultat du dernier examen et date ;
- meilleur résultat ;
- tableau des résultats par matière, calculés sur les points obtenus et possibles ;
- texte explicatif sur la séparation des examens et des entraînements.

Les anciens examens dépourvus de ventilation par matière ne sont pas rejetés : ils contribuent aux indicateurs globaux, mais ne sont pas inventés dans le tableau par matière.

## Périmètre préservé
- Aucun schéma Supabase modifié.
- Aucun profil, score, historique ou réglage effacé.
- Aucun seuil de maîtrise ou badge modifié.
- Aucun examen blanc requalifié en entraînement.

## Vérifications techniques
- Vérification syntaxique des blocs JavaScript inline.
- Vérification de présence des quatre matières et de la banque de questions.
- Vérification du pied de page de l'application et du rapport imprimable.
- Vérification de cohérence VERSION / README / CHANGELOG.
- Vérification CRC de l'archive ZIP.

## Limites restantes
Le rendu doit encore être testé dans le navigateur avec un profil comprenant plusieurs examens blancs, dont une simulation multi-matières. Les calculs ont été vérifiés statiquement à partir de la structure d'enregistrement ; aucun profil réel n'a été modifié.
