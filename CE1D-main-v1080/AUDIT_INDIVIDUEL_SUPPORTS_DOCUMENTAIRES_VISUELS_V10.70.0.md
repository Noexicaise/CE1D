# Audit individuel des supports documentaires et visuels — Sciences — V10.70.0

## Périmètre et méthode

Contrôle des 163 activités Sciences présentes dans les huit chapitres de la banque V10.69.0, avec un examen ciblé des tâches susceptibles de contribuer aux compétences C9, C10 et C11 de la matrice des Socles V10.65.0. Vérification des objets réellement intégrés aux questions (champs `visual`, `cells`, consignes, réponses et explications), et non du seul libellé de compétence.

Cet audit porte sur la banque d'activités intégrée à l'application. Il ne certifie pas la conformité globale au référentiel officiel ni les supports qui pourraient être utilisés oralement en classe en dehors de l'application.

## Référentiel de contrôle

- **C9** : repérer et noter correctement une information issue d'un écrit scientifique.
- **C10** : repérer et noter une information issue d'un graphique ou d'un tableau.
- **C11** : repérer et noter une information issue d'un schéma, croquis, photo ou document audiovisuel.

## Résultats vérifiés dans la banque

### C9 — Écrits scientifiques

**Diagnostic : couverture insuffisante.** Les activités contrôlées proposent surtout des énoncés courts qui donnent directement les informations nécessaires à la réponse. Je n'ai pas identifié de véritable texte scientifique support, de dossier documentaire, de consigne de recherche dans un écrit, ni de tâche demandant de sélectionner, reformuler et noter des informations à partir d'une source scientifique distincte.

Les réponses rédigées de `environnement-var06`, `environnement-var09` ou `histoire-var11` demandent une explication ou une proposition, mais ne constituent pas en elles-mêmes une lecture d'écrit scientifique : aucun texte-source distinct n'est fourni dans la question.

**Conséquence pédagogique :** le fait de lire une consigne scientifique ne suffit pas à démontrer C9. Il manque une tâche où le document est la source de l'information et où l'élève doit en extraire fidèlement des éléments.

### C10 — Tableaux et graphiques

**Diagnostic : partielle, avec un biais marqué vers les tableaux à compléter et les données déjà énoncées.** Quatre activités de type tableau ont été relevées dans les chapitres Sciences :

| Identifiant | Support réel | Ce que l'élève fait | Limite |
|---|---|---|---|
| `demarche-var08` | Tableau à trois cellules, valeurs 20 °C et 65 °C dans la consigne | Reporte les températures et calcule l'écart | Les données sont fournies en texte ; aucune lecture d'un tableau de résultats préexistant |
| `air-eau-sol-var06` | Tableau à trois cellules, 80 et 20 mL/min fournis dans la consigne | Reporte les volumes et calcule la différence | Pas d'extraction à partir d'un tableau-source ou d'un graphique |
| `environnement-var05` | Tableau à compléter, masses 60, 30 et 30 kg fournies dans la consigne | Calcule les pourcentages | Calcul à partir de valeurs textuelles, sans lecture de représentation déjà construite |
| `histoire-var07` | Tableau à trois cellules, âges 300, 180 et 60 Ma fournis dans la consigne | Classe les valeurs | La consigne annonce une frise, mais la tâche implémentée est un tableau à compléter ; aucune frise graphique n'est intégrée à la question |

Une autre activité, `demarche-q013`, demande de choisir un graphique adapté au suivi de la température dans le temps. Elle vérifie une connaissance sur le choix d'une représentation, mais ne fait pas lire ni interpréter un graphique réel.

**Conclusion C10 :** la banque comporte des exercices de mise en tableau et de traitement de données, mais pas de véritable série de lecture de tableaux de résultats et de graphiques déjà construits. L'élève n'est pas régulièrement amené à lire un titre, des axes, une échelle, une légende, comparer des séries ou décrire une évolution à partir d'un graphique.

### C11 — Schémas, croquis, photos et documents audiovisuels

**Diagnostic : couverture très insuffisante.** Deux questions Sciences possèdent un champ `visual` contenant un SVG intégré :

