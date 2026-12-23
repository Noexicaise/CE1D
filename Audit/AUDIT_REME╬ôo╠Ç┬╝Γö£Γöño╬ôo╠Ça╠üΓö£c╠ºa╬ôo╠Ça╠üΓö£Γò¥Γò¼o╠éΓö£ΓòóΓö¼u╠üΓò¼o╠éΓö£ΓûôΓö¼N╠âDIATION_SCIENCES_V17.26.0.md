# Audit V17.26.0 — Remédiation adaptative Sciences

## Modification
Ajout d’un bouton dans le rapport parent, sous le tableau de suivi Sciences. Il lance une session de cinq questions maximum dans le chapitre Sciences le plus prioritaire selon `weakChapterCandidates()`.

## Règles de sélection
1. Les chapitres dont les compétences suivies ne sont pas confirmées sont candidats.
2. Les compétences sans résultat récent passent avant les compétences avec résultat.
3. À résultat comparable, la fragilité et la priorité pédagogique du chapitre départagent les candidats.
4. La session est lancée en mode adaptatif ; la difficulté cible continue d’être déterminée par l’historique du chapitre, selon le moteur existant.

## Garde-fous
- Aucun examen blanc ni banque de questions n’est modifié.
- Aucun historique n’est supprimé ou recalculé.
- Si aucune cible n’est disponible, un message est affiché et aucune session n’est lancée.
- Le mécanisme exploite les compétences de chapitre déjà suivies ; il ne prétend pas attribuer officiellement les codes C1–C17.

## Vérifications
- Présence de la fonction et raccordement du bouton contrôlés.
- Syntaxe de tous les scripts JavaScript intégrés contrôlée avec `node --check`.
- Archive ZIP contrôlée après création.
- Non effectué : test navigateur réel, test de persistance multi-profils, Supabase, correcteur IA, déploiement GitHub Pages.
