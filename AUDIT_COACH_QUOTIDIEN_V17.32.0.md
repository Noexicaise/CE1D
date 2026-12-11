# Audit — Coach quotidien V17.32.0

## Fonctionnalités ajoutées
- Carte « Ma séance du jour » dans le tableau « Mon objectif CE1D ».
- Sélection de la matière sur la base des résultats pondérés existants ; une matière non évaluée est priorisée par la logique de performance déjà utilisée.
- Sélection du chapitre le moins travaillé selon les unités d’exercices enregistrées pour cette matière.
- Durée indicative comprise entre 10 et 25 minutes, calculée à partir du volume hebdomadaire configuré.
- Bouton de démarrage ouvrant le chapitre dans l’espace activité.
- Bouton de validation déclarative enregistrant la date, la matière et le chapitre dans `progress.dailyCoach`.
- Une séance validée est marquée comme faite pour la date locale courante ; elle n’accorde aucun point et ne modifie pas les compétences maîtrisées.

## Données et compatibilité
- Aucune nouvelle table ni migration Supabase.
- Données stockées dans l’objet de progression existant et conservées avec le profil actif.
- Les historiques d’examens et résultats d’exercices ne sont pas modifiés.

## Limites / contrôles
- La sélection est une heuristique simple basée sur les résultats disponibles ; elle ne tient pas compte de la fatigue, d’un emploi du temps scolaire réel, ni d’un algorithme de répétition espacée multi-matières.
- La validation de séance est déclarative et ne prouve pas que les activités ont été réalisées jusqu’au bout.
- Contrôle syntaxique JavaScript effectué ; tests navigateur, mobile, synchronisation Supabase et parcours complet non effectués.
- Aucun déploiement GitHub Pages effectué.
