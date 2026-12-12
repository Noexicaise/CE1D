# Audit approfondi des examens blancs — Mathématiques

**Version contrôlée :** Cap CE1D 2027 V10.14.0  
**Base :** banque pédagogique intégrée dans `index.html`  
**Références officielles :** Socles de compétences ; livrets CE1D Mathématiques 2022–2026 fournis ; guide de passation et guide de correction 2026.

## 1. État de la banque

La banque contient **255 questions** réparties dans les neuf chapitres suivants :

| Chapitre | Questions |
|---|---:|
| Nombres, numération et divisibilité | 23 |
| Calcul numérique et priorités opératoires | 24 |
| Calcul littéral et équations | 23 |
| Géométrie plane et transformations | 46 |
| Solides, vues, patrons et volumes | 34 |
| Grandeurs, mesures et proportionnalité | 26 |
| Fractions et nombres rationnels | 22 |
| Statistiques et traitement de données | 37 |
| Probabilités et expériences aléatoires | 20 |
| **Total** | **255** |

### Formats présents dans la banque

| Format normalisé par le moteur | Questions | Part |
|---|---:|---:|
| QCM (`choice`) | 120 | 47,1 % |
| Réponse numérique | 45 | 17,6 % |
| Réponse textuelle / justification | 33 | 12,9 % |
| Réponse rédigée avec barème | 22 | 8,6 % |
| Tableau à compléter | 15 | 5,9 % |
| Choix multiples | 10 | 3,9 % |
| Construction géométrique | 10 | 3,9 % |
| **Total** | **255** | **100 %** |

### Difficultés déclarées

| Niveau | Questions | Part |
|---|---:|---:|
| 1 — Découverte | 66 | 25,9 % |
| 2 — Application | 142 | 55,7 % |
| 3 — Approfondissement | 47 | 18,4 % |

### Étiquetage de la calculatrice dans la banque

À l’état de la banque, **254 questions sur 255 ne possèdent pas de propriété `calculatorPolicy` explicite** ; une seule est étiquetée `authorized`. Cette absence empêchait un audit fiable des examens longs si le générateur s’en remettait uniquement aux propriétés des questions.

V10.14.0 règle le problème au niveau du format long : la politique est déterminée par le livret officiel auquel appartient la question. Chaque question d’un examen long reçoit donc explicitement `forbidden` ou `authorized`, et cette information est enregistrée dans le résultat. Les exercices isolés et les sessions courtes conservent leurs éventuelles consignes propres ; l’étiquetage individuel de toute la banque reste un travail distinct.

## 2. Référence officielle 2026

Le guide de passation 2026 confirme une durée maximale de **200 minutes effectives**, répartie en trois blocs, avec une pause entre les livrets 2 et 3. Le premier livret porte uniquement sur le domaine « Nombres » et interdit la calculatrice. Les livrets 2 et 3 autorisent la calculatrice.

| Bloc | Questions | Durée | Calculatrice | Barème officiel |
|---|---:|---:|---|---:|
| Livret 1 | 1 à 5 | 15 min maximum | Interdite | 14 points |
| Livret 2 | 6 à 21 | 85 min | Autorisée | 54 points |
| Livret 3 | 22 à 41 | 100 min | Autorisée | 62 points |
| **Total** | **41** | **200 min maximum** | Variable selon le livret | **130 points** |

Le guide précise que le livret 1 peut être suivi du livret 2 dès que l’élève a terminé, avant la fin des 15 minutes. Le livret 3 commence après la pause. Ces dispositions sont reprises dans le générateur : le chronomètre du bloc s’arrête lorsque l’élève termine le bloc ou lorsque le temps imparti est écoulé ; la pause entre les blocs 2 et 3 n’est pas comptabilisée.

Références dans les fichiers fournis :
- `2026_CE1D_MA_quest.pdf` : couverture et consignes des trois livrets ; la question 6 ouvre le livret 2 et la question 22 ouvre le livret 3 ; les questions 40 et 41 clôturent le livret 3.
- `2026_CE1D_MA_correction.pdf` : guide de passation, description de l’épreuve et modalités de distribution des livrets (notamment pages 5 à 8 du guide).
- `SOCLES_Mathematiques.pdf` : référentiel de compétences utilisé pour la couverture des domaines.

