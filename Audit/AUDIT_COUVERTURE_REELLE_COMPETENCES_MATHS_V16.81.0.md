# Audit de couverture réelle des compétences — Mathématiques — V16.81.0

## Objet et méthode

Audit statique de la banque mathématique de l’archive V16.80.0. Les 285 questions ont été parcourues au niveau de l’item, en distinguant :
- `competencyId` / `competencyName` : compétence parente utilisée par l’application pour regrouper les preuves de maîtrise ;
- `taxonomy.competency` : compétence ou micro-compétence annoncée au niveau de la question ;
- `soclesCompetencies` et `soclesMappingType` : rattachement au référentiel enregistré sur l’item ;
- difficulté, format et politique de calculatrice.

Cette distinction est essentielle : plusieurs micro-compétences peuvent légitimement dépendre d’une compétence parente commune. Une différence d’identifiant n’est donc pas, à elle seule, une erreur pédagogique.

## Résultat quantitatif

- **285 questions**, réparties dans **9 chapitres**.
- Les champs `competencyId`, `competencyName`, `competencyDescription`, `competencySourceId`, `soclesMappingType` et `calculatorPolicy` sont renseignés sur les 285 items.
- **138 identifiants distincts** apparaissent dans `taxonomy.competency` : granularité fine, à ne pas confondre avec 138 compétences autonomes du référentiel.
- **13 questions n’ont aucun code dans `soclesCompetencies`**. C’est une lacune de correspondance documentaire, pas la preuve que leur contenu est hors référentiel.
- Répartition des niveaux 3 par chapitre :
- **Nombres, numération et divisibilité** : 24 questions ; niveaux {1: 8, 2: 12, 3: 4}.
- **Calcul numérique et priorités opératoires** : 25 questions ; niveaux {1: 7, 2: 14, 3: 4}.
- **Calcul littéral et équations** : 28 questions ; niveaux {1: 6, 2: 16, 3: 6}.
- **Géométrie plane et transformations** : 51 questions ; niveaux {1: 8, 2: 25, 3: 18}.
- **Solides, vues, patrons et volumes** : 34 questions ; niveaux {1: 7, 2: 21, 3: 6}.
- **Grandeurs, mesures et proportionnalité** : 38 questions ; niveaux {1: 7, 2: 20, 3: 11}.
- **Fractions et nombres rationnels** : 24 questions ; niveaux {1: 4, 2: 15, 3: 5}.
- **Statistiques et traitement de données** : 40 questions ; niveaux {1: 10, 2: 22, 3: 8}.
- **Probabilités et expériences aléatoires** : 21 questions ; niveaux {1: 9, 2: 10, 3: 2}.

## Items sans rattachement Socles explicite

- **algebre Q26** — Résous l’équation 3(x + 4) = 30. Développe si tu le souhaites, puis vérifie la valeur trouvée dans l’équation de départ. (compétence item : `math_algebre_equations` ; compétence parente : `math_algebre_equations`).
- **algebre Q27** — Un élève développe l’expression −2(3x − 5) et écrit : −6x − 10. Explique son erreur, puis donne le développement correct. (compétence item : `math_algebre_expressions` ; compétence parente : `math_algebre_expressions`).
- **algebre Q28** — Un nombre est augmenté de 7, puis le résultat est multiplié par 3. On obtient 42.\n1) Choisis une lettre pour représenter le nombre. 2) Écris l’équation correspondant à l’énoncé. 3) Résous-la et vérifie ta réponse. (compétence item : `math_algebre_equations` ; compétence parente : `math_algebre_equations`).
- **proportion Q31** — Un rectangle mesure 4 cm sur 6 cm. On réalise un agrandissement de rapport 1,5. Détermine les nouvelles dimensions, puis l’aire du rectangle agrandi. Explique pourquoi l’aire n’est pas simplement multipliée par 1,5. (compétence item : `math_m40` ; compétence parente : `math_grandeurs_agrandissements`).
- **proportion Q32** — Une affiche rectangulaire mesure 30 cm sur 20 cm. Elle est réduite avec un rapport de 0,4. Calcule les dimensions de la nouvelle affiche, son périmètre et son aire. Compare le rapport des périmètres et celui des aires avec le rapport de réduction. (compétence item : `math_m40` ; compétence parente : `math_grandeurs_agrandissements`).
- **proportion Q33** — Pour préparer 6 portions d’une recette, il faut 450 g de riz. La quantité de riz est proportionnelle au nombre de portions.\nQuelle masse de riz faut-il pour 10 portions ? Explique le coefficient ou la méthode utilisée. (compétence item : `math_grandeurs_proportion` ; compétence parente : `math_grandeurs_proportion`).
- **proportion Q34** — Un taxi facture un forfait fixe de 4 € auquel s’ajoutent 2 € par kilomètre parcouru.\nCalcule le prix d’une course de 3 km et celui d’une course de 6 km. Le prix est-il proportionnel à la distance parcourue ? Justifie ta réponse. (compétence item : `math_grandeurs_proportion` ; compétence parente : `math_grandeurs_proportion`).
- **proportion Q37** — Un cadre rectangulaire mesure 3,5 cm de largeur et 5 cm de longueur sur un dessin. On réalise un agrandissement de rapport 2. Calcule les nouvelles dimensions et le nouveau périmètre. Explique comment le périmètre évolue. (compétence item : `math_grandeurs_agrandissements` ; compétence parente : `math_grandeurs_agrandissements`).
- **fractions Q23** — Une activité rassemble 240 participants. Les 3/8 participent à l’atelier de robotique.\nCombien de participants rejoignent cet atelier ? Combien n’y participent pas ? Présente tes calculs. (compétence item : `math_fractions_calculer` ; compétence parente : `math_fractions_calculer`).
- **fractions Q24** — Lors d’un sondage auprès de 160 élèves, les 3/8 déclarent préférer le vélo pour venir à l’école.\nExprime la fraction 3/8 sous forme décimale et en pourcentage, puis calcule le nombre d’élèves concernés. (compétence item : `math_fractions_comprendre` ; compétence parente : `math_fractions_comprendre`).
- **donnees Q39** — Voici les temps (en minutes) réalisés par 7 élèves lors d’une course : 12 ; 9 ; 15 ; 11 ; 10 ; 14 ; 13. Détermine la médiane. Montre d’abord les valeurs dans l’ordre croissant et explique comment tu repères la valeur centrale. (compétence item : `math_stats_indicateurs` ; compétence parente : `math_stats_indicateurs`).
- **donnees Q40** — On relève le nombre de livres lus par 6 élèves pendant un mois : 2 ; 5 ; 3 ; 8 ; 4 ; 14. Calcule la médiane et la moyenne. Explique pourquoi ces deux indicateurs ne donnent pas la même information. (compétence item : `math_stats_indicateurs` ; compétence parente : `math_stats_indicateurs`).
- **probabilites Q21** — Une pièce équilibrée est lancée 20 fois. On obtient 14 fois pile. Un élève affirme : « La probabilité d’obtenir pile est donc de 14/20, soit 70 %. » Explique ce qui est correct et ce qui est incorrect dans son raisonnement. Donne la probabilité théorique d’obtenir pile. (compétence item : `math_prob_hasard` ; compétence parente : `math_prob_hasard`).

