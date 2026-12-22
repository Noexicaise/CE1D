# Audit détaillé – production écrite en Français (V17.63.4)

## Périmètre et méthode
Analyse des tâches rédigées du chapitre `redaction`, des sept tâches de production longue référencées `fr-redaction-q041` à `fr-redaction-q047`, de la tâche à 35 points `fr37-redaction-critique-lecture-01` et du code de sélection du générateur d’examen long. Les constats portent sur la banque locale et le code ; aucun test navigateur ni passation élève n’a été réalisé.

## Constat déterminant
Dans V17.63.3, le générateur choisissait une tâche parmi les sept identifiants q041–q047. Ces sept tâches sont chacune notées sur 15 points. Une tâche distincte, `fr37-redaction-critique-lecture-01`, existe pourtant dans la banque et comporte un barème de 35 points réparti sur 16 critères. Elle n’était pas incluse dans l’ensemble `longWritingIds` et ne pouvait donc pas être tirée dans l’examen long.

Cette exclusion expliquait l’écart entre le poids attendu de l’écriture (35 points dans le référentiel d’audit externe) et la simulation qui ne sélectionnait qu’une tâche à 15 points. Le problème n’était donc pas l’absence d’une tâche à 35 points, mais son exclusion du générateur.

## Correctif V17.63.4
Le générateur sélectionne désormais explicitement `fr37-redaction-critique-lecture-01` comme production écrite longue. La tâche est notée sur 35 points et son barème détaillé totalise bien 35 points. Les neuf questions de préparation à l’écriture restent tirées comme auparavant. Les sept tâches q041–q047 restent dans la banque d’entraînement, mais ne sont plus substituées à la production longue de l’examen.

## Contrôle du barème de 35 points
| Domaine du critère | Points |
|---|---:|
| Lisibilité et soin | 1 |
| Genre, destinataire et intention | 5 |
| Avis et argumentation (trois arguments développés) | 9 |
| Cohérence textuelle et organisation | 6 |
| Orthographe | 6 |
| Syntaxe | 5 |
| Ponctuation | 3 |
| **Total** | **35** |

Le total a été recalculé à partir des 16 critères de la grille intégrée : 35/35. La tâche demande un courriel critique adressé à l’auteur, avec un avis et trois arguments en référence à la nouvelle « Le dernier train ».

## Réserves pédagogiques
- La correction rétablit le poids nominal de 35 points dans le générateur, mais ne prouve pas à elle seule que la totalité de l’épreuve atteint exactement 69 points dans toutes les variantes. Le total complet doit être recalculé sur plusieurs passations et comparé au référentiel officiel retenu.
- La tâche de 35 points comporte une part importante de langue (14 points : orthographe, syntaxe, ponctuation). Il faudra vérifier l’adéquation de ces pondérations aux critères officiels de l’année de référence avant de les considérer comme définitives.
- Le sujet repose sur une nouvelle originale fournie dans la consigne ; le support et les questions de lecture du premier bloc doivent rester cohérents avec cette nouvelle lorsque la tâche est utilisée.
- Les tâches q041–q047 sont conservées comme entraînement progressif : leurs barèmes de 15 points ne sont pas modifiés.

## Contrôles effectués
- Banque DATA extraite et analysée : tâche cible unique, type `written`, points déclarés 35.
- Somme des critères de la grille : 35.
- Le code de sélection cible explicitement l’identifiant `fr37-redaction-critique-lecture-01`.
- Version, README, CHANGELOG, footer et cache du service worker synchronisés en 17.63.4.
- Pas de test navigateur, de test sur appareil réel ni de passation chronométrée.
