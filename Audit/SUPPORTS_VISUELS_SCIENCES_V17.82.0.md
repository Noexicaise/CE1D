# Livraison V17.82.0 – Supports visuels manquants en sciences

## Base de travail
Archive source : `CE1D 2.zip`, version déclarée 17.81.0. Le contenu a été extrait après contrôle CRC de l’archive.

## Corrections
Quatre propriétés `visual` ont été ajoutées aux questions suivantes :

| Identifiant | Support ajouté | Précaution pédagogique |
|---|---|---|
| `histoire-var07` | Frise des fossiles 300, 180 et 60 Ma | Flèche du passé vers le présent ; les nombres sont des âges avant aujourd’hui. |
| `histoire-v1637-q03` | Frise géologique 180, 125 et 70 Ma | Intervalles réguliers de 55 Ma ; échelle explicitée. |
| `histoire-v1639-q01` | Frise qualitative Univers–Terre–fossile | Aucun chiffre ou rapport de durée inventé ; pas à l’échelle. |
| `histoire-v1639-q04` | Arbre évolutif simplifié | Deux lignées partagent un ancêtre commun ; aucune descendance d’une espèce actuelle. |

## Validation effectuée
- Données JSON extraites et reparsées après modification.
- Quatre identifiants attendus trouvés exactement une fois et dotés d’un visuel.
- SVG avec `viewBox`, `role=img` et `aria-label`.
- Version synchronisée : `index.html`, `VERSION.txt`, `README.md`, `CHANGELOG.md`, `service-worker.js`.
- Cache Service Worker renouvelé : `cap-ce1d-2027-v17-82-0`.
- Archive source contrôlée CRC avant extraction.

## Limites
Aucun test navigateur réel sur iPhone/iPad n’a été exécuté dans cet environnement. Les SVG sont vectoriels et le CSS existant `.question-visual svg` les dimensionne en largeur fluide avec hauteur automatique. Les autres versions ou corrections audio précédemment évoquées ne sont pas importées : cette livraison repart explicitement de la V17.81.0 fournie.