## 3. Correctifs du générateur V10.14.0

Le format long est maintenant organisé comme suit :

1. **Questions 1–5 :** cinq questions sélectionnées exclusivement dans les chapitres Nombres, Calcul, Algèbre et Fractions, et dont la taxonomie indique le domaine des Socles « Nombres ». Calculatrice interdite.
2. **Questions 6–21 :** seize questions issues de la banque entière, calculatrice autorisée.
3. **Questions 22–41 :** vingt questions issues de la banque entière, calculatrice autorisée.

La sélection des blocs 2 et 3 tient compte des questions déjà retenues et de l’historique récent. La sélection garantit au moins une question de chacun des neuf chapitres dans l’examen complet. Les questions restent des activités autonomes de la banque : le générateur ne prétend pas reproduire les sous-questions, les figures, ni l’ordre pédagogique exact des livrets officiels.

Le chronomètre utilise les durées officielles de chaque bloc : 15, 85 et 100 minutes. Si l’élève termine un bloc plus tôt, il peut passer au suivant. Si le temps d’un bloc est écoulé, le passage au bloc suivant est automatique ; après le bloc 2, l’écran de pause doit être validé avant le démarrage du bloc 3. Le bouton de retour en arrière est bloqué au début des livrets 2 et 3 afin de respecter la clôture du livret précédent.

## 4. Simulation de 1 000 examens de 41 questions

Une simulation de **1 000 examens** a été exécutée avec le mécanisme de sélection utilisé par l’application.

### Couverture des neuf chapitres

| Chapitre | Présent dans les examens | Moyenne de questions par examen |
|---|---:|---:|
| Nombres | 100 % | 5,24 |
| Calcul | 100 % | 4,90 |
| Algèbre | 100 % | 4,86 |
| Géométrie plane | 100 % | 5,03 |
| Solides | 100 % | 3,82 |
| Grandeurs et mesures | 100 % | 4,11 |
| Fractions | 100 % | 5,00 |
| Statistiques | 100 % | 4,53 |
| Probabilités | 100 % | 3,51 |

Aucun examen simulé ne comporte de chapitre absent. La moyenne par chapitre varie en fonction du nombre de questions disponibles et des exclusions récentes.

### Répartition des formats dans les examens simulés

| Format | Part moyenne observée |
|---|---:|
| QCM | 21,56 % |
| Réponse textuelle / justification | 14,30 % |
| Réponse numérique | 16,35 % |
| Construction géométrique | 10,25 % |
| Réponse rédigée avec barème | 12,18 % |
| Choix multiples | 13,01 % |
| Tableau à compléter | 12,36 % |

La sélection ne reproduit donc pas mécaniquement les 47,1 % de QCM de la banque. Elle diversifie les formats et fait apparaître régulièrement les constructions, tableaux, réponses numériques et justifications.

### Répartition des difficultés

| Niveau | Part moyenne observée |
|---|---:|
| 1 — Découverte | 18,56 % |
| 2 — Application | 62,98 % |
| 3 — Approfondissement | 18,46 % |

Le niveau 2 reste majoritaire, comme dans la banque, mais les niveaux 1 et 3 sont présents de façon régulière.

### Contrôle calculatrice et blocs

Sur les 41 000 questions générées lors des 1 000 simulations :

| Bloc | Occurrences de questions | Calculatrice |
|---|---:|---|
| Livret 1 | 5 000 | Interdite — 5 questions par examen |
| Livret 2 | 16 000 | Autorisée — 16 questions par examen |
| Livret 3 | 20 000 | Autorisée — 20 questions par examen |

Les 1 000 examens contiennent chacun exactement 5 questions sans calculatrice et 36 avec calculatrice. Les tailles de blocs sont toujours 5, 16 et 20. Aucun examen simulé n’a échoué à produire 41 questions.

## 5. Répétitions entre examens successifs

