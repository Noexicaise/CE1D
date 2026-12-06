# Correctif V10.47.0 — Tuile Sciences en double

## Symptôme observé
L’écran des examens blancs affichait deux cartes Sciences. La première était une ancienne carte générique (« 15 questions · 30 minutes · bilan et corrigé ») ; la seconde était la carte dédiée qui propose l’entraînement de 15 questions et l’examen long de 30 questions.

## Cause
Dans `renderExamChoices()`, `SUBJECT_KEYS.map(...)` produisait une carte générique pour toute matière non traitée explicitement (dont `sci`). Juste après, `cards.push(...)` ajoutait une seconde carte Sciences dédiée.

## Correction
La boucle générique utilise maintenant `SUBJECT_KEYS.filter(k => k !== "sci").map(...)`. La carte Sciences dédiée reste la seule carte pour cette matière. Ses deux formats sont conservés.

## Non-régression et données
- Une seule carte dédiée Sciences est générée dans le code de l’écran des examens.
- Les choix `sci:15` et `sci:30` sont conservés.
- Les cartes Français, Mathématiques, Néerlandais et examen complet CE1D restent inchangées.
- Aucun changement Supabase, aucune migration, aucune modification ni réinitialisation des progressions.
