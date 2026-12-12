# Audit fonctionnel — analyse IA et estimation des réponses construites (V15.9.0)

## Décision pédagogique

Pour les questions de type `written`, l’auto-évaluation guidée ne doit pas servir à calculer la note : l’élève peut cocher des critères sans preuve réelle dans sa réponse. Elle est donc conservée comme outil de comparaison au corrigé, mais clairement annoncée comme informative. L’analyse IA devient la seule source d’estimation des points de ces questions dans le résultat de l’exercice.

## Comportement attendu

1. L’élève saisit sa réponse et déclenche l’étape de correction.
2. La grille de critères apparaît sous le titre « Auto-évaluation informative ». Les cases ne sont jamais utilisées dans le calcul des points.
3. L’élève lance l’analyse IA après confirmation explicite de la transmission, avec rappel de confidentialité.
4. La fonction Edge vérifie la session parent, applique le quota, appelle OpenAI et renvoie une appréciation ainsi qu’une estimation par critère.
5. Le serveur borne chaque critère à son maximum et calcule le score global par somme des critères. Un critère omis est conservé avec zéro point.
6. Le résultat de la question est enregistré avec `scoringSource: "ai"` et `aiSuggestedScore`.
7. Si l’analyse échoue, aucun point n’est attribué et le bouton permet de réessayer. L’élève ne peut pas contourner l’étape en validant les cases de l’auto-évaluation.

## Périmètre

- Seules les questions `written` de l’entraînement suivent ce nouveau flux.
- Les QCM, questions numériques, tableaux, constructions, associations et mises en ordre conservent leur correction existante.
- La correction IA des productions écrites longues conserve son flux.
- Les scores IA sont des estimations pédagogiques et doivent être interprétés avec prudence ; ils ne constituent pas une correction officielle.

## Contrôles

Les contrôles statiques et de syntaxe sont effectués sur l’application et la fonction Edge. Le test réel nécessite une session parent Supabase valide, le déploiement de la fonction et une clé API OpenAI configurée.
