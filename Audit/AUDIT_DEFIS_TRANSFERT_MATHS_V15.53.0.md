# Audit des défis de transfert en mathématiques — V15.53.0

Date : 7 décembre 2026  
Base : V15.52.0  
Périmètre : neuf chapitres mathématiques.

## Décision pédagogique

Neuf défis dédiés ont été créés. Chaque situation oblige à sélectionner une stratégie et à relier des informations de contexte à une ou plusieurs notions. La réponse attendue ne se réduit pas à appliquer une opération explicitement nommée dans l'énoncé.

| Chapitre | Défi | Mobilisation attendue |
|---|---|---|
| Nombres | Organiser une collecte | PGCD, partage maximal et vérification |
| Calcul | Comparer deux offres | Expressions, seuil de bascule et vérification de cas voisins |
| Algèbre | Préparer des rangées | Recherche systématique de facteurs sous contraintes |
| Géométrie | Vérifier un plan de rampe | Modélisation, Pythagore et décision sous contrainte |
| Solides | Choisir un emballage | Dimensions, capacité et comparaison d'organisations |
| Grandeurs | Adapter une recette et son budget | Proportionnalité, arrondi d'achat et coût total |
| Fractions | Répartir des portions restantes | Dénominateur commun, complément et comparaison |
| Données | Choisir un horaire à partir de données | Moyenne, médiane et interprétation de valeur atypique |
| Probabilités | Évaluer un jeu équitable | Probabilités pondérées, espérance et décision économique |

## Modalités dans l'application

- Le bouton « Transférer » ouvre le défi correspondant au chapitre.
- L'élève rédige librement sa démarche.
- Une correction indicative et une liste de critères sont accessibles après sa tentative.
- La zone de réponse n'est pas sauvegardée et ne déclenche pas d'appel IA.
- Les défis ne génèrent aucun point et ne modifient ni les réussites ni les indicateurs de maîtrise.

## Revue de cohérence et limites

Les neuf activités couvrent des domaines distincts et exigent un choix de méthode, une modélisation ou une interprétation. La difficulté mathématique est volontairement accessible au niveau CE1D, mais certaines situations (espérance, inéquation, PGCD) doivent être alignées avec la progression effectivement enseignée. Les corrigés sont des démarches possibles, pas les seules formulations recevables.

**Point de vigilance détecté pendant la conception :** le défi d'algèbre accepte deux organisations orientées (12 rangées de 13 sièges ou 13 rangées de 12 sièges). Cette distinction doit être conservée dans la correction.

## Contrôles

- 9/9 chapitres avec défi, consigne, correction et au moins quatre critères.
- Aucun défi n'est relié au système de points ou de réussites.
- Les 281 questions mathématiques existantes restent inchangées.
- Syntaxe JavaScript vérifiée avec `node --check` sur les scripts extraits.
- Archive ZIP vérifiée.
- Aucun test navigateur réel, aucun appel OpenAI ou Supabase.
