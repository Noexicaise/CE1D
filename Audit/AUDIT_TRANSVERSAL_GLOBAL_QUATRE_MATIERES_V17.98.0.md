# Audit transversal global — V17.98.0

## Périmètre

Audit structurel des quatre banques pédagogiques intégrées dans `index.html` : questions, chapitres, points, niveaux, priorités, types d’exercices, métadonnées de taxonomie et barèmes. Contrôles effectués sur l’archive V17.97.0. Cet audit ne constitue pas une validation pédagogique exhaustive ni une certification de conformité à l’intégralité des référentiels officiels.

## Volumétrie

| Matière | Chapitres | Questions | Points cumulés | Barèmes |
|---|---:|---:|---:|---:|
| Mathématiques | 9 | 498 | 897 | 109 |
| Français | 8 | 310 | 841 | 125 |
| Sciences | 8 | 220 | 630 | 90 |
| Néerlandais | 10 | 476 | 1695 | 284 |
| **Total** | **35** | **1504** | **4063** | **608** |

## Résultats des contrôles

- Les quatre matières possèdent des chapitres et des banques de questions non vides.
- Les questions contrôlées disposent toutes d’un énoncé et d’un champ de réponse exploitable (`answer` ou équivalent).
- Aucun identifiant de question dupliqué n’a été détecté dans une même matière.
- Tous les champs `points` contrôlés sont numériques et strictement positifs.
- Les références `taxonomy.subject` correspondent à la matière contenant la question.
- Les banques disposent d’une répartition explicite des niveaux et des priorités CE1D.

### Barèmes
- **Mathématiques** : 109 questions portent un barème ; 87 barèmes numériques structurés ont pu être comparés aux points de la question.
  - Barèmes à paliers / crédits alternatifs (non additifs) : [('official-math-2023-q35', [2, 1], 2), ('official-math-2023-q19', [2, 1], 2)]. Leur somme ne doit pas être comparée directement au total de la question.
- **Français** : 125 questions portent un barème ; 125 barèmes numériques structurés ont pu être comparés aux points de la question.
- **Sciences** : 90 questions portent un barème ; 90 barèmes numériques structurés ont pu être comparés aux points de la question.
- **Néerlandais** : 284 questions portent un barème ; 284 barèmes numériques structurés ont pu être comparés aux points de la question.
- Français, Sciences et Néerlandais : les totaux des critères et sous-critères contrôlables correspondent aux points annoncés.
- Mathématiques : deux barèmes officiels utilisent des paliers de crédit (2 points pour la réponse complète, 1 point pour une réponse partielle). Ils ne sont pas additifs ; leur maximum correspond bien aux 2 points de la question. Aucun écart additif confirmé.

## Répartition par matière

### Mathématiques
- Niveaux : {'1': 68, '2': 328, '3': 102}
- Priorités : {'very-high': 167, 'high': 188, 'medium': 135, 'low': 8}
- Types d’exercices : {'choice': 136, 'numeric': 110, 'multi': 11, 'text': 105, 'written': 94, 'table': 23, 'justification': 5, 'matching': 1, 'construction': 13}

### Français
- Niveaux : {'1': 56, '2': 110, '3': 126, '4': 18}
- Priorités : {'medium': 75, 'high': 233, 'very-high': 2}
- Types d’exercices : {'choice': 178, 'text': 7, 'written': 125}

### Sciences
- Niveaux : {'1': 53, '2': 85, '3': 82}
- Priorités : {'high': 106, 'very-high': 65, 'medium': 47, 'low': 2}
- Types d’exercices : {'choice': 77, 'construction': 2, 'multi': 10, 'written': 90, 'ordering': 7, 'text': 14, 'matching': 18, 'table': 2}

### Néerlandais
- Niveaux : {'1': 88, '2': 155, '3': 107, '4': 126}
- Priorités : {'medium': 111, 'high': 365}
- Types d’exercices : {'text': 52, 'choice': 119, 'written': 249, 'matching': 21, 'oral-production': 21, 'oral-interaction': 14}

## Anomalies de taxonomie transversale

- **Domaines non déclarés dans le registre global** : 22 identifiants de domaine présents dans les questions ne figurent pas dans la liste de valeurs du filtre `domain` : air-eau-sol, calcul, comprehension_orale, comprendre, corps, corps-humain, ecoute, environnement, fractions, histoire, langue, lezen-a2, matiere-energie, organisation, probabilites, produire, proportion, raisonnement, redaction, schrijven-a2, solides, vocabulaire.
- **Niveaux non déclarés** : valeurs observées 1, 2, 3, 4; valeurs absentes du registre : 4. Le niveau 4 est utilisé dans le Français et le Néerlandais mais n’est pas défini dans le registre global.
- **Types d’exercices non déclarés** : justification, oral-interaction, oral-production. Ces types existent dans les taxonomies des questions mais ne figurent pas dans le référentiel global des types.
- Ces écarts concernent le référentiel global de filtrage / catalogage. Ils ne démontrent pas à eux seuls que les questions sont absentes de l’application ; ils peuvent toutefois rendre certaines valeurs invisibles ou incohérentes dans des filtres construits exclusivement à partir du registre.

## Référentiels et limites

- Le bloc `competencyFramework` et `coverageAudit` détaillé est présent dans la matière Mathématiques. Les trois autres matières portent des `competencyId` et des taxonomies par question, mais aucun bloc de référentiel global équivalent n’a été identifié dans leurs objets de données.
- En conséquence, cet audit confirme la cohérence interne des métadonnées disponibles, mais ne prétend pas démontrer une couverture complète de toutes les compétences officielles en Français, Sciences et Néerlandais.
- Les niveaux 1 à 4 ont été comptés tels qu’ils sont enregistrés ; leur signification pédagogique n’a pas été réinterprétée.
- Les contenus des questions, les corrigés longs, les médias et les audios n’ont pas fait l’objet d’une relecture humaine exhaustive dans cet audit transversal.

## Conclusion et décision

Aucune anomalie de question ou de barème additive n’a justifié une modification du contenu pédagogique dans cette version. Les écarts avérés concernent le registre global de taxonomie (domaines, niveau 4 et types d’exercices). La V17.98.0 est donc une version d’audit documentaire uniquement ; les données pédagogiques, les audios et les médias sont conservés sans modification.

## Contrôles de livraison

- Données JSON intégrées : extraction et analyse réussies.
- Archive source : CRC ZIP vérifié avant extraction.
- Après mise à jour : CRC ZIP, présence du rapport et synchronisation des versions à vérifier.
