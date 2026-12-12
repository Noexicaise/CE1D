# Audit pédagogique — Probabilités et expériences aléatoires — V15.65.0

## 1. Périmètre

Audit ciblé du chapitre `probabilites` dans la banque de mathématiques de V15.64.0, de sa théorie, de ses 19 questions identifiées par leur préfixe `probabilites-q`, et de la progression proposée. Ajout d'un atelier autonome, non noté, sans insertion de questions dans la banque.

## 2. Couverture relevée dans la banque

Les identifiants recensés couvrent : expérience aléatoire et hasard, univers et issues, événement contraire, équiprobabilité, dénombrement, calcul de probabilités, écritures décimales ou fractionnaires, et questions à réponse construite. La théorie du chapitre expose les notions d'expérience aléatoire, issues, univers, événements impossible/certain/contraire et la règle favorable/possible en situation équiprobable.

La précédente analyse V15.22.0 signalait déjà un point de vigilance pédagogique : ne pas confondre probabilité théorique et fréquence observée. Le chapitre actuel dispose de questions sur le hasard et les probabilités, mais un exercice explicite de fréquence expérimentale et d'interprétation de la variabilité reste utile. L'atelier renforce aussi l'explicitation du dénombrement ordonné de deux lancers.

## 3. Atelier ajouté

`atelier-probabilites.html` comporte quatre situations, corrigés adultes repliés et barème indicatif de 18 points :

1. Sac de 8 jetons : issues élémentaires, probabilité d'un événement, événement contraire et événement impossible.
2. Dé équilibré : univers, événement pair, événement « supérieur à 4 » et justification de l'équiprobabilité.
3. 40 lancers d'une pièce : probabilité théorique 1/2, fréquence observée 18/40 = 45 %, absence de conclusion hâtive et tendance de la fréquence sur un grand nombre d'essais.
4. Deux lancers de pièces : distinction de l'ordre, quatre issues équiprobables, « exactement une fois pile » et différence entre une issue ordonnée et un événement regroupant plusieurs issues.

## 4. Contrôle mathématique

- Sac : 4/8 = 1/2 ; non-bleu = (4+1)/8 = 5/8.
- Dé équilibré : pair = 3/6 = 1/2 ; strictement supérieur à 4 = 2/6 = 1/3.
- Pièce : fréquence pile = 18/40 = 9/20 = 45 %, à distinguer de la probabilité théorique de 50 %.
- Deux pièces : univers de quatre couples ordonnés ; exactement un pile = 2/4 ; deux faces identiques = 2/4 ; pile puis face = 1/4.

## 5. Sélection, notation et limites

L'atelier est une page autonome liée au chapitre. Il n'ajoute aucune question à la banque et ne modifie ni la sélection des examens blancs, ni les points, ni les réussites, ni le correcteur IA. Les corrigés sont destinés à l'adulte accompagnant. Le contenu est un entraînement original et ne prétend pas reproduire une question officielle du CE1D.

L'audit est statique : il ne constitue pas une validation par un enseignant, ni un test navigateur, ni un test réel de Supabase ou de l'API OpenAI. Aucun appel à ces API n'est effectué.
