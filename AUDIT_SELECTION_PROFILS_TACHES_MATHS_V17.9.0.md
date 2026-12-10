# Audit de sélection du livret 1 et profils de tâches — V17.9.0

Date : 10 décembre 2026  
Base : V17.8.0

## Correctif du pool de secours

Le premier livret sélectionnait normalement ses questions depuis `source`, qui applique les exclusions des examens précédents. Toutefois, si le premier choix produisait moins de cinq questions, le pool de secours utilisait `all`, ce qui pouvait réintroduire une question explicitement exclue.

Le pool de secours utilise désormais `source` également. Les exclusions récentes sont donc respectées dans la sélection principale comme dans le mécanisme de secours.

## Audit des profils de tâches

Sur les 489 questions de mathématiques :
- 306 questions ont un profil `ce1dTaskProfile` explicite ;
- 183 n'en ont pas.
- Les profils explicites totalisent 563 points : ressources 310, tâches simples 105, tâches complexes 97, justification 51.

Pour les questions sans profil explicite, le moteur les classe actuellement par défaut dans `resources`. Cette règle de repli évite de perdre des points dans le calcul, mais elle peut surévaluer artificiellement la part des tâches de restitution/ressources. Elle ne doit pas être interprétée comme une classification pédagogique validée.

## Décision

Ce correctif ne réétiquette pas automatiquement les 183 questions manquantes : une classification erronée aurait un effet direct sur la composition des examens blancs. Un audit question par question est nécessaire pour attribuer ressources, tâches simples, complexes et justification en fonction de l'action réellement demandée à l'élève.

## Contrôles et limites

- Contrôle statique du pool principal et du pool de secours.
- Vérification syntaxique JavaScript.
- Aucun test navigateur réel, aucun appel Supabase ou OpenAI.
- Aucun changement au login, aux comptes, badges ou progressions.
