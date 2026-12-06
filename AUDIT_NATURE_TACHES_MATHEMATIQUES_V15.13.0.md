# Audit de la nature des tâches en mathématiques — V15.13.0

Date : 6 décembre 2026  
Base : Cap-CE1D V15.12.0, enrichie en V15.13.0.  
Source normative : guide officiel de correction CE1D Mathématiques 2026, tableau « Compétences évaluées » et tableau « Points par item » (pages 6–7 du PDF).

## 1. Ce que mesure le guide officiel

Le guide 2026 ne répartit pas les items selon leur format technique (QCM, numérique, tableau, réponse écrite). Il répartit les **points** entre quatre natures de tâches :

| Nature officielle | Points | Part |
|---|---:|---:|
| Ressources | 75 / 130 | 57,7 % |
| Problèmes – tâches simples | 27 / 130 | 20,7 % |
| Problèmes – tâches complexes | 14 / 130 | 10,8 % |
| Justification / argumentation | 14 / 130 | 10,8 % |
| **Total** | **130 / 130** | **100 %** |

Un même item peut contribuer à plusieurs colonnes. Il faut donc attribuer un profil de points à chaque question, et non une catégorie unique à partir de son type technique.

## 2. Méthode de cartographie de la banque

Les 258 questions de mathématiques (441 points) ont reçu un profil `ce1dTaskProfile` composé de quatre valeurs : `resources`, `simple`, `complex` et `justification`. La somme de ces quatre valeurs est strictement égale au barème de la question.

Principes appliqués :
- **Ressources** : restitution d'une connaissance, reconnaissance d'une propriété, calcul ou procédure directement mobilisable.
- **Tâche simple** : résolution contextualisée mobilisant principalement une procédure ou une relation.
- **Tâche complexe** : coordination de plusieurs étapes ou procédures dépendantes, sélection d'une démarche et production de plusieurs résultats liés.
- **Justification / argumentation** : points explicitement liés à l'explication, à la justification, à la vérification raisonnée ou à l'interprétation argumentée.
- Lorsqu'un barème critérié existe, les critères et leurs points servent à ventiler le profil. Pour les autres items, l'analyse porte sur la demande réelle et le nombre d'étapes ; le format de réponse n'est pas utilisé comme substitut à la nature de tâche.

45 profils ont fait l'objet de règles explicites au niveau de l'item (notamment les réponses rédigées et les cas ambigus les plus visibles). Les autres profils sont attribués par des règles de lecture de la consigne et restent une **cartographie pédagogique de travail** : une validation enseignante item par item reste recommandée avant de considérer ces proportions comme un étalonnage définitif.

## 3. Résultat de la banque

| Nature | Points dans la banque | Part de la banque | Écart vs guide 2026 |
|---|---:|---:|---:|
| Ressources | 264 | 59,9 % | +2,2 pts |
| Tâches simples | 74 | 16,8 % | −3,9 pts |
| Tâches complexes | 75 | 17,0 % | +6,2 pts |
| Justification / argumentation | 28 | 6,3 % | −4,5 pts |
| **Total** | **441** | **100 %** | — |

Lecture : la banque contient une part relativement importante de problèmes à plusieurs étapes et manque surtout de points de justification/argumentation. La proportion des ressources est proche de la référence officielle. Ces écarts concernent le **stock d'exercices disponibles**, pas directement un sujet d'examen.

## 4. Effet sur le générateur d'examens blancs

Le générateur long mathématiques tient désormais compte de deux dimensions indépendantes :
1. la pondération par domaine officiel (Nombres, Solides et figures, Grandeurs, Traitement de données) ;
2. la pondération par nature de tâche issue du guide 2026.

La sélection s'effectue sur les points des profils, et non sur le nombre de questions ou le format QCM/écrit. Le livret 1 conserve ses contraintes antérieures : cinq questions Nombres, chapitres Nombres/Calcul, calculatrice interdite et plafond de 15 % du barème total.

### Simulation de 1 000 examens

| Contrôle | Résultat observé |
|---|---:|
| Examens complets de 41 questions | 1 000 / 1 000 |
| Répartition 5 + 16 + 20 | 1 000 / 1 000 |
| Livret 1 réservé à Nombres / Calcul et sans calculatrice | 1 000 / 1 000 |
| Calculatrice autorisée aux livrets 2 et 3 | 1 000 / 1 000 |
| Modèles de consignes répétés dans un même examen | 0 / 1 000 |
| Part du livret 1 (moyenne) | 9,31 % |
| Part du livret 1 (min.–max.) | 8,22–11,11 % |
| Barème moyen de l'examen simulé | 64,57 points |

Répartition agrégée des points sur les 1 000 examens simulés :

| Domaine | Générateur | Référence officielle |
|---|---:|---:|
| Nombres | 41,21 % | 40,8 % |
| Solides et figures | 29,38 % | 30,0 % |
| Grandeurs | 14,01 % | 13,8 % |
| Traitement de données | 15,39 % | 15,4 % |

| Nature de tâche | Générateur | Référence officielle |
|---|---:|---:|
| Ressources | 60,37 % | 57,7 % |
| Tâches simples | 20,67 % | 20,7 % |
| Tâches complexes | 9,83 % | 10,8 % |
| Justification / argumentation | 9,12 % | 10,8 % |

La sélection simulée se rapproche des quatre proportions officielles. Les écarts les plus visibles demeurent les ressources (+2,7 points) et la justification (−1,7 point). La granularité des barèmes disponibles et le contenu du pool empêchent une correspondance parfaite.

## 5. Recommandations pédagogiques

1. Ajouter des tâches de justification explicite, notamment en géométrie (propriétés, conjecture, contre-exemple), en traitement de données (conclusion appuyée sur des valeurs) et en nombres/calcul (choix et validation d'une procédure).
2. Ne pas augmenter encore le volume de problèmes complexes avant d'avoir enrichi la justification : la banque possède déjà 17,0 % de points classés dans cette catégorie contre 10,8 % dans le guide.
3. Lors de la validation humaine, examiner en priorité les profils complexes et les profils mixtes : ce sont les cas où la frontière entre ressource, tâche simple, tâche complexe et justification dépend le plus du barème détaillé.
4. À la prochaine étape, réaliser une revue ciblée des items à justification et ajouter un petit lot d'exercices originaux équilibrés par domaine.

## 6. Contrôles techniques

- 258 profils présents, quatre clés obligatoires, aucune valeur négative.
- Pour chaque question, la somme du profil est égale au barème.
- Simulation de 1 000 examens et vérification des contraintes des trois livrets.
- Contrôle qualité général de la banque, syntaxe JavaScript, cohérence des versions et intégrité ZIP.

Limites : la simulation est automatisée et ne constitue pas un test de navigateur réel. Aucun appel Supabase/OpenAI n'est requis par cette modification ; le parcours IA des réponses `written` est conservé sans changement fonctionnel.
