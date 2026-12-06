# Audit détaillé – Matière, mélanges et transformations – V10.93.0

## Périmètre et méthode

Relecture des 23 activités du chapitre `matiere` dans la version 10.92.0, avec inspection des consignes, réponses attendues, explications, barèmes, formats et théorie associée. Cet audit est une analyse pédagogique de la banque présente dans l’application ; il ne constitue pas à lui seul une validation officielle de conformité au référentiel.

## Inventaire vérifié

- 23 activités, 23 identifiants distincts.
- 15 QCM (`matiere-q001` à `matiere-q015`).
- 8 activités variées : 1 association, 1 choix multiple, 2 réponses courtes, 3 réponses rédigées et 1 mise en ordre.
- Difficultés déclarées : 9 niveau 1, 11 niveau 2, 3 niveau 3.

## Analyse des contenus

### 1. États et changements d’état

Les questions `q001`, `q004`, `q005`, `q006`, `q009`, `q012` et `var01` couvrent les états, la fusion, la solidification, la vaporisation et la condensation. La répétition autour des changements d’état est utile pour la mémorisation, mais elle est très concentrée en QCM. `q004` (buée) et `q012` (définition de la condensation) évaluent en partie la même notion, l’une en contexte et l’autre par définition.

**À améliorer :** distinguer plus explicitement vaporisation par évaporation et par ébullition, si cette distinction est attendue dans le cours effectivement suivi. Le chapitre ne propose pas de situation de lecture d’une courbe de température pendant un changement d’état.

### 2. Mélanges et dissolution

`q002`, `q008`, `q010`, `q013` et `var04` traitent des mélanges, de la dissolution, de la densité relative et de la distinction homogène/hétérogène. `var04` est une bonne activité d’observation et de classification : elle fait correctement distinguer transparence, homogénéité et pureté. Elle évite notamment l’erreur selon laquelle l’eau salée serait un corps pur.

**À améliorer :** la théorie du chapitre est trop courte pour soutenir toutes les questions. Elle ne développe pas la dissolution, la différence entre mélange homogène et corps pur, la densité, ni les conditions dans lesquelles deux liquides sont miscibles. Pourtant `q013` demande une explication qui combine densité et non-miscibilité. La formule de masse volumique n’est pas introduite alors que `var03` demande un calcul.

### 3. Techniques de séparation

`q007`, `q011`, `q014`, `var05`, `var06` et `var08` couvrent filtration, aimantation, évaporation, décantation et choix d’une méthode. Les formats sont plus variés et les situations de transfert sont pertinentes.

**Point de vigilance sur `matiere-var06` :** l’ordre attendu est codé `[3,2,1,0]`, soit papier filtre, récipient sous l’entonnoir, versement, récupération. Les deux premières opérations peuvent raisonnablement être réalisées dans l’ordre inverse selon l’installation. La consigne « Remets dans l’ordre » impose donc une séquence unique alors que la situation ne la justifie pas clairement. Il faut soit préciser la procédure de montage attendue, soit accepter les deux ordres initiaux, soit remplacer le classement par une identification des étapes.

`var05` propose de décanter puis filtrer pour eau+sable. C’est acceptable comme méthode prudente, mais la filtration seule suffit déjà à séparer le sable de l’eau ; la consigne pourrait demander une méthode simple plutôt qu’une séquence présentée comme nécessaire.

### 4. Transformations physiques et chimiques

`q015` et `var02` introduisent la formation de nouvelles substances et des indices observables. L’explication de `var02` apporte une nuance scientifique importante : un dégagement gazeux ou un changement de couleur est un indice, pas une preuve isolée.

**À améliorer :** les indices sont identifiés mais pas réellement exploités dans une situation expérimentale contextualisée. Une activité devrait demander de comparer observations avant/après et de distinguer changement physique et transformation chimique, sans conclure sur un seul indice.

### 5. Mesure et raisonnement quantitatif

`var03` demande de calculer une masse volumique à partir de 200 g et 100 mL. Le résultat 2 g/mL est correct. Toutefois, l’activité est une réponse numérique très isolée : la formule et les unités ne figurent pas dans la théorie. Le contexte ne permet pas non plus de discuter la signification du résultat.

## Bilan des recouvrements

- Changements d’état : répétition raisonnable mais trop centrée sur la reconnaissance de vocabulaire.
- Homogène/hétérogène : `q002`, `q008` et `var04` ont des niveaux complémentaires ; `var04` apporte une réelle observation et une justification.
- Séparation : `q007`, `q011`, `q014`, `var05`, `var06` et `var08` se recoupent sur les techniques, mais les contextes et les formats permettent une progression utile. Le classement `var06` reste à clarifier.
- Transformation chimique : `q015` et `var02` se complètent, mais le raisonnement expérimental demeure insuffisant.

## Priorités recommandées

1. **Priorité haute – théorie :** enrichir le cours avec dissolution, corps pur/mélange, miscibilité, masse volumique et formule avec unités ; ajouter des exemples guidés cohérents avec les exercices déjà présents.
2. **Priorité haute – `matiere-var06` :** lever l’ambiguïté de l’ordre des deux premières étapes de filtration.
3. **Priorité haute – investigation :** créer ou transformer une activité pour analyser un cas concret de transformation physique/chimique à partir d’observations avant/après, avec distinction indice/preuve.
4. **Priorité moyenne – mesure :** faire évoluer `matiere-var03` vers une situation contextualisée de masse volumique, avec rappel de la formule, unités et interprétation du résultat.
5. **Priorité moyenne – changements d’état :** envisager une lecture de données ou d’un graphique de température plutôt qu’un nouveau QCM de définition.

## Décision

Aucune activité n’a été modifiée dans cette version d’audit. Les identifiants, réponses, barèmes et contenus des quatre matières sont conservés. Les corrections doivent être réalisées dans une version ultérieure, après validation ciblée, afin de préserver l’historique des élèves et d’éviter des changements simultanés trop nombreux.
