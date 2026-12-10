## V17.12.0 — 10 décembre 2026
Ajustement du score du générateur long de mathématiques : le déficit de domaine est désormais signé, ce qui pénalise aussi les domaines déjà au-dessus de leur cible. Pondération revue à 55 % pour l'équilibre des domaines et 45 % pour les profils de tâches. Une simulation reproductible de 40 tirages confirme la stabilité du livret 1 ; elle montre toutefois que les écarts de domaines ne sont pas entièrement résolus. Voir `AUDIT_GENERATEUR_EXAMENS_MATHS_V17.12.0.md`.

## V17.11.0 — 10 décembre 2026
Correctif du livret 1 des examens blancs de mathématiques : sélection de cinq questions de Nombres sans calculatrice, avec priorité aux barèmes plus légers et filtre strict des politiques de calculatrice. Simulation déterministe de 40 examens ; profils de tâches proches des cibles 2026. Pieds de page imprimables synchronisés. Voir `AUDIT_GENERATEUR_EXAMENS_MATHS_V17.11.0.md`.

## V17.10.0 — 10 décembre 2026
Classification initiale et traçable des profils de tâches pour les 183 questions officielles de mathématiques qui n'en avaient pas. La méthode est fondée sur les consignes et verbes d'action ; elle est explicitement signalée comme une première classification à relire pédagogiquement. Voir `AUDIT_PROFILS_TACHES_MATHS_V17.10.0.md` et la matrice CSV.

## V17.9.0 — 10 décembre 2026
Le pool de secours du livret 1 respecte maintenant lui aussi les exclusions de l'historique. Audit des profils de tâches : 183 questions sur 489 n'ont pas encore de profil explicite et restent classées par défaut en « ressources » jusqu'à revue pédagogique. Voir `AUDIT_SELECTION_PROFILS_TACHES_MATHS_V17.9.0.md`.

## V17.8.0 — 10 décembre 2026\nCorrection d'une répétition possible dans le livret 1 : la question de calcul imposée est désormais soumise aux exclusions de l'historique des deux examens précédents. Rapport : `AUDIT_PASSATION_REPETITIONS_MATHS_V17.8.0.md`.\n\n## V17.7.0 — 10 décembre 2026
Simulation de 100 examens longs et rééquilibrage de la sélection par provenance officielle : cible de composition 2026 ×7, 2025 ×5, 2024 ×4, 2023 ×3, 2022 ×1, complétée par 21 questions originales/non datées. Voir `AUDIT_SIMULATION_GENERATEUR_MATHS_V17.7.0.md`.

## V17.6.0 — 10 décembre 2026
Fiabilisation de la pondération des sources officielles dans le générateur long de mathématiques : les métadonnées de période pédagogique ne suffisent plus à attribuer un rang annuel. Seules les questions dont la provenance officielle est attestée reçoivent la priorité 2026 ×5, 2025 ×4, 2024 ×3, 2023 ×2, 2022 ×1. Voir `AUDIT_PONDERATION_SOURCES_OFFICIELLES_V17.6.0.md`.

## V17.5.0 — 10 décembre 2026
Correctif du classement des questions officielles dans le générateur d’examens blancs de mathématiques. Les questions 2022–2023 utilisent des identifiants de chapitres plutôt que le libellé de domaine Socles attendu par le moteur ; une correspondance explicite évite leur exclusion silencieuse. Les 199 questions officielles 2022–2026 présentes dans la banque sont reconnues. Voir `AUDIT_GENERATEUR_MATHS_DOMAINES_OFFICIELS_V17.5.0.md`.

