# Audit transversal des réponses construites en mathématiques — V17.62.29

Date : 13 décembre 2026  
Base auditée : V17.62.28  
Périmètre : questions de la banque Mathématiques dont `type === "written"`.

## Synthèse

- 87 questions à réponse construite recensées.
- 74 disposent d'une grille structurée exploitable par `hasValidScoringRubric()` : 85,1 %.
- 3 ne possèdent pas de grille.
- 10 possèdent une grille non conforme au schéma attendu.
- Au total, 13 questions sur 87 (14,9 %) passent donc par le mécanisme de saisie d'une estimation manuelle plutôt que par une grille à cases.

La fonction `hasValidScoringRubric()` exige une liste non vide de critères objets `{criterion, points}`, des points strictement positifs et une somme égale au maximum de la question. Elle rejette volontairement les listes de chaînes, les critères dépassant le barème et les grilles mal structurées. L'interface d'examen affiche alors un champ d'estimation manuelle ; il ne faut pas convertir automatiquement les grilles non conformes sans revenir au corrigé source.

## Répartition par chapitre

| Chapitre | Questions construites | Grilles valides | Absentes | Non conformes |
|---|---:|---:|---:|---:|
| Nombres | 7 | 4 | 2 | 1 |
| Calcul | 5 | 5 | 0 | 0 |
| Algèbre | 17 | 14 | 0 | 3 |
| Géométrie | 12 | 8 | 0 | 4 |
| Solides | 3 | 3 | 0 | 0 |
| Proportionnalité | 22 | 21 | 0 | 1 |
| Fractions | 6 | 6 | 0 | 0 |
| Données | 12 | 10 | 1 | 1 |
| Probabilités | 3 | 3 | 0 | 0 |
| **Total** | **87** | **74** | **3** | **10** |

## Anomalies à traiter à partir des sources

### Grilles absentes (3)
- Nombres : CE1D 2024 Q28A et Q28B (justification de décompositions en facteurs premiers).
- Données : CE1D 2024 Q14B (prévision pour juillet et août).

### Grilles non conformes (10)
- Nombres : CE1D 2022 Q3 — critères fournis comme chaînes plutôt que comme objets.
- Algèbre : CE1D 2023 Q35 — somme des critères supérieure au maximum (2 + 1 pour une question sur 2 points) ; CE1D 2022 Q5 et Q8 — critères sous forme de chaînes.
- Géométrie : CE1D 2023 Q19 — critères 2 + 1 pour une question sur 2 points ; CE1D 2022 Q1, Q2 et Q12 — critères fournis comme chaînes plutôt que comme objets.
- Proportionnalité : CE1D 2022 Q10 — critères 2 + 1 pour une question sur 2 points.
- Données : CE1D 2022 Q19 — critères fournis comme chaînes plutôt que comme objets.

## Comportement de l'application

Le moteur ne coche pas arbitrairement ces grilles comme valides. En examen, il bascule vers une estimation manuelle lorsque la grille n'est pas exploitable. Ce comportement évite de calculer un score à partir d'une grille dont le barème est incohérent. Il reste toutefois moins précis pédagogiquement qu'une grille détaillée.

## Décision

Aucune grille n'a été corrigée automatiquement dans cette version : les questions officielles doivent rester fidèles à leur guide de correction. Les 13 anomalies sont répertoriées pour une correction ultérieure à partir des corrigés officiels correspondants. Aucune question, réponse attendue, donnée, identifiant ni progression n'a été modifié.

## Contrôles

- Extraction et analyse de l'objet `DATA` intégral : réussies.
- Comptage des 87 questions `type: written` : réussi.
- Vérification de la structure et de la somme des grilles : réussie.
- Aucun contenu pédagogique modifié.
- Aucun test navigateur, Supabase, appel IA ou déploiement GitHub effectué.
