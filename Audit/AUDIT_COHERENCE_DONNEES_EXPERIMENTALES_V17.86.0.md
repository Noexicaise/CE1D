# Audit de cohérence des données expérimentales — V17.86.0

## Correction appliquée

Question : `sci-mission-infiltration-sol-002` — comparer l’infiltration de l’eau dans deux sols.

Le document indique un volume initial de 100 mL et le temps nécessaire pour infiltrer 80 mL.

| Sol | Temps pour infiltrer 80 mL | Eau ruisselée |
|---|---:|---:|
| A, végétalisé et meuble | 4 min | 10 mL |
| B, nu et compacté | 12 min | **15 mL** |

### Motif

L’ancienne valeur du sol B (45 mL) donnait 80 + 45 = 125 mL, supérieur aux 100 mL versés. Elle était donc incompatible avec le protocole décrit.

La valeur corrigée (15 mL) donne 80 + 15 = 95 mL. Les 5 mL restants ne sont pas interprétés davantage dans l’énoncé. La comparaison reste nette : le sol B met plus longtemps à laisser infiltrer 80 mL et présente plus de ruissellement que le sol A.

## Contrôles complémentaires

- Météo/évaporation (`sci-mission-meteo-evaporation-001`) : départ 20 mL ; évaporation calculée A = 14 mL et B = 6 mL ; calculs cohérents.
- Biodiversité (`sci-mission-biodiversite-donnees-002`) : comparaison des nombres d’espèces cohérente et conclusion prudente.
- Tableau énergétique (`sci-mission-tableau-energie-001`) : formes utiles et transferts vers l’environnement concordent avec les observations.
- Qualité du ruisseau (`sci-mission-dossier-qualite-ruisseau-001`) : les valeurs 1, 8 et 4 mg/L sont cohérentes avec les nombres de larves 40, 9 et 23 repris dans la réponse ; la conclusion reste une association et non une preuve causale.

## Éléments inchangés

- Barème (6 points), critères, compétence, difficulté et format.
- Les autres tableaux et données de la banque.
- Aucun changement des audios, comptes, données élèves ou règles de sélection.

## Validation

- Objet `DATA` reparsé intégralement en JSON.
- Question ciblée unique et valeurs vérifiées dans le support et la réponse modèle.
- Version et cache service worker synchronisés.
- Archive finale contrôlée CRC.
- Contrôle statique uniquement : aucun test réel Safari iOS/iPadOS effectué.
