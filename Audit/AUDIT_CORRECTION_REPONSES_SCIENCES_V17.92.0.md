# Audit de la correction automatique des réponses scientifiques — V17.92.0

## Périmètre
Contrôle ciblé du moteur `questionIsCorrect` et des questions de sciences de type `text`, `numeric`, `table` et `written`. Vérification des réponses alternatives déclarées, de la normalisation typographique, des conversions d’unités, des tolérances numériques et du traitement des réponses rédigées.

## Constatations
- Les réponses courtes de type texte utilisent les variantes explicites `accepted` et une comparaison textuelle normalisée.
- Les réponses numériques disposent déjà d’un parseur de quantités, d’unités connues et de tolérances. Les conversions restent limitées aux dimensions reconnues ; aucune conversion inter-dimension n’est admise.
- Les réponses rédigées (`written`) ne sont pas déclarées correctes par simple comparaison automatique : elles passent par une grille d’auto-évaluation et, si demandé, un commentaire IA. Les barèmes de ces questions n’ont pas été modifiés.
- Deux équivalences purement typographiques pouvaient être rejetées : l’indice Unicode (par exemple O₂ saisi sous la forme O2) et l’espacement autour du symbole degré (100°C / 100 °C).

## Modifications
- Normalisation des chiffres en indice Unicode ₀–₉ et en exposant ⁰–⁹ vers les chiffres ordinaires.
- Suppression du seul symbole typographique degré lors de la comparaison textuelle. Le nombre et l’unité restent présents dans la réponse comparée.
- Aucun changement des réponses attendues, des variantes `accepted`, des tolérances, des unités, des barèmes ou des contenus pédagogiques.

## Limites et prudence
- Les synonymes scientifiques ne sont pas ajoutés automatiquement : ils doivent être explicitement validés dans `accepted` afin d’éviter les faux positifs.
- Une réponse partielle à une question rédigée ne reçoit pas automatiquement des points par ce mécanisme ; l’évaluation suit la grille affichée à l’élève.
- Cet audit est statique : il vérifie le code et les données embarquées, mais ne prétend pas remplacer un test réel sur navigateur ou appareil mobile.

## Contrôles de cohérence
- Le parseur JSON `DATA` doit rester valide.
- Les 90 grilles structurées de sciences et leurs sous-totaux sont conservés sans modification.
- Les fichiers de version, le journal des changements, le README, le pied de page et le cache du service worker sont synchronisés sur V17.92.0.
