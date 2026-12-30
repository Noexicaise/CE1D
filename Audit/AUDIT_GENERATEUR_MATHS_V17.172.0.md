# Audit technique — Cap CE1D 2027 — V17.172.0

Date : 30/12/2026  
Base : archive `V17.171.0.zip` (fichier `CE1D/index.html` identique à la pièce jointe `index(1).html`).

## 1. Corrections de la banque de mathématiques

- 455 questions éligibles à l’examen blanc.
- 100 questions ne possédaient pas de `taxonomy.socleDomain` explicite. Un domaine a été ajouté à chacune, à partir du domaine technique, du contenu de la question et de la grille officielle de répartition CE1D.
- Répartition des 100 ajouts : Nombres 57, Solides et figures 30, Grandeurs 9, Traitement de données 4.
- Les 5 questions portant sur les suites et régularités sont rattachées à **Nombres**.
- La question originale sur l’invariance du périmètre est rattachée à **Grandeurs**.
- Les autres questions ont été rattachées au domaine correspondant à leur contenu : Nombres, Solides et figures, Grandeurs ou Traitement de données.
- Aucun identifiant individuel de compétence Socles n’a été inventé pour les questions qui n’en disposaient pas.

Répartition de la banque après correction :

| Domaine | Questions | Points |
|---|---:|---:|
| Nombres | 178 | 296 |
| Solides et figures | 122 | 194 |
| Grandeurs | 66 | 112 |
| Traitement de données | 89 | 128 |
| **Total** | **455** | **730** |

## 2. Restauration du visuel officiel CE1D 2025

- Le schéma original du cylindre de la question 13 du livret 2 a été extrait de la page officielle du sujet 2025.
- Le visuel est associé aux deux sous-questions `official-math-2025-q13a` et `official-math-2025-q13b`.
- Fichier : `assets/official/2025/question-13-original.png` (993 × 1404).
- Le fichier est référencé dans le service worker pour le cache hors ligne.
- Audit des visuels de la banque de mathématiques : 116 références `src` contrôlées, aucune ressource manquante après restauration.

## 3. Générateur d’examens

### Modifications

- La signature d’un modèle de question tient désormais compte de la compétence et du type d’exercice, en plus de l’énoncé normalisé. Cela évite de fusionner des questions distinctes qui partagent un libellé générique.
- Le solveur compare 10 combinaisons respectant exactement le nombre de questions et le barème total par programmation dynamique, puis affine la meilleure par échanges contrôlés de 1 à 3 questions.
- Chaque échange conserve le nombre de questions et le total de points.
- L’objectif accorde un poids égal à la répartition des domaines et à celle des profils de tâches.
- Les questions des examens récents sont triées après les questions fraîches et fortement pénalisées. Elles ne sont réintroduites que si la banque fraîche ne permet pas de composer 41 questions totalisant 130 points.
- Lorsque le premier livret frais est inférieur à 15 points, une recherche exhaustive de combinaisons de cinq questions choisit celle qui réutilise le moins possible de questions récentes tout en respectant le plafond de 19,5 points.
- Les questions du premier livret restent exclues des livrets 2 et 3.

### Test de 30 générations indépendantes

Résultat : **30/30 générations conformes**.

Contrôles effectués pour chaque génération :
- 41 questions ;
- 130 points ;
- 5 questions au livret 1, calculatrice interdite ;
- 36 questions aux livrets 2 et 3, calculatrice autorisée ;
- 41 identifiants distincts ;
- 41 modèles de question distincts.

Écarts par rapport aux cibles officielles 2026 :
- domaines : écart maximal de 3 points ; écart absolu moyen de 0,67 point par domaine ;
- profils de tâches : écart maximal de 3 points ; écart absolu moyen de 0,75 point par profil. Le temps moyen mesuré sur 30 générations Node était d’environ 0,47 seconde par examen dans cet environnement de test.

Ces écarts sont mesurés sur les points, pas sur le nombre de questions.

### Test de l’historique

Trois examens ont été générés successivement, en transmettant au générateur les identifiants des deux examens précédents.

- Examen 1 : 41 questions, 130 points.
- Examen 2 : 41 questions, 130 points ; 5 questions réutilisées par rapport à l’examen 1.
- Examen 3 : 41 questions, 130 points ; 28 questions réutilisées par rapport à l’union des examens 1 et 2.

Une optimisation entière indépendante a calculé les minima structurels de réutilisation pour ces deux situations : **5** puis **28**. Le générateur atteint ces deux minima dans le scénario testé. Le calcul du minimum imposait 41 questions, 130 points, cinq questions de livret 1, un barème de 15 à 19 points au livret 1 et l’unicité des modèles ; il n’imposait pas les répartitions domaine/tâche.

Conclusion : la répétition de 28 questions au troisième examen n’est pas due à un contournement du générateur. Elle résulte de la capacité actuelle de la banque à fournir assez de questions à forte valeur en points tout en conservant le format officiel. Réduire ce nombre nécessiterait d’enrichir la banque avec de nouvelles questions de qualité et de barèmes adaptés.

## 4. Contrôles de livraison

- `VERSION.txt` : 17.172.0.
- Pieds de page application et impression : 17.172.0 — 30/12/2026.
- `manifest.webmanifest` : 17.172.0.
- Service worker : cache `cap-ce1d-v17-172-0`.
- Les 368 chemins déclarés dans le cache du service worker existent dans l’arborescence.
- Syntaxe JavaScript des trois blocs inline vérifiée avec `node --check`.
- Syntaxe du service worker vérifiée avec `node --check`.

## 5. Limites restantes

- La présence d’un domaine Socles explicite pour les 455 questions ne signifie pas que chaque question dispose d’une référence détaillée à une compétence individuelle. Les références absentes n’ont pas été inventées.
- La diversité inter-examens reste limitée par le nombre de questions à barème élevé dans la banque. Le générateur privilégie les questions fraîches, puis minimise les répétitions nécessaires pour préserver le format de 41 questions et 130 points.
- Le contrôle navigateur graphique n’a pas pu être finalisé dans l’environnement de test headless ; les contrôles de syntaxe et les tests directs du générateur ont, eux, abouti.

