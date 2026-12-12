# Corpus de référence pour le correcteur IA — V16.15.0

## Objectif

Préparer une validation pédagogique contrôlable du correcteur de productions écrites. Le corpus contient **12 réponses simulées** associées à des tâches réellement présentes dans la banque V16.14.0 : planification d'un récit, cohérence/cohésion d'un paragraphe et démarche d'investigation scientifique.

## Contenu

| Domaine | Cas | Variantes couvertes |
|---|---:|---|
| Français — planifier (`fr-redaction-q039`) | 5 | réponse complète, alternative valide, partielle, ordre incohérent, hors sujet |
| Français — cohérence (`fr-redaction-q040`) | 5 | réponse complète, alternative valide, information manquante, référent ambigu, hors sujet |
| Sciences — investigation (`demarche-var02`) | 2 | réponse complète synthétique, protocole incomplet |

Chaque cas comprend un identifiant, la question source, la compétence, une réponse simulée, une ventilation de points par critère, un score attendu provisoire et une justification.

## Résultat de la validation structurelle

- 12 cas chargés ;
- identifiants uniques ;
- champs essentiels présents ;
- valeurs de critères entières et non négatives ;
- score attendu égal à la somme des points attribués aux critères dans chaque cas ;
- matrice CSV générée pour annotation par un enseignant.

Script : `scripts/audit-corpus-correcteur-ia-v16.15.0.py`.
Corpus : `CORPUS_REFERENCE_CORRECTEUR_IA_V16.15.0.json`.
Matrice : `MATRICE_CORPUS_CORRECTEUR_IA_V16.15.0.csv`.

## Ce que ce corpus permet — et ne permet pas

Il fournit une base explicite pour comparer ultérieurement les notes du correcteur aux annotations humaines, notamment sur les paraphrases, les omissions d'information, les référents ambigus et les réponses partiellement correctes.

**Les scores sont des propositions de travail, non des vérités de référence validées.** Les cas doivent être relus et annotés par un enseignant avant tout calcul de précision, rappel, taux d'accord ou décision de mise en production. Le cas de planification dont l'ordre narratif est incohérent, en particulier, mérite une validation humaine du crédit partiel éventuel.

Aucun appel OpenAI n'a été exécuté ; aucune note IA réelle n'a été comparée au corpus. Aucune modification du prompt, de la fonction Supabase, des barèmes des exercices, des seuils de maîtrise, des badges, des profils ou des données de progression n'a été effectuée.

## Limites de couverture

- Le corpus est centré sur les tâches à barème analytique qui bénéficient le plus d'une correction sémantique.
- Les items de néerlandais qui sont de simples traductions ou complétions ont des modalités de réponse et de correction différentes ; ils ne sont pas assimilés à des productions longues.
- L'expression orale (néerlandais) nécessite une évaluation humaine ou un dispositif audio dédié ; une réponse écrite seule ne permet pas de noter la prononciation.
- Les réponses ouvertes de mathématiques avec réponse courte attendue ne sont pas mélangées aux tâches de rédaction longue.

## Préservation

Aucun contenu élève, exercice, corrigé, barème, historique, profil, réglage Supabase/RLS ou règle de progression n'a été modifié dans cette version. Les seuls ajouts sont les fichiers de corpus, de matrice, de rapport et de contrôle reproductible, ainsi que la synchronisation documentaire de version.
