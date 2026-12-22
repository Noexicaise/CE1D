# Audit ciblé Sciences et Néerlandais – V17.64.0

Date : 22/12/2026

## Périmètre et sources

Audit réalisé sur la base de l'application V17.63.15 et des ressources fournies dans `Matières & Épreuves.zip`.

Sources officielles consultées :
- CE1D Sciences 2023 – questionnaire : exercice de classement par organigramme.
- CE1D Sciences 2025 – questionnaire : schématisation d'un circuit électrique à l'aide des symboles conventionnels.
- CE1D Sciences 2026 – questionnaire : lecture et interprétation de schémas scientifiques, tableaux et données.
- CE1D Nederlands 2026 – questionnaire, pages 8 à 10 : grilles d'évaluation de l'expression écrite.

## Sciences

Avant modification : 212 questions réparties dans 8 chapitres.

Après modification : 220 questions. Huit exercices ont été ajoutés et marqués `examEligibility: practice-only` afin de ne pas modifier la composition des examens blancs.

Ajouts :
- Classement de mélanges homogènes et hétérogènes, avec choix du critère et justification.
- Classement des sources d'énergie renouvelables et non renouvelables.
- Classement des animaux vertébrés et invertébrés.
- Lecture et légendage d'un circuit électrique.
- Lecture du cycle de l'eau.
- Légendage du système digestif.
- Identification des étapes du cycle de vie d'une plante à fleurs.
- Mise en ordre d'une investigation expérimentale.

Les nouveaux formats utilisent les interactions déjà prises en charge par l'application : réponse rédigée avec barème, association/légendage et mise en ordre.

Limite conservée : l'application propose ici de la lecture et du légendage de schémas, pas encore un éditeur libre de dessin de circuit avec placement de symboles conventionnels.

## Néerlandais – production écrite

Le chapitre `Schrijven – messages et textes courts` contient 21 productions rédigées. Les 21 grilles ont été harmonisées sur 20 points selon la structure de la grille CE1D 2026 :

- Adéquation de la production : 7 points.
- Organisation de la production : 3 points.
- Ressources lexicales : 5 points.
- Ressources grammaticales : 5 points.

Deux indicateurs incontournables sont présentés séparément :
- au moins 55 mots ;
- respect du sujet et du contexte.

L'autoévaluation applique le plafonnement à 8/20 si l'un de ces deux indicateurs n'est pas coché. Les critères détaillés et les sous-critères permettent une estimation partielle. L'interface rappelle que l'autoévaluation reste indicative et que la correction officielle appartient à l'enseignant.

## Contrôles techniques

- JSON de `DATA` relu et parsé sans erreur.
- Identifiants de questions ajoutées : aucun doublon.
- Questions d'association : nombre d'items, réponses et options cohérents ; chaque association utilise une option distincte.
- Barèmes des 21 productions écrites : somme contrôlée à 20 points.
- Cache Service Worker renouvelé : `cap-ce1d-2027-v17-64-0`.
- `VERSION.txt`, `README.md`, `CHANGELOG.md`, footer et manifeste audio central alignés sur V17.64.0.
- Vérification syntaxique Node.js des trois blocs JavaScript intégrés : OK.

## Fichiers modifiés

- `index.html`
- `service-worker.js`
- `assets/audio/audio-manifest.json`
- `VERSION.txt`
- `README.md`
- `CHANGELOG.md`

Aucun fichier audio, contenu de ressources officielles, ni progression élève n'a été modifié.
