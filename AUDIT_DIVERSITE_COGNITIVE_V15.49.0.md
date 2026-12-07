# Audit de la variété cognitive des exercices — V15.49.0

## Périmètre et méthode
Audit statique des 858 questions et 79 compétences internes. Trois indicateurs ont été croisés : niveaux de difficulté déclarés (1 à 3), formats techniques déclarés (`exerciseType`) et étape pédagogique (`learningStage`). Une similarité lexicale Jaccard des mots des consignes, après retrait du balisage HTML et de quelques consignes d’écoute répétitives, sert uniquement à repérer des paires candidates. Elle ne mesure pas directement le raisonnement requis.

## Résultats transversaux
- Questions analysées : **867** dans **81 compétences**.
- Étapes pédagogiques déclarées : **{'practice': 867}**.
- Compétences avec plusieurs niveaux déclarés : **78/81**.
- Compétences n’ayant qu’un seul format technique : **14/81**.
- Paires de consignes candidates à la revue : **24** (similarité lexicale ≥ 0,68).

## Constats par matière
- **Français** : plusieurs compétences de lecture, d’écoute et de conjugaison sont uniquement au format QCM. Ce n’est pas automatiquement un défaut cognitif, mais les formats seuls ne démontrent pas la capacité à justifier, reformuler ou transférer. Les consignes d’écoute contiennent des blocs de script communs qui gonflent mécaniquement la similarité lexicale ; ces paires doivent être relues à partir de la question réellement posée.
- **Mathématiques** : les compétences `math_grandeurs_echelles` et `math_grandeurs_agrandissements` n’ont que deux questions chacune et sont toutes deux en réponse construite. Plusieurs paires portent sur la même procédure avec des valeurs différentes (calculs, proportionnalité, volume de pavé droit). Ce sont des exercices d’entraînement utiles, mais ils ne suffisent pas à démontrer le transfert à une situation nouvelle.
- **Sciences** : diversité des formats plus large dans les compétences examinées. La variété de format ne remplace toutefois pas une analyse des variables, des preuves, de la conception d’expérience et de l’interprétation des résultats.
- **Néerlandais** : les compétences de compréhension mobilisent plusieurs formats, mais le vocabulaire est majoritairement en QCM. Pour les tâches d’écoute, vérifier que les items évaluent des informations différentes et pas uniquement la restitution d’un même script.

## Problème de taxonomie pédagogique
- Les 867 questions portent actuellement l’étape `learningStage: practice`. Il n’existe donc pas de distinction exploitable dans les données entre découverte guidée, entraînement, réinvestissement et transfert.
- Les niveaux 1, 2 et 3 existent dans la banque, mais une gradation déclarée ne garantit pas que la difficulté augmente réellement ni que le raisonnement change.
- Les formats techniques (`choice`, `written`, `table`, `construction`, etc.) ne sont pas des catégories cognitives : deux QCM peuvent exiger des raisonnements très différents, et deux formats différents peuvent tester le même automatisme.

## Décision
- Aucun exercice, corrigé, barème ou compétence n’a été modifié dans cette version : les signaux heuristiques doivent être arbitrés pédagogiquement avant toute réécriture.
- Priorité de révision : enrichir les deux compétences mathématiques à deux questions ; varier les tâches de justification et de transfert en français ; différencier explicitement les étapes d’apprentissage dans la taxonomie ; puis vérifier les paires proches listées dans le CSV.
- Le critère de maîtrise V15.48.0 (deux questions distinctes dans les trois tentatives récentes) reste en place. Il constitue un garde-fou minimal, pas une preuve de diversité cognitive.

## Limites
- Similarité lexicale = outil de présélection, avec faux positifs possibles (notamment les scripts d’écoute) et faux négatifs possibles (mêmes procédures exprimées différemment).
- L’analyse des contenus de réponses, distracteurs, corrigés, documents visuels et barèmes n’est pas entièrement automatisée.
- Aucun appel OpenAI/Supabase et aucun test navigateur n’ont été réalisés.

## Contrôles automatisés
- [x] **4 matières présentes** — Français, mathématiques, sciences et néerlandais
- [ ] **858 questions dans le périmètre** — 867 questions
- [ ] **79 compétences internes** — 81 groupes de compétences
- [x] **Taxonomie de niveau renseignée** — Chaque compétence possède au moins un niveau déclaré
- [x] **Aucun identifiant non classé** — Toutes les questions sont rattachées à un identifiant
- [x] **Variété des niveaux non uniforme** — 78/81 compétences ont plusieurs niveaux déclarés
- [x] **Paires proches isolées pour revue** — 24 paires candidates, seuil Jaccard ≥ 0,68 ; pas assimilées à des doublons certains

## Annexes
- `validation/audit-diversite-cognitive-v15.49.0.csv` : profil de chaque compétence.
- `validation/paires-proches-v15.49.0.csv` : paires de consignes candidates à la revue humaine.
- `scripts/audit-cognitive-diversity-v15.49.0.py` : script reproductible.
