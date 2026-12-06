# Correctifs ciblés des réussites – V12.8.0

## Changements appliqués

1. **Badge « Belle moyenne »** renommé « 80 % de moyenne sur 5 exercices ». Sa description précise que la moyenne est globale, toutes matières confondues.
2. **Badge « Prêt pour le CE1D »** renommé « Bon résultat à un examen blanc ». Sa description précise qu'un résultat ponctuel à 80 % ne certifie pas une préparation complète.
3. **« Toujours mieux »** : les examens blancs sont désormais triés chronologiquement avant comparaison du premier et du dernier résultat.
4. **« Solide comme un roc »** : les dix dernières tentatives sont désormais sélectionnées après tri chronologique explicite, au lieu de dépendre de l'ordre de stockage.
5. **Sens de la réussite pédagogique** : le message affiché en l'absence de réussite explique désormais que le seuil reflète les résultats récents des entraînements, et non une certification officielle ou la maîtrise exhaustive de chaque aspect.
6. **Néerlandais – chapitre `schrijven`** : le titre « Schrijven en spreken » est remplacé par « Schrijven – phrases et documents simples ». La prise de parole réelle est déjà traitée séparément dans le chapitre `spreken`, qui requiert une validation humaine.

## Éléments volontairement inchangés

- Seuils configurables de 75 % / 85 %.
- Minimum de 2 ou 3 tentatives.
- Règles de pondération des trois dernières tentatives dans `chapterCompetency()`.
- Badges personnalisés et historique de progression.
- Critères et identifiants des chapitres, sauf le libellé visible du chapitre `schrijven`.
- Configuration et données Supabase.

## Vérifications

- Syntaxe JavaScript du script principal contrôlée avec `node --check`.
- Les fonctions de progression et de synchronisation Supabase n'ont pas été réécrites.
- Le ZIP a été vérifié après création.
- Pas de test navigateur réel effectué dans cette livraison.
