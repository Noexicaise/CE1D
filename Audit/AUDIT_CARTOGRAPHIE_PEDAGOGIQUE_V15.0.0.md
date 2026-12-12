# Audit de cartographie pédagogique — V15.0.0

Date : 06/12/2026

## 1. Objet

La V14.9.0 proposait une cartographie de compétences et des règles contextuelles. L'audit a montré que certaines compétences restaient trop larges : plusieurs sous-notions distinctes partageaient le même identifiant et pouvaient donc ouvrir une section de cours seulement approximative.

La V15.0.0 ajoute des correspondances explicites question → section pour les chapitres présentant ce risque. La correspondance est déterminée par l'index de la question dans le chapitre, puis vérifiée contre les sections réellement présentes dans le cours.

## 2. Correspondances explicites ajoutées

| Matière | Chapitre | Questions cartographiées | Logique de ciblage |
|---|---|---:|---|
| Français | Grammaire | 23 | Nature/classe, groupes, fonctions, propositions, ponctuation, expansions et relatives |
| Français | Orthographe | 23 | Accords nominaux et verbaux, homophones, participe passé, lexique et relecture |
| Sciences | Vivant | 24 | Organisation, besoins, photosynthèse, reproduction, pollinisation, relations alimentaires et classification |
| Sciences | Énergie | 23 | Sources, transformations, circuits, conducteurs, forces, lumière, transferts thermiques et pression |
| Sciences | Corps humain | 23 | Digestion, absorption, respiration, circulation, élimination, santé, fonctions et locomotion |
| **Total** | **5 chapitres** | **116** | **Ancrages question par question** |

## 3. Contrôles de cohérence

- Les 116 entrées correspondent exactement au nombre de questions de chacun des cinq chapitres.
- Chaque index cible une section existante : aucun index négatif ou supérieur au nombre de sections n'a été détecté.
- Les 716 autres questions conservent les règles de compétence ou de chapitre de la V14.9.0.
- Les sections de cours, les consignes, les réponses attendues, les corrigés et les barèmes ne sont pas modifiés.
- La navigation de remédiation conserve son comportement de repli vers le cours du chapitre.

## 4. Limites et validation pédagogique

Cette cartographie est une amélioration éditoriale fondée sur la lecture des consignes et des intitulés des sections. Elle ne constitue pas une validation par un enseignant. Les questions à réponses construites et les dossiers documentaires complexes doivent encore être vérifiés en situation : une question peut mobiliser plusieurs notions, alors que le lien ouvre nécessairement une section principale.

Les liens restent à tester manuellement dans le navigateur, sur plusieurs exercices par chapitre. En particulier, il faut vérifier le défilement et la mise en évidence visuelle après retour du cours vers l'exercice.

## 5. Fonctionnalités conservées

- 832 questions dans les quatre matières.
- Indices progressifs en deux niveaux.
- Analyse IA facultative des 153 questions disposant d'une grille d'auto-correction, sous réserve du déploiement de la fonction Edge `correct-writing` étendue.
- Correction IA des productions écrites, avec authentification parent et consentement explicite.
- Cartes de réussite harmonisées et correctif de navigation V14.8.1.
- Profils, tentatives, réussites et progression conservés.

## 6. Vérifications techniques

La livraison doit confirmer la validité du JSON embarqué, la syntaxe des scripts JavaScript, l'alignement du pied de page, de `VERSION.txt`, du manifeste et du cache du service worker, ainsi que l'intégrité de l'archive ZIP.

Aucun test réel de l'appel Gemini/Supabase ni test navigateur interactif n'est revendiqué dans cet environnement.
