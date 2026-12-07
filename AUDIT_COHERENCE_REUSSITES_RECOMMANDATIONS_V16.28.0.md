# Audit cohérence réussites, badges et recommandations — V16.28.0

Date : 07/12/2026

## Périmètre

Audit statique et tests ciblés du code de progression : états de maîtrise, badges de motivation, recommandation du prochain chapitre et lancement de l'entraînement adaptatif. Aucun profil réel ni historique élève n'a été utilisé ou modifié.

## Constat et correction

La fonction `weakChapterCandidates()` renvoyait également les chapitres déjà maîtrisés. L'écran d'accueil masquait généralement ce problème lorsqu'il existait au moins une compétence non maîtrisée, mais `startAdaptive()` conservait un repli vers le premier candidat : si toutes les compétences étaient maîtrisées, l'entraînement adaptatif pouvait donc proposer une compétence déjà confirmée comme si elle était encore fragile.

Correction V16.28.0 :
- Par défaut, `weakChapterCandidates()` exclut les compétences maîtrisées.
- Les chapitres jamais travaillés sont proposés avant les chapitres avec résultats faibles ; ensuite, les scores les plus fragiles passent en premier.
- `startAdaptive()` ne sélectionne plus de compétence maîtrisée en solution de repli.
- Si toutes les compétences suivies sont confirmées, l'élève reçoit un message explicite l'invitant à entretenir ses acquis.
- L'écran d'accueil présente le même état, sans qualifier à tort un chapitre maîtrisé de faiblesse.

Le paramètre explicite `{includeMastered:true}` permet à un appel futur d'inclure volontairement les chapitres maîtrisés, sans être utilisé dans la recommandation courante.

## Distinction des indicateurs

- Les badges de motivation restent des récompenses d'activité/engagement et ne certifient pas une compétence.
- Les compétences maîtrisées continuent de dépendre des règles pédagogiques existantes : seuil configuré, tentatives minimales, diversité des questions et validation humaine si requise.
- Le score d'une séance reste un résultat ponctuel ; il ne remplace pas l'état consolidé de maîtrise.
- Les recommandations sont des propositions de révision, pas une évaluation certificative.

## Tests ciblés

Le script `scripts/audit-coherence-reussites-v16.28.0.js` vérifie les cas suivants :
1. compétence maîtrisée exclue des recommandations par défaut ;
2. compétence maîtrisée incluse uniquement avec l'option explicite ;
3. compétence non commencée prioritaire sur une compétence faible déjà travaillée ;
4. compétence la plus fragile prioritaire parmi les compétences commencées ;
5. liste vide lorsque toutes les compétences sont maîtrisées ;
6. absence de repli vers une compétence maîtrisée dans le lancement adaptatif ;
7. cohérence de l'état vide affiché sur l'accueil.

Résultat : 7/7 contrôles statiques réussis. Vérification syntaxique du service worker et cohérence des métadonnées de version réalisées.

## Limites

Ce contrôle n'est pas un test E2E dans un navigateur. Les parcours multi-profils, la synchronisation Supabase réelle, les badges en conditions d'utilisation prolongée, les recommandations après restauration/synchronisation et l'accessibilité avec lecteur d'écran restent à tester dans une validation fonctionnelle dédiée. Aucun test OpenAI ou Supabase en direct n'a été effectué.
