# Audit comparatif des supports visuels – V17.73.0

Date : 22/12/2026
Périmètre : banque d’exercices et épreuves officielles présentes dans `index.html`, comparées aux PDF sources fournis dans `Matières & Épreuves.zip`.

## Corrections effectuées

| Matière | Épreuve | Question | Support ajouté | Source exacte |
|---|---:|---:|---|---|
| Mathématiques | 2022 | 11 | Schéma des trois barrettes formant un triangle | Questionnaire 2022, page PDF 10 |
| Mathématiques | 2023 | 1b-iii | Suite de figures et segments | Questionnaire 2023, page PDF 4 |

Les deux pages ont été extraites des PDF originaux à 150 dpi et intégrées dans `assets/official/math/`. Elles sont présentées dans le composant visuel de la question, dans les exercices et les examens blancs.

## Résultats par matière

### Sciences

Les cinq banques d’épreuves officielles 2022 à 2026 contiennent 65 questions. Les 65 questions possèdent un bloc `supportHtml` avec au moins une image officielle ; tous les chemins référencés existent et les fichiers sont non vides. Les ressources déjà restaurées lors des versions précédentes sont conservées.

### Mathématiques

204 questions issues des banques officielles 2022 à 2026 ont été identifiées. Les visuels existants sont conservés. Deux dépendances à un schéma original ont été repérées et corrigées : 2022 Q11 et 2023 Q1b-iii. Les autres questions sans image sont majoritairement des calculs, expressions, tableaux ou consignes textuelles ; aucune image n’a été ajoutée artificiellement.

### Français

La banque présente des textes supports, des dossiers de lecture et des scripts d’écoute intégrés sous forme de contenu HTML ou audio. Aucun lot de questions officielles avec références de pages scannées comparables aux banques officielles de Sciences n’est déclaré dans la structure actuelle. L’absence de page-image n’est donc pas assimilée à une image cassée. Les textes et documents supports existants sont préservés.

### Néerlandais

Les exercices mobilisent principalement des textes, consignes et ressources audio. Les sources CE1D de langues modernes fournies comprennent des supports écrits et audio, mais la banque actuelle n’utilise pas un système de pages scannées par question comparable à Sciences. Aucune image manquante référencée n’a été détectée dans les questions examinées. Aucun visuel décoratif de substitution n’a été créé.

## Limites et suite

Cet audit compare les supports présents et les besoins visuels explicitement déductibles des consignes et des PDF. Il ne prétend pas que chaque question textuelle doit afficher une page scannée. Les questions reposant sur une vidéo ou un enregistrement non fourni restent signalées comme telles et ne sont pas remplacées par une image fixe.

Une vérification visuelle manuelle sur l’application déployée reste nécessaire pour contrôler le rendu réel sur iPad et téléphone, notamment le cache GitHub Pages et le Service Worker.

## Contrôles techniques

- Les deux fichiers PNG ajoutés sont décodables et non vides.
- Les deux chemins sont présents dans les objets de questions concernés.
- Les scripts JavaScript intégrés à `index.html` et `service-worker.js` sont vérifiés après modification.
- `VERSION.txt`, pieds de page, README, CHANGELOG, manifeste audio et cache Service Worker sont synchronisés en 17.73.0.