## Anomalies et points d’attention

### 1. Correspondances Socles manquantes

Les 13 items listés ci-dessus doivent être examinés et rattachés seulement après vérification de leur contenu avec le texte exact du référentiel. Des pistes de correspondance plausibles existent (équations et expressions littérales ; proportionnalité/agrandissements ; fractions appliquées ; statistiques ; interprétation d’une expérience aléatoire), mais cet audit ne les transforme pas en codes officiels sans contrôle du document source.

### 2. Doublon apparent d’énoncé

Dans le chapitre Calcul, deux items ont le même texte après normalisation typographique : « Calcule : 3 + 4 × 5. » et « Calcule : (3 + 4) × 5. ». Il s’agit en réalité de deux expressions différentes ; le contrôle de doublons doit donc comparer les expressions mathématiques, et non supprimer ces items sur la seule base d’une normalisation textuelle trop agressive. Ils illustrent au contraire une paire utile pour les priorités opératoires.

### 3. Couverture de difficulté

Les niveaux 3 sont inégalement répartis. Le chapitre Nombres en compte 4/24, Calcul 4/25, Algèbre 6/28, Géométrie 18/51, Solides 6/34, Grandeurs 11/38, Fractions 5/24, Données 8/40 et Probabilités 2/21. La faiblesse relative en Probabilités (2 items de niveau 3) et en Nombres/Calcul mérite une revue qualitative des tâches, mais pas une augmentation mécanique des niveaux : le niveau doit refléter la complexité réelle et les attendus CE1D.

### 4. Taxonomie fine et compétence parente

Les items utilisent des identifiants taxonomiques parfois très spécifiques, alors que le regroupement de maîtrise repose sur des compétences parentes. La cohérence doit être vérifiée sémantiquement (énoncé, démarche attendue, corrigé), pas seulement par égalité de chaînes. Le présent audit fournit la traçabilité question par question dans le CSV associé.

### 5. Probabilités

Le chapitre comporte 21 questions, dont 20 rattachées au code Socles `65` et une sans code. La présence d’un chapitre dédié ne doit pas être interprétée comme une priorité CE1D équivalente aux domaines les plus représentés dans les épreuves récentes. Le référentiel et les sujets officiels doivent être distingués.

## Décisions prises dans cette version

- Aucun énoncé, choix, réponse, explication, barème, compétence parente, seuil de réussite ou donnée de progression n’a été modifié.
- Aucun code Socles n’a été ajouté par supposition.
- Ajout d’une matrice exhaustive question par question pour rendre les correspondances auditables.
- Les 13 rattachements manquants et les déséquilibres de difficulté sont explicitement documentés pour une passe de validation ciblée.

## Limites

L’archive contient des matrices et rapports historiques faisant référence aux Socles (notamment une matrice mathématique décrivant les pages 22–29 du document fourni), mais le PDF source des Socles n’est pas présent dans cette archive. Les épreuves CE1D complètes 2022–2026 ne sont pas non plus intégrées ici. Cet audit ne certifie donc pas la conformité officielle des codes ni l’exhaustivité du programme. Il s’agit d’un audit interne de structure et de cohérence des métadonnées.

Les contrôles sont statiques : aucun test navigateur, authentification, Supabase, correction IA, impression ou mobile n’a été exécuté.
