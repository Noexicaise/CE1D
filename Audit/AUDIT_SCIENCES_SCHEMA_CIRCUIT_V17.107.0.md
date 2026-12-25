# Audit ciblé Sciences — V17.107.0

## Constat
L’exercice `sci-v1764-circuit-schematic-01` demandait d’identifier une pile, un interrupteur, une lampe et un fil conducteur. Le SVG antérieur dessinait deux symboles ressemblant à des piles et ne représentait pas correctement l’interrupteur. Le support visuel contredisait donc les éléments de réponse.

## Correction
Le SVG représente maintenant une boucle électrique avec :
- A : pile à gauche ;
- B : interrupteur ouvert en haut ;
- C : lampe à droite ;
- D : fil conducteur en bas.

Les choix, l’ordre des réponses, le barème et l’explication n’ont pas été modifiés.

## Périmètre du contrôle
- Vérification XML du SVG corrigé.
- Vérification de cohérence entre repères, choix et réponse.
- Vérification JSON intégré, syntaxe JavaScript et CRC de l’archive.
- Les autres schémas scientifiques (cycle de vie, digestion, cycle de l’eau) n’ont pas été modifiés.
- Aucun test navigateur réel revendiqué.
