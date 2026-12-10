## V17.12.0 — Rééquilibrage du générateur mathématique
- Le score de domaine utilise désormais un déficit signé : une catégorie au-dessus de sa cible reçoit une pénalité au lieu de simplement perdre son bonus de déficit.
- Pondération ajustée à 55 % pour les domaines et 45 % pour les profils de tâches.
- Simulation déterministe de 40 examens : livret 1 complet dans les 40 tirages ; les répartitions par domaine restent perfectibles et sont documentées sans masquer les écarts.
- Aucun changement au login, Supabase, comptes, badges ou progressions.
- Rapport : `AUDIT_GENERATEUR_EXAMENS_MATHS_V17.12.0.md`.

## V17.11.0 — Générateur d’examens blancs : fiabilisation du livret 1
- Corrige les tirages où le livret 1 ne comportait que quatre questions à cause du plafond estimé et de l’ordre de priorité des critères.
- Priorise les questions de faible barème, puis le rang annuel, tout en maintenant la diversité des chapitres.
- Restreint le pool sans calculatrice aux métadonnées `mental`, `forbidden` et `not-authorized`.
- Simulation déterministe de 40 examens : cinq questions au livret 1 dans les 40 tirages ; aucun dépassement du plafond de 15 % dans cette simulation.
- Répartition moyenne des profils de tâches proche des cibles du guide 2026 ; les écarts de domaines restent identifiés pour une optimisation ultérieure.
- Pieds de page des carnets et bilans imprimables synchronisés en 17.11.0.
- Aucun changement au login, Supabase, comptes, badges ou progressions.
- Rapport : `AUDIT_GENERATEUR_EXAMENS_MATHS_V17.11.0.md`.

## V17.10.0 — Profils de tâches des questions officielles
- Ajout d'un profil `ce1dTaskProfile` à 183 questions officielles de mathématiques auparavant non classées.
- Ajout d'une matrice de traçabilité CSV et d'un rapport précisant la méthode et ses limites.
- Les profils totalisent exactement le barème de chaque question.
- Aucun changement aux comptes, login, Supabase, badges ou progressions.

## V17.9.0 — Exclusions et profils de tâches
- Correction du pool de secours du livret 1 : il utilise désormais le pool filtré par l'historique.
- Audit des profils : 183/489 questions sans `ce1dTaskProfile` explicite ; leur classification par défaut en ressources est signalée comme provisoire.
- Aucun changement au login, Supabase, comptes, badges ou progressions.

## V17.8.0 — Historique des examens et livret 1\n- La question imposée du livret 1 est maintenant choisie depuis le pool tenant compte des exclusions récentes.\n- Évite qu'une question réapparaisse malgré son exclusion par l'historique.\n- Les contraintes Nombres, calculatrice interdite et plafond de points restent inchangées.\n- Aucun changement au login, Supabase, comptes, badges ou progressions.\n\n## V17.7.0 — Simulation et rééquilibrage des examens blancs
- Simulation de 100 examens longs de mathématiques avec le moteur JavaScript réel.
- Ajout d'une cible de représentation par année/source pour éviter l'éviction des sessions 2022 et 2023.
- Répartition cible sur 41 questions : 21 originales/non datées, puis 1 (2022), 3 (2023), 4 (2024), 5 (2025), 7 (2026).
- Maintien de l'équilibrage des domaines, des tâches, des chapitres et des modèles.
- Aucun changement au login, à Supabase, aux comptes, badges ou progressions.
- Rapport : `AUDIT_SIMULATION_GENERATEUR_MATHS_V17.7.0.md`.

## V17.6.0 — Fiabilisation de la pondération des sources
- Priorité annuelle limitée aux questions dont la provenance officielle est attestée (`sourceType`, `officialSource` ou ID officiel).
- Évite qu'un contenu pédagogique général avec `sourcePeriod: 2022-2026` reçoive artificiellement le rang CE1D 2022.
- Inventaire actuel : 204 enregistrements officiels identifiés (2026: 9, 2025: 19, 2024: 72, 2023: 78, 2022: 26).
- Aucun changement au moteur de connexion, à Supabase, aux comptes, badges ou progressions.
- Rapport : `AUDIT_PONDERATION_SOURCES_OFFICIELLES_V17.6.0.md`.

## V17.5.0 — Correctif de classification des domaines officiels dans les examens blancs
- Correction de `mathSocleDomain()` : prise en compte de l’identifiant du chapitre pour classer les questions officielles 2022–2023 et les autres questions sans `socleDomain` explicite.
- Les 199 questions officielles 2022–2026 présentes dans la banque sont reconnues par les quatre domaines du générateur.
- Maintien de l’exclusion `practice-only`. Aucun changement du login, Supabase, des badges ou des progressions.
- Audit : `AUDIT_GENERATEUR_MATHS_DOMAINES_OFFICIELS_V17.5.0.md`.