L’application conserve les identifiants des cinq derniers examens terminés et exclut prioritairement les questions des **deux examens précédents** lors de la génération suivante. Si l’exclusion empêchait de compléter l’examen, le mécanisme de secours pourrait réintroduire des questions ; ce cas ne s’est pas présenté dans les tests.

Contrôle réalisé : **200 séries de cinq examens successifs**, soit 1 000 examens simulés supplémentaires avec l’historique actif.

- 41 identifiants uniques dans chaque examen : 100 % des cas.
- Répétitions entre deux examens consécutifs : 0.
- Taille de chaque examen : 41 questions.
- Aucun doublon exact de libellé de question n’est resté dans la banque après le correctif Algèbre.

La règle ne constitue pas une interdiction permanente : une question peut réapparaître après avoir quitté les deux examens les plus récents.

## 6. Vérification des réponses, corrections et barèmes

Les contrôles structurels automatisés ont porté sur les 255 questions :

- présence d’une réponse de référence et d’une explication ;
- présence d’un nombre de points strictement positif ;
- validité des index de réponses QCM et choix multiples ;
- cohérence entre le nombre de cellules d’un tableau et le nombre de réponses attendues ;
- cohérence entre le nombre de points d’une construction et sa configuration ;
- cohérence entre les points annoncés et la somme des critères des réponses rédigées.

**Aucune anomalie structurelle n’a été détectée dans ces contrôles.** Les 22 questions de type `written` disposent d’une grille critériée dont la somme correspond exactement au barème de la question.

### Correctifs de correction

- Le moteur de correction textuelle compare désormais la réponse saisie à la réponse de référence **et** aux variantes acceptées. Auparavant, la présence d’une liste `accepted` masquait la réponse de référence.
- La normalisation accepte les signes de multiplication usuels (`×`, `*`) et les exposants ² et ³, en plus des espaces, accents et virgules décimales déjà normalisés.
- Un doublon exact dans le chapitre Algèbre (deux questions sur `3x + 5 = 20`) a été remplacé par une équation distincte : `4x − 7 = 17`, réponse 6.

### Limites de la notation

Les réponses rédigées avec `rubric` autorisent une auto-évaluation critériée et des points partiels. Cette notation n’est pas une correction automatique de la qualité d’un raisonnement libre : l’élève coche les critères qu’il estime avoir respectés.

Les QCM, choix multiples, réponses numériques, réponses textuelles, tableaux et constructions utilisent les règles de correction dédiées ; plusieurs de ces formats sont corrigés tout ou rien. Une reproduction du barème officiel item par item nécessiterait de reconstruire les sous-questions et leurs critères propres.

## 7. Barème : distinction indispensable avec l’épreuve officielle

Les 41 activités sélectionnées portent les points de la banque. Sur les 1 000 examens simulés :

- minimum observé : 72 points ;
- maximum observé : 94 points ;
- moyenne observée : 83,73 points.

Ces résultats **ne sont pas comparables au barème officiel de 130 points**. L’application n’ajoute pas de points artificiels et affiche le total réel des activités sélectionnées. Pour obtenir une simulation strictement comparable au CE1D officiel, il faudra construire des livrets avec les sous-questions, les pondérations et les critères de correction alignés sur les documents officiels.

## 8. Limites et suite du travail

- L’audit statistique valide le générateur et la cohérence structurelle ; il ne remplace pas une relecture pédagogique humaine de chaque énoncé et de chaque explication.
- Les 254 questions sans propriété `calculatorPolicy` explicite restent à étiqueter individuellement pour les activités isolées et les sessions courtes. Le format long est, lui, entièrement couvert par les règles de ses trois livrets.
- Les réponses libres ne sont pas évaluées par intelligence artificielle ; les grilles `written` sont une auto-évaluation guidée.
- Les points des examens générés ne sont pas alignés sur les 130 points officiels tant que les sous-questions et barèmes détaillés n’ont pas été reconstruits.

Aucun changement de schéma Supabase, aucune migration et aucune réinitialisation de profils, parcours ou résultats n’ont été nécessaires. Les données existantes sont préservées.
