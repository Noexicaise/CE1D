# V17.63.6 — Correctif de cohérence de la production écrite

## Constat

La fonction `buildLongFrenchExam()` sélectionnait déjà la tâche `fr37-redaction-critique-lecture-01` pour l’examen blanc de 40 questions. En revanche, `startFrench95Exam()` filtrait encore les tâches `fr-redaction-q041` à `q047`, puis redistribuait les points de leur grille sur 35 points. Cela créait une incohérence entre la tâche réellement présentée et le barème attendu.

## Correctif

- Sélection explicite de `fr37-redaction-critique-lecture-01` dans le format CE1D 2026.
- Conservation de son barème natif et de ses critères ; aucune redistribution artificielle.
- Vérification que le total annoncé et la somme des critères de la grille valent tous deux 35 points. En cas d’écart, la simulation s’arrête avec un message explicite.
- Les tâches q041–q047 restent disponibles pour l’entraînement indépendant.

## Portée

Aucun contenu de question, corrigé, barème source, audio ou progression n’a été modifié. Seule la sélection et la validation de la tâche dans le générateur de l’examen 2026 ont été corrigées.

## Limites des contrôles

Contrôle statique du code et des références. Pas de test navigateur ni de passation réelle.
