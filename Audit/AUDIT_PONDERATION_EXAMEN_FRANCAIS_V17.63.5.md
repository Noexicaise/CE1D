# Audit de pondération de l’examen blanc de Français — V17.63.5

## Périmètre et méthode

Analyse statique du `index.html` racine de la V17.63.4 : banque `DATA.fr`, fonction `buildLongFrenchExam`, critères de sélection et affichage des consignes. Aucun tirage d’examen n’a été exécuté dans un navigateur. Les totaux d’une passation varient avec les questions tirées ; ils ne sont donc pas présentés comme un total fixe.

## Structure effectivement construite

Le générateur retourne 40 questions en deux blocs :

| Bloc | Composition | Nombre |
|---|---|---:|
| 1 | Compréhension à l’écoute | 10 |
| 1 | Récit de fiction | 6 |
| 1 | Questions complémentaires de lecture | 4 |
| 2 | Dossier documentaire : 2 tâches écrites ciblées + 4 autres questions | 6 |
| 2 | Organisation et vocabulaire | 4 |
| 2 | Production écrite longue | 1 |
| 2 | Préparation à l’écriture (questions non `written`) | 9 |
| **Total** | | **40** |

Le bloc 1 compte 20 questions et le bloc 2 en compte 20. La pause est prévue après la question 20.

## Pondération de la production écrite

- La fonction sélectionne explicitement `fr37-redaction-critique-lecture-01`, une tâche de type `written` notée sur **35 points**.
- Neuf autres questions du chapitre rédaction sont ajoutées avec le filtre `q.type !== 'written'` : elles ne sont donc pas neuf productions écrites longues ; ce sont des questions de préparation à l’écriture.
- Les sept tâches historiques `fr-redaction-q041` à `fr-redaction-q047` (15 points chacune) ne sont pas utilisées par ce tirage long.
- L’identifiant `longWritingIds` est déclaré dans le générateur mais n’est pas utilisé ensuite. Cette variable est inerte et peut être supprimée lors d’un nettoyage futur, sans incidence fonctionnelle.

La production écrite longue est donc bien présente et vaut 35 points. Cela corrige le défaut signalé dans l’audit externe concernant une production longue limitée à 15 points.

## Limite importante : total et fidélité globale

Le texte d’introduction annonce 40 questions, mais le total de points est calculé à partir des questions effectivement tirées. Les points des questions de lecture, d’écoute, de langue et de préparation varient selon le dossier et les sélections aléatoires. Le code ne définit pas un barème global fixe comparable à une épreuve officielle déterminée.

En outre, les 9 questions de préparation à l’écriture sont sélectionnées parmi les questions non `written` du chapitre rédaction. Elles évaluent donc des opérations préparatoires, pas neuf productions autonomes. Le descriptif de l’examen doit éviter de laisser croire qu’il s’agit de neuf tâches de rédaction complètes.

L’écoute est annoncée comme une lecture vocale du script sur l’appareil, et non comme un enregistrement audio officiel standardisé. Cette limite est explicitement signalée dans l’interface.

## État de la banque Française

| Chapitre | Questions | Points cumulés de la banque | Questions `written` |
|---|---:|---:|---:|
| Lecture | 45 | 89 | 11 |
| Grammaire | 29 | 43 | 7 |
| Conjugaison | 29 | 44 | 7 |
| Orthographe | 29 | 45 | 7 |
| Rédaction | 55 | 404 | 34 |
| Écoute | 81 | 150 | 44 |
| Organisation | 21 | 37 | 8 |
| Vocabulaire | 21 | 29 | 7 |
| **Total** | **310** | **841** | **125** |

Les points cumulés de la banque ne constituent pas le barème de l’examen : ils additionnent des exercices alternatifs et ne doivent pas être interprétés comme une pondération de passation.

## Décisions

1. Conserver la production longue de 35 points : elle est effectivement sélectionnée.
2. Ne pas imposer arbitrairement un total fixe sans référentiel officiel complet et sans recalibrer chaque question.
3. Dans une prochaine évolution pédagogique, construire une matrice de pondération cible par compétence et par bloc, puis contrôler plusieurs tirages complets pour mesurer la variabilité réelle.
4. Clarifier dans l’interface que les neuf questions de préparation sont des activités préparatoires et que le total affiché est variable.

## Limites

Audit statique du code et de la banque. Pas de test navigateur, pas de test IA en production, pas de passation avec élève. Les constats portent sur la V17.63.4 fournie dans cette archive.
