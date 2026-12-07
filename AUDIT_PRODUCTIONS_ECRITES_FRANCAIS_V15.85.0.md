# Audit des productions écrites longues en français — V15.85.0

## Périmètre

Relecture ciblée des 14 productions écrites longues du chapitre `redaction`, de leurs consignes, réponses de référence, grilles analytiques et explications pédagogiques. Les 14 tâches comprennent les textes argumentatifs, récits, messages, textes informatifs, lettres, paragraphes explicatifs, critiques, consignes et activités de révision/synthèse.

## Constats principaux

### 1. Consignes de longueur non reliées explicitement aux critères

Trois consignes imposaient une longueur chiffrée, mais leurs grilles ne permettaient pas de vérifier explicitement cette contrainte :
- `fr-redaction-q021` : 120 à 150 mots ;
- `fr-redaction-q022` : 100 à 130 mots ;
- `fr-redaction-q029` : 100 à 130 mots.

Le respect de la longueur est désormais intégré au critère d'organisation correspondant, sans créer de points supplémentaires ni modifier le total des questions (13, 13 et 10 points). Cela évite de modifier la pondération globale et rend la consigne effectivement évaluable. La longueur ne doit pas devenir une pénalité automatique disproportionnée : le critère doit être apprécié avec mesure, en tenant compte de la possibilité réelle d'évaluer le contenu et l'organisation.

### 2. Séparation des dimensions de la rédaction

Les grilles ont été relues selon les dimensions suivantes : adéquation à la tâche et au destinataire, contenu, développement des idées, progression narrative ou logique, organisation, cohésion, ressources linguistiques, orthographe et présentation. Les critères existants distinguent généralement ces dimensions ; aucune modification supplémentaire n'a été appliquée lorsque le critère était suffisamment explicite.

### 3. Activité de révision `fr-redaction-q034`

La réponse de référence confirme les trois opérations attendues : remplacer les répétitions de « la bibliothèque » par une reprise pronominale, remplacer « pourtant » par une liaison additive (ou supprimer le connecteur) et accorder « les activités sont ». La formulation de la consigne et la grille sont cohérentes. Aucun changement n'était nécessaire.

### 4. Synthèse `fr-redaction-q035`

Le barème distingue la reprise des avantages, la mention d'une limite, la concision/cohérence et la langue. La consigne interdit l'ajout d'information nouvelle ; la réponse de référence respecte cette contrainte. Pas de changement nécessaire.

## Changements V15.85.0

- Les critères d'organisation de q021, q022 et q029 intègrent explicitement les fourchettes de mots prescrites.
- Les explications pédagogiques de ces trois tâches rappellent la longueur attendue.
- Aucun prompt, exemple de réponse, identifiant, maximum de points ou compétence n'a été modifié.
- Les autres 11 productions longues du chapitre ont été conservées après revue ciblée.

## Contrôles

- 14 productions longues inventoriées ; 14 grilles présentes.
- Somme des points de chaque grille égale au maximum de sa question.
- Trois consignes à longueur chiffrée désormais représentées dans les critères.
- Identifiants de questions conservés.
- Les parcours de correction IA et la validation obligatoire en examen blanc ne sont pas modifiés.
- Métadonnées de version et cache de service worker synchronisés.

## Limites

Audit statique du contenu et des grilles. Aucun test navigateur, appel réel à OpenAI, test Supabase authentifié ou comparaison de notes IA avec des corrections humaines n'a été effectué. La pondération pratique d'un dépassement ou d'une insuffisance de longueur devra être validée sur des copies étalons par un enseignant ; l'IA ne doit pas inventer une pénalité fixe non prévue par la grille.

## Périmètre préservé

Aucune donnée de profil/progression, aucun paramètre Supabase/RLS, aucune clé ou configuration du modèle et aucune autre matière n'ont été modifiés.
