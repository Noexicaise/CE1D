# Audit des badges — V16.59.0

## Inventaire de V16.58.0
L'analyse du générateur de réussites `renderStudentFeatures()` a identifié 51 appels de création de badges intégrés. Le précédent compte annoncé de 50 était donc inexact. Les badges personnalisés créés par le parent sont distincts de cette collection intégrée.

## Points vérifiés
- Les compteurs de questions sont calculés à partir des réponses individuelles enregistrées (`getExerciseResultUnits`), et non du nombre brut de sessions.
- Les résultats d'examens blancs sont séparés des entraînements (`getExerciseAttempts` exclut les tentatives marquées `exam`).
- Les badges de maîtrise s'appuient sur les critères de confirmation des chapitres/compétences déjà utilisés dans l'espace parent.
- Les badges de résultats récents ou de progression peuvent évoluer après de nouvelles tentatives, car ils sont recalculés à partir des données actuelles. Ils ne constituent pas une certification officielle.
- Les activités utilisées pour les badges de régularité combinent les sessions de révision et les tentatives enregistrées.

## Anomalies corrigées
1. Le badge « Sans abandon » récompensait en réalité le travail dans 10 chapitres. Le nom suggérait une mesure d'abandon qui n'était pas calculée. Il a été retiré pour ramener la collection intégrée à 50 badges sans créer un doublon artificiel.
2. « Une semaine bien remplie » testait cinq jours actifs sur toute la période, sans contrainte de semaine. Il teste désormais cinq jours distincts au cours d'une même semaine.
3. Le calcul du regroupement hebdomadaire est partagé entre les badges à 4 et 5 jours, pour éviter deux implémentations divergentes.

## Limites / points non modifiés
- Les badges sont recalculés à partir de l'état courant ; certains badges liés aux résultats récents ou à une progression relative peuvent ne plus être affichés comme obtenus après de nouvelles tentatives. Une éventuelle conservation permanente des badges débloqués demanderait une décision fonctionnelle et un mécanisme d'historisation séparé.
- Aucun mécanisme de révocation ou de persistance d'attribution n'a été changé dans cette version.
- Les badges personnalisés du parent restent configurables et ne sont pas inclus dans le compte des 50 badges intégrés.
- Les tests avec des profils réels et les tests visuels dans le navigateur restent à effectuer.

## Préservation
Aucun score, historique, profil, paramètre de badge personnalisé ou donnée Supabase n'a été effacé. Aucun schéma Supabase modifié.
