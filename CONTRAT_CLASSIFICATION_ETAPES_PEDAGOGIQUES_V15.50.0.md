# Contrat de classification des étapes pédagogiques — V15.50.0

## Objet

Définir les conditions minimales d'attribution d'une étape à un exercice. La difficulté déclarée (1–3), le type technique (QCM, réponse écrite, tableau, construction, etc.) et l'étape pédagogique sont trois dimensions distinctes. Aucune ne doit être déduite automatiquement d'une autre.

## Étapes et critères

| Étape | Intention pédagogique | Indices nécessaires dans la tâche | Ce qui ne suffit pas |
|---|---|---|---|
| `discover` — Découvrir | Faire émerger une notion ou une stratégie avec un guidage explicite | Situation accessible, observation ou manipulation, question d'entrée, aide ou guidage prévu | Une question facile ou un niveau 1 isolé |
| `understand` — Comprendre | Vérifier que l'élève peut expliquer, reconnaître ou représenter la notion | Reformulation, explication d'un lien, reconnaissance d'une propriété, interprétation d'une représentation | Un QCM de restitution simple |
| `practice` — S'entraîner | Stabiliser une procédure ou une connaissance dans des situations proches | Répétition utile, application d'une règle ou procédure déjà enseignée, rétroaction/remédiation | Une difficulté élevée ne transforme pas automatiquement un exercice en transfert |
| `assess` — Vérifier | Mesurer de manière relativement autonome une compétence déjà travaillée | Consigne autonome, critères de réussite explicites, aides réduites, résultat interprétable | Le seul fait qu'un exercice rapporte des points |
| `transfer` — Transférer | Mobiliser une compétence dans une situation nouvelle ou sensiblement différente | Contexte non entraîné à l'identique, choix ou adaptation d'une stratégie, mobilisation de plusieurs indices/connaissances, justification du choix lorsque pertinent | Changer seulement les nombres, noms, objets ou décor ; augmenter la longueur ; passer d'un QCM à une réponse écrite sans changer le raisonnement |

## Règles d'attribution

1. Classer l'intention et la demande cognitive réelle, pas le niveau de difficulté ni le format de réponse.
2. Pour `transfer`, consigner le caractère nouveau de la situation et la stratégie que l'élève doit sélectionner ou adapter.
3. Un exercice peut servir à plusieurs moments d'un parcours, mais son champ `learningStage` principal ne doit contenir qu'une valeur. Les autres usages peuvent être documentés séparément lors d'une évolution ultérieure du modèle.
4. Ne jamais attribuer `transfer` par simple similarité lexicale ou par changement superficiel de contexte.
5. En cas d'ambiguïté, conserver `practice` et soumettre l'item à une revue pédagogique plutôt que de surclasser sa portée.
6. L'étape d'apprentissage ne remplace ni la compétence, ni le domaine, ni le niveau, ni l'éligibilité à un examen.

## Portée de V15.50.0

- La taxonomie globale passe en version 1.1 et rend `transfer` disponible.
- Les 35 parcours de chapitres déclarent les cinq étapes possibles.
- Les 858 questions restent provisoirement en `practice`. Aucun reclassement automatique n'est réalisé, car les données ne permettent pas de prouver de façon fiable l'intention pédagogique de chaque question sans examen du prompt, de la réponse attendue, des aides, des distracteurs et du contexte.
- L'étape `transfer` est donc un statut disponible, pas une couverture déjà acquise.

## Prochaine revue nécessaire

Classer les questions compétence par compétence en examinant au minimum : consigne, support, réponse attendue, explication/corrigé, niveau de guidage et nouveauté du contexte. Les cas limites doivent être signalés pour arbitrage humain. Ne pas modifier le barème ou les points à cette occasion.
