# Audit transversal des quatre matières — V10.67.0

Date : 6 décembre 2026  
Base inspectée : code applicatif et banques de questions de la version 10.66.0.  
Périmètre de cette étape : inventaire exécuté, cohérence des métadonnées et diversité des formats déclarés. Il ne s’agit pas encore d’une validation pédagogique intégrale des 840 énoncés.

## 1. Réconciliation de l’inventaire

La différence entre 831 et 840 provient de deux niveaux de comptage :

- **831 questions statiques** enregistrées dans `DATA` : 255 Mathématiques, 199 Français, 151 Sciences et 226 Néerlandais.
- **9 questions françaises supplémentaires** injectées à l’exécution par `FR_VARIETY_QUESTIONS` : 3 en lecture, 2 en organisation, 2 en vocabulaire et 2 en rédaction.
- **840 questions actives au total** après initialisation de l’application.

| Matière | Banque statique | Ajouts à l’exécution | Total actif |
|---|---:|---:|---:|
| Mathématiques | 255 | 0 | **255** |
| Français | 199 | 9 | **208** |
| Sciences | 151 | 0 | **151** |
| Néerlandais | 226 | 0 | **226** |
| **Total** | **831** | **9** | **840** |

Le chiffre 831 n’était donc pas une erreur de calcul : il décrivait la banque statique avant injection des neuf exercices français. Pour les tableaux de bord et les analyses de couverture, le dénominateur pertinent est désormais 840, à condition de compter les exercices après initialisation.

## 2. Répartition par chapitre

### Mathématiques — 255

| Chapitre | Nombre |
|---|---:|
| Nombres | 23 |
| Calcul | 24 |
| Algèbre | 23 |
| Géométrie | 46 |
| Solides | 34 |
| Proportionnalité | 26 |
| Fractions | 22 |
| Données | 37 |
| Probabilités | 20 |

### Français — 208

| Chapitre | Nombre |
|---|---:|
| Lecture | 38 |
| Grammaire | 23 |
| Conjugaison | 23 |
| Orthographe | 23 |
| Rédaction | 37 |
| Écoute | 30 |
| Organisation | 17 |
| Vocabulaire | 17 |

### Sciences — 151

| Chapitre | Nombre |
|---|---:|
| Démarche scientifique | 23 |
| Vivant | 23 |
| Matière | 23 |
| Énergie | 23 |
| Corps humain | 23 |
| Air, eau et sol | 12 |
| Environnement | 12 |
| Histoire des sciences | 12 |

### Néerlandais — 226

| Chapitre | Nombre |
|---|---:|
| Présent | 15 |
| Vocabulaire | 15 |
| Construction de phrases | 15 |
| Lecture | 15 |
| Écriture | 15 |
| Compréhension à l’audition | 30 |
| Lecture A2 | 36 |
| Écriture A2 | 30 |
| Expression orale | 25 |
| Interaction | 30 |

## 3. Contrôles structurels automatisés

Les banques ont été inspectées après exécution des ajouts français.

| Contrôle | Résultat |
|---|---:|
| Questions avec métadonnées de taxonomie | **840 / 840** |
| Questions avec identifiant de compétence | **840 / 840** |
| Questions avec type d’exercice déclaré | **840 / 840** |
| Questions avec consigne (`prompt`) | **840 / 840** |
| Questions avec explication/correction | **840 / 840** |
| Questions avec réponse ou attendu | **840 / 840** |
| Identifiants de taxonomie uniques | **840 / 840** |
| Doublons d’identifiants de taxonomie détectés | **0** |

Ces contrôles vérifient la présence des champs, pas la justesse pédagogique de leur contenu. Une réponse peut être présente tout en étant discutable, une explication peut être trop courte et une compétence peut être rattachée de façon trop large.

## 4. Diversité des formats déclarés

| Matière | Répartition des formats |
|---|---|
| Mathématiques | 120 QCM, 45 réponses numériques, 30 réponses construites, 20 productions écrites, 15 tableaux, 10 constructions, 10 choix multiples, 5 justifications |
| Français | 168 QCM, 26 productions écrites, 9 réponses construites, 3 associations, 2 mises en ordre |
| Sciences | 75 QCM, 21 productions écrites, 18 réponses construites, 14 associations, 12 choix multiples, 6 mises en ordre, 5 tableaux |
| Néerlandais | 87 QCM, 68 productions écrites, 50 réponses construites, 21 associations |

