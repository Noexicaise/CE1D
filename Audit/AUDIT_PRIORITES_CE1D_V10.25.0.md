# Audit des priorités CE1D — V10.25.0

## Objectif

Harmoniser les repères de priorité déjà présents en mathématiques avec les trois autres matières, sans modifier les contenus d’apprentissage, les banques de questions ou les résultats.

## Couverture

| Matière | Chapitres avec priorité | Très haute | Élevée | Importante |
|---|---:|---:|---:|---:|
| Français | 8/8 | 2 | 5 | 1 |
| Mathématiques | 9/9 | 5 | 3 | 1 |
| Sciences | 8/8 | 1 | 5 | 2 |
| Néerlandais | 10/10 | 4 | 6 | 0 |
| **Total** | **35/35** | **12** | **19** | **4** |

## Comportement de l’interface

- La légende des trois niveaux apparaît dans les quatre parcours.
- Chaque carte de chapitre affiche son repère.
- Chaque leçon présente le repère et une justification pédagogique.
- Le filtre « Priorité CE1D » utilise le niveau du chapitre, qui reste stable même si des questions individuelles portent encore la valeur historique `unrated` ou une priorité différente.
- Les niveaux sont définis par matière et par chapitre dans `SUBJECT_PRIORITY` ; les priorités mathématiques historiques restent inchangées.

## Interprétation et prudence

Les priorités sont des **repères pédagogiques indicatifs**, pas un classement officiel de la Fédération Wallonie-Bruxelles. Les pages officielles donnent accès aux questionnaires et guides de correction des sessions précédentes, mais ne publient pas de hiérarchie officielle « très haute / élevée / importante » entre les notions. La priorité traduit donc ici le caractère central, transversal ou structurant de la compétence dans la préparation ; elle ne prédit pas la présence d’une question à l’examen.

Les épreuves CE1D s’appuient sur les compétences décrites dans les référentiels et couvrent quatre disciplines ; les langues modernes comportent une partie écrite et une partie orale. Les ressources officielles permettent de confronter ces repères aux épreuves antérieures.

## Intégrité technique

- Aucun changement des questions, réponses, explications ou banques d’activités.
- Aucun changement des critères de réussite ou de l’audit des compétences.
- Aucun changement du schéma Supabase, aucune migration et aucune remise à zéro.
