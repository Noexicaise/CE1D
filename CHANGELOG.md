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