### Lecture pédagogique de ces chiffres

- **Mathématiques :** la variété de formats est la plus large. Il faudra néanmoins vérifier que les réponses numériques, tableaux, constructions et justifications évaluent une démarche mathématique et pas uniquement l’application d’une procédure.
- **Français :** 168 questions sur 208 sont déclarées en QCM (environ 81 %). Les 26 productions écrites apportent une ouverture, mais leur présence ne prouve pas à elle seule une couverture équilibrée de la lecture approfondie, de l’argumentation et de la révision de texte. Ce déséquilibre de format mérite un examen prioritaire.
- **Sciences :** la banque comporte plusieurs formats adaptés à l’analyse et à la communication. L’audit devra vérifier la présence effective de documents, tableaux, schémas, données à interpréter et démarches expérimentales, et pas seulement le type déclaré.
- **Néerlandais :** les 68 productions écrites et 50 réponses construites sont à examiner pour distinguer la production autonome, la complétion, la traduction et les réponses brèves. Les activités d’expression orale et d’interaction doivent être validées par une production orale réelle ; un champ de réponse écrit ne suffit pas à démontrer cette compétence.

## 5. Priorités déclarées dans les banques

| Matière | Très haute | Élevée | Importante / moyenne |
|---|---:|---:|---:|
| Mathématiques | 128 | 105 | 22 |
| Français | 0 | 133 | 75 |
| Sciences | 45 | 54 | 52 |
| Néerlandais | 0 | 115 | 111 |

Les libellés de priorité ne sont pas strictement homogènes entre matières : les banques de mathématiques et de sciences utilisent une catégorie « très haute », tandis que français et néerlandais utilisent « élevée » et « medium ». Il ne faut donc pas comparer directement les pourcentages de priorité sans normaliser les catégories et vérifier leur justification au regard du CE1D 2027.

## 6. Constats transversaux et risques

1. **Le nombre d’exercices ne mesure pas la couverture des compétences.** Une compétence peut être répétée dans de nombreux QCM sans être réellement mobilisée dans une tâche complexe.
2. **La taxonomie est structurellement complète**, mais le rattachement compétence/type/priorité reste à auditer sur le fond.
3. **La diversité des formats est inégale.** Le français est particulièrement concentré sur le QCM ; le néerlandais présente beaucoup de productions déclarées, dont l’autonomie réelle reste à vérifier.
4. **Les tâches de communication doivent rester authentiques.** L’écoute doit reposer sur un support audio exploitable ; l’expression et l’interaction orales doivent réellement solliciter l’oral.
5. **Les supports visuels et données doivent être vérifiés individuellement.** Un exercice annoncé comme tableau, graphique ou construction doit fournir le support nécessaire et être corrigé selon un attendu explicite.
6. **Les critères de réussite ne sont pas validés par cet audit.** Leur adéquation devra être examinée séparément après consolidation des quatre matières, comme demandé dans le suivi du projet.

## 7. Suite recommandée de l’audit

L’étape suivante doit être une revue qualitative par compétence, et non une augmentation automatique du nombre d’exercices :

1. vérifier, pour chaque matière, la couverture directe, partielle ou indirecte des compétences des Socles applicables à la session CE1D 2027 ;
2. identifier les compétences entraînées uniquement par restitution ou QCM ;
3. contrôler les supports, les consignes, les corrigés, les barèmes et les distracteurs ;
4. rechercher les répétitions de même objectif et les lacunes de transfert ;
5. seulement ensuite, décider des ajouts, suppressions ou transformations nécessaires.

**Conclusion de cette version :** le total de travail est confirmé à 840 activités. Les contrôles de structure et d’identifiants sont satisfaisants. Le principal signal transversal est une diversité de formats très variable, particulièrement la concentration des activités françaises en QCM. Aucune modification des exercices, des réponses, des priorités, des progressions ou de Supabase n’est effectuée dans cette version documentaire.
