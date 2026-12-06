# Audit de granularité – Organisation et cohérence des textes – V13.5.0

## Périmètre

Le chapitre `organisation` comporte 15 exercices : 12 QCM, un exercice à réponse courte et deux productions écrites courtes avec barème. Il traite de la structure des textes, des organisateurs logiques et temporels, de la progression thématique, des reprises et de la présentation du dialogue.

## Répartition retenue

| Compétence | Exercices | Nombre |
|---|---|---:|
| Identifier la structure et le genre du texte | q001, q005, q006, q011, q013 | 5 |
| Comprendre les relations logiques et temporelles | q002, q004, q007, q009, q010, q012 | 6 |
| Assurer la cohésion et la progression du texte | q003, q008, q014, q015 | 4 |

Les identifiants complets d'origine `fr-organisation-q...` sont conservés dans `taxonomy.id`; l'ancien identifiant de compétence générique est conservé dans `competencySourceId`. Chaque question est affectée à une seule compétence principale.

## Articulation avec les autres chapitres

- **Lecture** : le chapitre lecture évalue la compréhension du sens d'un texte ou d'un dossier ; organisation cible davantage les mécanismes de structure, de progression et de cohésion. Quelques notions sont naturellement communes, mais les tâches ne sont pas interchangeables.
- **Production écrite** : le chapitre rédaction demande de planifier et de produire un texte complet. Organisation isole des outils linguistiques et textuels qui peuvent être réinvestis dans ces productions.
- Les exercices q012 et q015 sont des réponses construites courtes ; ils restent dans ce chapitre et ne sont pas comptés comme productions longues.

## Correction IA des écrits : précision importante

Cap CE1D possède bien un module de correction IA pour les réponses écrites en français et en néerlandais. Il transmet, après confirmation explicite, la consigne, le barème et la réponse à la fonction Supabase `correct-writing`, qui appelle Google Gemini. Le retour peut comprendre une appréciation générale, des points forts, des améliorations, un conseil, des commentaires par critère, des corrections ciblées et un score indicatif. Une session parent authentifiée est requise. L'interface affiche un avertissement de confidentialité et rappelle que le score est indicatif.

**Limite de l'intégration actuelle :** le score suggéré par l'IA et ses commentaires ne sont pas automatiquement enregistrés dans la tentative ni utilisés pour calculer les réussites par compétence. Le score de l'exercice écrit enregistré dans la tentative provient actuellement de la grille critériée cochée par l'élève. La correction IA constitue donc une aide formative complémentaire, et non une note intégrée au moteur de réussite. Ce point devra être traité séparément si l'on souhaite une intégration complète, avec validation explicite et traçabilité, sans laisser l'IA décider seule de la réussite certificative.

## Calcul des réussites

Le suivi par compétence est activé pour ce chapitre. Il repose sur les trois dernières tentatives non-examen dans lesquelles la compétence a réellement été évaluée, pondérées 1, 2 et 3. Les seuils de 75 % / 85 % et les minima de 2 / 3 tentatives restent configurables au niveau du chapitre et s'appliquent à chaque compétence. Le chapitre n'est confirmé que si toutes les compétences sont confirmées. Les anciennes tentatives génériques sont conservées sans répartition rétroactive arbitraire.

## Conclusion et limites

La répartition en trois compétences de 4 à 6 exercices permet un suivi plus lisible sans sur-segmenter les notions. Elle organise les résultats des exercices actuels ; elle ne constitue pas à elle seule une validation exhaustive de la couverture du référentiel CE1D. La qualité de la production autonome reste principalement travaillée et évaluée dans le chapitre `redaction`, où la grille, la correction IA formative et la validation adulte doivent être distinguées.
