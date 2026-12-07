# Simulation de profils élèves fictifs — V16.27.0

## Objectif
Vérifier le comportement réel des fonctions `trackedSkillCompetencies()` et `chapterCompetency()` sur des profils synthétiques, sans lire ni modifier les données d’un élève. Les fonctions sont extraites directement de `index.html` et exécutées dans un contexte Node isolé avec une banque minimale de test.

## Scénarios exécutés

| Profil / cas | Résultat attendu | Résultat observé |
|---|---|---|
| Débutant, scores faibles | Non maîtrisé | Conforme |
| Progression régulière, deux questions distinctes, seuil atteint | Maîtrisé | Conforme |
| Résultats irréguliers, moyenne pondérée sous le seuil | Non maîtrisé | Conforme |
| Répétition de la même question | Diversité insuffisante | Conforme |
| Examens blancs uniquement | Non maîtrisé | Conforme |
| Une seule tentative | À confirmer | Conforme |
| Deux questions distinctes mais moyenne pondérée sous 85 % | Non maîtrisé | Conforme |

**Résultat : 7 scénarios sur 7 réussis.**

## Interprétation
- Les examens blancs ne contribuent pas à la maîtrise des compétences.
- Deux tentatives ne suffisent pas si elles portent sur la même question.
- La pondération favorise les résultats les plus récents.
- Une bonne performance isolée ne valide pas une compétence.

## Périmètre et limites
Ce test couvre les deux fonctions de calcul citées, avec des données synthétiques. Il ne constitue pas un test complet des badges, de l’interface, du stockage local, de la synchronisation Supabase, ni des parcours multi-profils en navigateur. Aucun profil réel ni aucune donnée élève n’a été touché. Aucun test E2E ou test enseignant n’a été réalisé.

## Reproductibilité
Exécuter depuis le dossier `scripts` :

```bash
node simulate-profils-reussite-v16.27.0.js
```
