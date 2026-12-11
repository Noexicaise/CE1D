# Audit V17.33.0 — Coach adaptatif

## Périmètre
- Réglage des jours disponibles (jours de semaine, valeurs 0 à 6).
- Répartition hebdomadaire sur quatre jours au maximum.
- Réglage déclaratif de l’énergie du jour et réduction indicative de durée (100 %, 75 %, 50 %).
- Jour non disponible : affichage du prochain jour retenu ; actions de séance désactivées.
- Les séances manquées ne sont pas reportées en bloc et ne créent pas de dette de travail.

## Conservation
Les réglages sont ajoutés à `ce1dGoal` et `dailyCoach` dans la progression locale existante. Aucune migration Supabase n’est introduite. Les résultats d’exercices et d’examens ne sont pas modifiés par le réglage de fatigue ou la validation déclarative.

## Limites et contrôles
Contrôle de syntaxe des scripts JavaScript et intégrité ZIP effectués. Pas de test navigateur réel, de test iOS, de test de synchronisation multi-appareils ni de test Supabase dans cet environnement. Aucun déploiement GitHub Pages effectué.

Le planning est une aide d’organisation indicative ; l’énergie est déclarée par l’élève et n’est pas une mesure médicale ou objective.
