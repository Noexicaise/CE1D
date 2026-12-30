# Audit correction IA — V17.175.0

Date : 30/12/2026  
Base : V17.174.0  
Périmètre : fonction Supabase `correct-writing` et affichage / calcul des corrections IA.

## Défauts corrigés

1. En mode `rubric`, la fonction serveur rejetait toute réponse de moins de trois caractères, même lorsqu’elle était non vide et pouvait démontrer un élément de réponse. Cette limite a été supprimée. Une réponse vide reste refusée.
2. Le serveur supprimait le champ `exclusiveGroup` lors de la normalisation du barème et additionnait les maxima de tous les niveaux alternatifs. Le contrôle serveur pouvait donc rejeter une grille valide ou calculer un score erroné.
3. Le score global recalculé par le serveur additionne maintenant les critères ordinaires et ne retient que le maximum attribué au sein de chaque groupe alternatif, comme `validateRubricFeedback()` côté client.

## Garde-fous conservés

- Authentification parent, origine autorisée et consentement de transmission.
- Vérification du quota facultatif.
- Refus des réponses totalement vides, des barèmes absents ou incohérents et des scores hors barème.
- Les critères absents de la réponse du modèle restent à zéro ; aucun point implicite n’est attribué.
- L’auto-évaluation reste informative et ne remplace pas la note IA.

## Tests réalisés

- Vérification statique des chemins de validation et des contrôles de score.
- Tests unitaires Node.js de la logique de calcul des maxima et points attribués pour groupes alternatifs et critères ordinaires.
- Vérification de syntaxe JavaScript de l’application.
- Vérification de cohérence des versions, du cache service worker et de l’intégrité des archives.

## Limites

La fonction Edge Supabase n’a pas été déployée et l’appel réel à OpenAI n’a pas été exécuté depuis cet environnement. Un test intégré doit être réalisé après déploiement de `supabase/functions/correct-writing/index.ts`.