- `air-eau-sol-var04` : schéma simplifié du cycle de l'eau, avec évaporation et précipitations indiquées. La tâche principale est toutefois de remettre des étapes dans l'ordre ; le schéma fournit un support visuel mais l'élève n'a pas à en extraire plusieurs informations ni à en expliquer les relations.
- `energie-var08` : schéma vectoriel de deux forces opposées, 12 N et 7 N. La question porte sur l'interprétation de la représentation des forces ; c'est un véritable support visuel mobilisé par la tâche.

Aucune autre question de la banque Sciences n'a de champ `visual` ou `image` au niveau de l'activité. Je n'ai pas relevé de photographie, de croquis scientifique, de document audiovisuel ou de série de visuels comparatifs intégrés aux questions contrôlées.

**Conclusion C11 :** deux schémas SVG ne permettent pas de conclure à une couverture suffisante d'une compétence qui englobe plusieurs familles de documents. Le schéma des forces est le cas le plus probant ; le cycle de l'eau est un appui visuel plus limité.

## Synthèse de couverture

| Compétence | Diagnostic | Motif principal |
|---|---|---|
| C9 — écrit scientifique | **Insuffisante** | Pas de texte-source scientifique distinct à exploiter |
| C10 — tableaux et graphiques | **Partielle** | Quatre tableaux à compléter, données fournies dans les consignes ; pas de vrai graphique à lire |
| C11 — supports visuels/audiovisuels | **Insuffisante** | Deux SVG seulement ; aucune photo ou ressource audiovisuelle dans les questions |

## Recommandations hiérarchisées

### Priorité 1 — Créer des tâches authentiques, pas de simples QCM supplémentaires

1. **C9 :** intégrer un court document scientifique accessible (par exemple une fiche d'observation, un extrait documentaire ou deux courts documents complémentaires). Demander de repérer des informations précises, distinguer information explicite et interprétation, noter les données avec leur unité et reformuler sans déformer le sens.
2. **C10 :** fournir un tableau de résultats déjà rempli et un graphique réel. Demander de relever une valeur, comparer deux conditions, identifier une tendance, justifier une conclusion par deux données et repérer une affirmation incompatible avec le document.
3. **C11 :** utiliser plusieurs supports réellement différents : schéma légendé, photographie d'observation, croquis expérimental. Demander d'identifier les éléments, interpréter les relations, comparer le support à un texte ou à des données.

### Priorité 2 — Transformer certains exercices existants

- `histoire-var07` : remplacer ou compléter l'annonce de la frise par une frise visuelle réelle ; demander à l'élève de lire les positions et les dates, plutôt que de classer uniquement des valeurs déjà écrites dans la consigne.
- `demarche-var08` et `air-eau-sol-var06` : conserver les exercices de tableau à compléter, mais les compléter ultérieurement par une tâche distincte de lecture d'un tableau de résultats existant.
- `air-eau-sol-var04` : exploiter davantage le schéma du cycle de l'eau en demandant d'identifier les réservoirs, les transferts et les étapes représentées.
- `energie-var08` : conserver le schéma des forces et enrichir l'interprétation par une comparaison de situations ou une justification à partir des flèches et de leur intensité.

### Priorité 3 — Éviter les fausses couvertures

- Ne pas attribuer C9 à une question simplement parce que sa consigne contient un vocabulaire scientifique.
- Ne pas attribuer C10 à un exercice de calcul dont les données sont uniquement écrites dans la phrase, ni à un QCM qui demande le nom d'un type de graphique.
- Ne pas attribuer C11 à une activité sans support visuel effectivement présenté à l'élève.
- Distinguer « produire ou compléter un tableau » de « lire et interpréter un tableau ».

## Décision pour la suite

Aucune modification de banque n'est appliquée dans cette version. Les identifiants, consignes, réponses, explications, barèmes, priorités et données Supabase sont conservés. La prochaine étape recommandée est de concevoir un petit ensemble de tâches authentiques C9-C11 en réutilisant d'abord les chapitres et supports existants, puis de les auditer avant intégration.

## Limites

L'audit repose sur les supports présents dans les objets de questions de la banque V10.69.0. Il ne permet pas de juger d'éventuels documents papier ou activités menées par un enseignant hors application. Il ne constitue pas une validation officielle par la Fédération Wallonie-Bruxelles.
