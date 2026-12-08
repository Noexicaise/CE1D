# Audit complémentaire C12–C14 — V16.48.0

Date : 8 décembre 2026

## Contrôle de la version actuelle

Les trois compétences sont présentes et placées dans les chapitres pertinents : C12 dans « Le vivant » ; C13 et C14 dans « La démarche scientifique ».

- **C12** : une activité d’association classe six animaux selon deux niveaux de critères observables : colonne vertébrale, puis revêtement ou coquille. Elle entraîne un classement multi-critères, mais ne couvre pas à elle seule toute la diversité des critères biologiques.
- **C13** : une réponse construite met en relation temps et distance dans une situation explicitement à vitesse constante. Elle demande les variables et unités, la description de la relation, la justification de la proportionnalité directe et une condition de validité. Cette activité ne permet pas de généraliser la proportionnalité à toute relation entre variables.
- **C14** : l’activité de construction existante fait placer cinq points sur un repère évolutif. L’échelle verticale est explicitement divisée par dix. Elle vérifie la construction, mais ne demandait pas directement à l’élève de choisir entre un graphique évolutif et un graphique répartitif.

## Modification V16.48.0

Ajout de `demarche-c14-choisir-graphique` : deux situations sont associées à la représentation adaptée. Une série temporelle de températures relève d’un graphique évolutif ; des effectifs répartis en catégories (moyens de transport) relèvent d’un graphique répartitif, ici un diagramme en barres. L’activité est notée sur 2 points et reste une activité originale.

Le duo d’activités C14 couvre maintenant le choix de représentation et la construction d’un graphique évolutif. Il ne prétend pas entraîner la construction complète de tous les types de graphiques répartitifs.

## Contrôles effectués

- JSON intégré à `index.html` : parsing réussi.
- Identifiant de question : unique.
- Appariements attendus : deux situations, deux types de graphiques distincts.
- Comptage sciences : 178 questions (28 démarche, 25 vivant ; autres chapitres inchangés).
- Aucun changement des questions C12/C13, des scores historiques, de la progression ou de Supabase/RLS.
- Archive ZIP : `testzip()` sans erreur.

## Limites

Pas de test complet navigateur, de test sur appareil mobile réel, de validation par enseignant, ni de test de correction IA/Supabase en direct. Le projet n’est pas déployé en production.
