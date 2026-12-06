# Audit ciblé — géométrie et grandeurs — V15.15.0

Date : 6 décembre 2026  
Base : Cap-CE1D V15.14.0  
Références : Socles de compétences – Formation mathématique, troisième étape ; guide de correction CE1D Mathématiques 2026 (tableau des compétences évaluées, notamment FS3-41 et G2-55, et critères des questions 12, 13, 19 et 20). Les sujets 2025 et 2026 sont prioritaires selon la pondération dégressive commune (40 % / 30 % / 15 % / 10 % / 5 %).

## 1. Constat pédagogique

### Géométrie

La banque contient déjà des exercices de reconnaissance des figures, de calcul d'angles, de symétrie, de coordonnées, de solides, de patrons et de constructions sur repère. Elle propose également des réponses construites sur les propriétés des quadrilatères et les angles d'un triangle.

La comparaison avec le guide 2026 montre toutefois qu'il faut mieux entraîner l'enchaînement explicite des propriétés géométriques. Le guide 2026 mobilise notamment, dans une même démarche, les angles opposés par le sommet, les angles alternes-internes, la somme des angles d'un triangle et les propriétés du parallélogramme. L'élève doit parfois rendre visible la démarche sur la figure.

La banque possède aussi plusieurs variantes de calcul de la troisième amplitude d'un triangle. Elles restent utiles à l'entraînement, mais ne doivent pas être confondues avec une couverture complète des raisonnements géométriques.

### Grandeurs

La banque couvre les conversions, les aires, les périmètres, les échelles, la proportionnalité, les fractions, les vitesses, les recettes et les pourcentages. Le guide 2026 confirme l'intérêt de tâches contextualisées où l'élève compare des offres, calcule plusieurs réductions et justifie le choix final. Il ne suffit donc pas d'évaluer isolément le calcul d'un pourcentage.

## 2. Ajouts V15.15.0

Deux tâches originales de 5 points ont été ajoutées :

| Identifiant | Domaine / compétence | Démarche évaluée | Profil de points |
|---|---|---|---|
| `math-geometrie-paralleles-001` | Solides et figures — Socles 41 | Angles alternes-internes, angles adjacents et angle plat ; explicitation des propriétés | 3 complexes + 2 justification |
| `math-grandeurs-offres-001` | Grandeurs — Socles 55 | Comparer deux promotions, appliquer les réductions dans le bon ordre et argumenter le choix | 3 complexes + 2 justification |

Les deux exercices sont de type `written`, disposent d'un corrigé détaillé et d'une grille critériée totalisant exactement 5 points. Ils suivent donc le mécanisme d'analyse IA obligatoire ; l'auto-évaluation informative ne rapporte aucun point.

## 3. Périmètre du théorème de Pythagore

La question existante `geometrie-q040` demande de calculer l'hypoténuse d'un triangle rectangle avec le théorème de Pythagore. La matrice des compétences du guide de correction 2026 consultée ne mentionne pas explicitement ce théorème parmi les compétences évaluées de l'épreuve.

Décision prudente : la question est conservée dans la banque comme approfondissement facultatif, mais reçoit `examEligibility: practice-only` et n'est plus sélectionnée dans les examens blancs. Cela ne prétend pas démontrer que la notion est absente de tout enseignement possible ; cela évite simplement de la présenter comme un attendu explicite du CE1D sans appui dans la matrice officielle examinée.

Le générateur filtre maintenant explicitement les questions portant cette marque. Le filtre ne supprime pas l'exercice des activités d'entraînement ordinaires.

## 4. État de la banque

| Chapitre | Questions | Points d'exercices |
|---|---:|---:|
| Géométrie plane et transformations | 48 | 93 |
| Solides, vues, patrons et volumes | 34 | 59 |
| Grandeurs, mesures et proportionnalité | 28 | 52 |
| Fractions et nombres rationnels (rattachées à G2) | 22 | 34 |

La banque de mathématiques compte 264 questions et 459 points d'exercices. Les profils pédagogiques agrégés sont : ressources 264 points (57,5 %), tâches simples 74 (16,1 %), tâches complexes 81 (17,6 %), justification/argumentation 40 (8,7 %). Ces pourcentages décrivent la banque d'entraînement, pas le barème officiel de l'épreuve.

## 5. Simulation du générateur

1 000 examens longs ont été simulés avec la sélection mise à jour et l'exercice Pythagore exclu du pool d'examen :

- 41 questions par examen ; répartition des livrets 5 + 16 + 20 ;
- aucun échec structurel observé ;
- aucun doublon de modèle de consigne dans les examens simulés ;
- part moyenne du livret 1 : 9,31 % ; maximum observé : 11,11 %, sous le plafond de 15 % ;
- répartition moyenne des points par domaine : Nombres 41,56 %, Solides et figures 29,18 %, Grandeurs 13,92 %, Traitement de données 15,34 % ;
- répartition moyenne par nature de tâche : ressources 60,56 %, tâches simples 20,34 %, tâches complexes 9,73 %, justification 9,37 %.

Les écarts résiduels sont attendus : les examens sont composés de questions indivisibles et de barèmes entiers. La simulation mesure le comportement du générateur, elle ne remplace pas une validation pédagogique humaine.

## 6. Contrôles techniques

- 841 exercices au total : français 199, mathématiques 264, sciences 152, néerlandais 226.
- 841 identifiants uniques ; 439 QCM contrôlés.
- Profils des 264 questions de mathématiques complets et égaux aux barèmes : 459 points profilés.
- Grilles des deux nouveaux exercices : 5 points chacune.
- Question Pythagore conservée en entraînement et exclue du pool d'examen.
- `scripts/quality-check.py` : OK, avec deux avertissements préexistants sur des consignes identiques.
- `scripts/audit-math-task-profile.py` : OK.
- Syntaxe des scripts JavaScript intégrés : OK.
- Cohérence de VERSION, pied de page, manifeste et cache service worker : vérifiée.
- Archive ZIP : intégrité vérifiée.

Limites : pas de test navigateur réel, pas de test de bout en bout Supabase/OpenAI dans cette livraison. Les deux nouveaux items doivent encore être relus dans le contexte du cours suivi par l'élève.
