# Audit de qualité des barèmes à réponse construite — V15.38.0

## Périmètre
- 175 questions à réponse construite.
- 626 critères.
- Français : 24 questions / 106 critères.
- Mathématiques : 44 / 156.
- Sciences : 39 / 170.
- Néerlandais : 68 / 194.

## Contrôles structurels
- Somme des points des critères égale au total de la question : 175/175.
- Critères à points positifs : contrôlés par l'audit existant.
- Le contrôle des barèmes et du contrat IA ne détecte aucune anomalie.
- Les critères sont identifiés de façon déterministe par le backend lorsqu'un identifiant explicite n'est pas fourni.

## Constat pédagogique ciblé
Les 15 questions `spreken-q011` à `spreken-q025` de production orale en néerlandais utilisaient le même critère générique, quel que soit le contenu de la question. Un critère de ce type ne permettait pas de vérifier explicitement si la réponse répondait à la question posée.

Ces 15 critères ont été précisés individuellement :
- information attendue selon la question ;
- acceptation de réponses sémantiquement équivalentes ;
- tolérance aux erreurs mineures qui ne gênent pas la compréhension ;
- maintien du niveau simple attendu, sans exiger une phrase modèle exacte.

## Indicateurs exploratoires
- 42 critères font moins de 25 caractères.
- 105 critères contiennent un terme d'appréciation comme « correct », « pertinent », « cohérent », « adéquat », « approprié », « clair » ou « complet ».

Ces indicateurs ne sont pas des anomalies en soi. Ils signalent des critères à examiner au cas par cas : certains sont précisés par la question, le corrigé ou le contexte. Aucun remplacement automatique n'a été appliqué aux 611 autres critères, afin de ne pas inventer des exigences absentes du référentiel.

## Validation
- Audit ciblé des 15 critères néerlandais : 62/62 contrôles réussis.
- Audit global des barèmes : 175 questions / 626 critères, aucune anomalie structurelle.
- Contrat IA : aucune anomalie.
- Aucun appel API OpenAI/Supabase ; aucune correction réelle ; pas de test navigateur ou E2E.

## Limites
Cet audit statique n'est pas une validation par un enseignant et ne mesure pas la qualité réelle des notes générées par le modèle. Les critères qui restent généraux ou composites devront être revus dans une prochaine passe, matière par matière.
