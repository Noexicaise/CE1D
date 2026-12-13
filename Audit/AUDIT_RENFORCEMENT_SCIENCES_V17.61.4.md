# Audit de renforcement des sciences — V17.61.4

## Périmètre

Analyse des chapitres « Matière, mélanges et transformations », « Énergie » et « L’air, l’eau et le sol », à partir de la banque intégrée et des audits historiques présents dans le projet. Ajout non destructif de quatre missions documentaires.

## Constat et décisions

- **Air, eau et sol :** le chapitre disposait déjà d’activités sur les propriétés de l’air, le cycle de l’eau, la perméabilité, l’infiltration, l’érosion et les constituants du sol. Les audits antérieurs signalaient encore une couverture à confirmer pour le bulletin météo, les couches du sol, les roches et les effets du gel. Une mission porte désormais sur la météo et l’évaporation ; une autre sur le profil du sol, le classement descriptif des roches et l’altération/érosion.
- **Matière :** les 25 activités couvraient déjà les états, changements d’état, mélanges, séparations, transformations physiques/chimiques et une première mesure de masse volumique. Une nouvelle mission relie explicitement masse, volume, unités et prévision de flottabilité à partir d’un tableau.
- **Énergie :** le chapitre comportait déjà des tâches sur les sources, circuits, forces, chaleur, lumière et son. Une activité supplémentaire renforce la propagation de la lumière et la formation des ombres à partir de données comparatives.

## Ajouts

| Identifiant | Chapitre | Compétences ciblées | Points |
|---|---|---|---:|
| `sci-mission-meteo-evaporation-001` | Air, eau et sol | C9, C10, C13, C15, C17 | 6 |
| `sci-mission-sol-roches-001` | Air, eau et sol | C6, C9, C12, C17 | 6 |
| `sci-mission-masse-volumique-002` | Matière | C7, C8, C9, C13, C17 | 6 |
| `sci-mission-ombre-lumiere-001` | Énergie | C9, C10, C13, C17 | 5 |

Les correspondances C1-C17 sont des rattachements pédagogiques proposés par Cap CE1D ; elles ne doivent pas être présentées comme des codes officiels attribués à chaque question dans les guides de correction.

## Limites et suite

Cette évolution ne constitue pas une validation complète de l’ensemble des savoirs des Socles. Les notions de roches sont abordées par caractères observables, sans identification minéralogique avancée. La prévision de flottabilité est volontairement formulée avec prudence lorsque la masse volumique est égale à celle de l’eau. Les 4 activités nouvelles totalisent 23 points. Le contrôle d’unicité global a également révélé deux doublons préexistants dans la banque (`demarche-q002` et `vivant-q002`), déjà présents avant cette livraison ; ils ont été laissés intacts pour préserver les identifiants et progressions. Les quatre nouveaux identifiants sont uniques. Aucun test navigateur E2E, aucune validation enseignante, aucun test live IA/Supabase.
