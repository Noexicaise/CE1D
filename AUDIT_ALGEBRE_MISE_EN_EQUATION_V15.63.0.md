# Audit algèbre et mise en équation — V15.63.0

## Périmètre observé
La banque comporte déjà un noyau d'algèbre avec expressions littérales, réduction/développement/factorisation, équations et problèmes contextualisés. Les questions `algebre-q001` à `algebre-q024` sont présentes dans le fichier applicatif ; les items `algebre-q021`, `algebre-q022` et `math-algebre-multi-001` incluent notamment des réponses construites et de la modélisation. Le chapitre ne se limite donc pas à la résolution mécanique d'équations.

## Points de vigilance
- Distinguer l'expression littérale (modèle) de l'équation (égalité à résoudre).
- Exiger une définition explicite de l'inconnue et une interprétation de la solution.
- Pour les problèmes de tarifs ou de catégories, vérifier la cohérence entre le nombre total, le prix unitaire et le total payé.
- Les exercices d'identités remarquables doivent être reliés à la transformation d'expressions et non présentés comme une compétence isolée.
- Ne pas considérer une réponse numérique correcte comme preuve suffisante du raisonnement.

## Atelier ajouté
`atelier-algebre-mise-en-equation.html` propose quatre situations originales :
1. abonnement fixe + coût par entrée : P = 18 + 5n, puis substitution n=7 ;
2. billets adultes/jeunes : 9x + 6(14-x) = 102, solution 6 adultes et 8 jeunes ;
3. deux entiers consécutifs : x + (x+1) = 57, solution 28 et 29 ;
4. deux tarifs : 12+4h = 6+5h, seuil h=6, puis comparaison pour 8 heures.
Les solutions ont été recalculées : 53 €, 6/8 billets, 28/29, seuil 6 h ; pour 8 h, 44 € contre 46 €.

## Limites
L'atelier est un complément non noté. Il n'ajoute aucune question à la banque et ne change ni les examens blancs ni le correcteur IA. Les contrôles techniques sont statiques ; aucun test navigateur réel ni validation externe par un enseignant n'est revendiqué. Aucun appel à OpenAI ou Supabase n'a été effectué.
