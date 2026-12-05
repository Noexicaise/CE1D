# Correctif d’accès aux mathématiques — V10.42.0

## Symptôme

Dans la V10.41.0, l’ouverture du parcours de mathématiques échouait. Le français, les sciences et le néerlandais n’étaient pas affectés par ce défaut précis.

## Cause racine

`priorityForChapter(subject, chapterId)` exécutait `mathPriority(chapterId)` lorsque `subject === 'math'`. Aucune fonction `mathPriority` n’était déclarée. La table de priorités existante s’appelle `MATH_PRIORITY`.

`renderChapterFilters()` appelle `priorityForChapter()` pour construire la liste des priorités disponibles. L’exception JavaScript survenait donc avant l’affichage des chapitres mathématiques. `renderChapterCards()` et l’audit transversal utilisaient également cette fonction.

## Correction

- Remplacement de l’appel inexistant par `MATH_PRIORITY[chapterId]`.
- Ajout d’une valeur de repli cohérente avec les autres matières si un chapitre n’a pas d’entrée dans la table.
- Mise à jour du numéro de version dans le pied de page, `VERSION.txt`, `manifest.webmanifest` et du cache du service worker.
- README et CHANGELOG complétés en tête ; les entrées historiques existantes sont conservées.

## Vérifications

- Un seul appel à `mathPriority(` existait ; il a été supprimé.
- Les neuf identifiants de chapitres mathématiques ont une entrée dans `MATH_PRIORITY` (ou bénéficient du repli).
- Les quatre clés de matières sont présentes dans `DATA`, `LABELS` et `ICONS`.
- Syntaxe JavaScript des blocs intégrés, JSON du manifeste, cohérence des versions et intégrité de l’archive vérifiés.

Les vérifications statiques ne remplacent pas un test complet dans un navigateur réel. Aucun changement de Supabase, aucune migration, aucune modification des données de progression.
