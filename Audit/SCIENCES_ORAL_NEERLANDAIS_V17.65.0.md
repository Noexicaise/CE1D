# Audit de continuation – Sciences et expression orale néerlandaise – V17.65.0

Date : 22/12/2026

## Périmètre

Travail poursuivi depuis la V17.64.0, à partir de l'application et des ressources officielles fournies dans `Matières & Épreuves.zip`.

## Sciences – atelier de construction de circuits

L'atelier `atelier-construction-sciences.html` était déjà accessible depuis l'application et proposait une boucle électrique à fermer en activant les segments de fil. Il a été complété par un second défi interactif :

- palette de symboles : pile, interrupteur et lampe ;
- sélection d'un symbole, puis placement dans l'emplacement correspondant ;
- validation de la correspondance entre générateur, commande et récepteur ;
- remise à zéro du schéma ;
- utilisation adaptée au tactile (sélection puis placement, sans dépendre du glisser-déposer).

Limite pédagogique explicite : les fils du circuit sont pré-dessinés. Cet atelier entraîne le choix et le placement des symboles conventionnels dans un schéma guidé ; il ne constitue pas encore un éditeur libre de schémas électriques.

## Néerlandais – expression orale

Source : `2026_CE1D_LM_expr_orale.pdf`, grille d'évaluation et explications, pages 20 à 22.

### Expression orale sans interaction (EOSI)

Les 21 activités de production orale du chapitre `Spreken – présenter et décrire` utilisent maintenant une grille d'entraînement sur 6 points :
- adéquation et pertinence : 3 points (au moins cinq informations pertinentes) ;
- caractéristiques de la production : 3 points (phrases courtes, simples et compréhensibles).

### Expression orale en interaction (EOEI)

Les 14 jeux de rôle du chapitre `Interactie – dialoguer et réagir` utilisent la structure de la grille officielle sur 30 points :
- EOSI, tâche 1 : 6 points ;
- EOEI, tâche 2 : 10 points (réponses adéquates : 6 ; au moins deux questions pertinentes : 4) ;
- ressources lexicales : 5 points ;
- ressources grammaticales : 5 points ;
- ressources prosodiques : 3 points (fluidité, prononciation, intonation, chacun 1 point) ;
- ressources stratégiques : 1 point.

Les notes pédagogiques et les références aux grilles officielles sont visibles sous les grilles d'autoévaluation. Les grilles restent des outils d'entraînement et d'autoévaluation, pas une correction automatique de la prestation orale.

## Contrôles techniques

- Données JSON de l'application analysées sans erreur.
- 21 grilles EOSI totalisant chacune 6 points.
- 14 grilles de jeux de rôle totalisant chacune 30 points.
- Sous-critères prosodiques : somme vérifiée à 3 points.
- Lien vers l'atelier Sciences présent dans l'application.
- Atelier de construction : palette, emplacements, validation et remise à zéro présents.
- JavaScript intégré de l'application et de l'atelier : vérification syntaxique Node.js réussie.
- Service Worker : cache renouvelé vers `cap-ce1d-2027-v17-65-0`.
- `VERSION.txt`, README, CHANGELOG, footer et manifeste audio central alignés sur V17.65.0.

## Fichiers modifiés

- `index.html`
- `atelier-construction-sciences.html`
- `service-worker.js`
- `assets/audio/audio-manifest.json`
- `VERSION.txt`
- `README.md`
- `CHANGELOG.md`
