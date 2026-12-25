# Audit et correctif V17.118.0 — Examen blanc de mathématiques

## Défaut constaté
Le générateur V17.116.0 sélectionnait 41 questions par pondération heuristique. La moyenne de la banque (455 questions éligibles, 730 points, soit 1,604 point/question) servait à estimer le plafond du livret 1, mais le total final n’était jamais contrôlé. La pondération par domaine et type de tâche ne garantissait donc pas un total CE1D.

## Correction
- 41 questions exactement.
- 5 questions au livret 1, domaine Nombres, sans calculatrice.
- Livret 1 plafonné à 19,5 points, soit 15 % de 130.
- 36 questions restantes sélectionnées par programmation dynamique afin d’obtenir exactement 130 points au total.
- La fonction de sélection tient compte des domaines, des profils de tâches et de la priorité aux sources officielles récentes.
- Un garde-fou bloque le lancement si la banque ne permet pas de produire un examen conforme.

## Périmètre et limites
Aucun énoncé, réponse, corrigé, barème ou média n’a été modifié. La validation porte sur la structure du générateur et les contraintes de sélection ; un test navigateur réel et une validation de la représentativité pédagogique restent nécessaires. Le correctif ne prétend pas garantir une répartition officielle exacte des points par domaine : il garantit le total et le plafond du premier livret.
