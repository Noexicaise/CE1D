# Audit — saisie des réponses ouvertes multilignes (V15.93.0)

## Constat
Les questions `type: "text"` étaient rendues avec un élément HTML `<input type="text">`. Cet élément est intrinsèquement monoligne : Entrée ne peut pas y insérer un saut de ligne et Maj+Entrée ne change pas cette limitation. Les questions `type: "written"` utilisaient déjà un `<textarea>`.

## Correction
- Les questions `type: "text"` utilisent désormais un `<textarea rows="4">` avec un libellé et une consigne explicites pour les réponses sur plusieurs lignes.
- Les questions `type: "written"` conservent leur zone de rédaction existante.
- Les questions `type: "numeric"` conservent un champ monoligne adapté à une valeur numérique.
- Aucun gestionnaire `keydown` ne bloque Entrée ou Maj+Entrée sur les zones de réponse.
- Les gestionnaires `input` existants lisent `textarea.value`. `trim()` retire uniquement les espaces et retours en début/fin ; les sauts de ligne internes sont conservés.
- Les brouillons et réponses d'examen stockent la chaîne avec ses sauts de ligne. La réponse complète est fournie au module de correction IA.

## Périmètre et limites
Correction du composant commun utilisé dans les entraînements et examens. Aucun contenu de question, réponse attendue, barème, rubrique, profil, progression existante, configuration Supabase ou règle RLS n'a été modifié.

Validation statique et syntaxique uniquement : aucun test navigateur mobile/desktop, aucune session authentifiée, aucun appel réel au service IA et aucun test d'intégration Supabase n'ont été exécutés. Une vérification manuelle sur iOS et ordinateur reste recommandée pour confirmer le comportement clavier dans les navigateurs réellement utilisés.
