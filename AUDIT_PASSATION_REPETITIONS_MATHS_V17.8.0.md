# Audit des contraintes de passation et des répétitions — V17.8.0

Date : 10 décembre 2026  
Base : V17.7.0

## Défaut corrigé : question imposée malgré l'historique

Le générateur du format long sélectionnait la question de calcul sans calculatrice `math-nombres-livret1-steps-001` depuis l'ensemble de la banque (`all`) plutôt que depuis le pool courant (`source`). Si cette question figurait dans les deux examens précédents et avait donc été exclue par l'historique, elle pouvait néanmoins réapparaître dans le livret 1.

Correctif : la question imposée est désormais recherchée dans le pool courant, qui tient compte des exclusions d'historique. Si elle est exclue, le générateur choisit cinq autres questions du domaine Nombres selon les mêmes contraintes de calculatrice, de points et de diversité de modèles.

## Vérification des contraintes statiques

- Format long : 41 questions.
- Livret 1 : positions 1 à 5, calculatrice interdite.
- Livret 2 : positions 6 à 21, calculatrice autorisée.
- Livret 3 : positions 22 à 41, calculatrice autorisée.
- La sélection du premier livret est limitée au domaine Nombres.
- Plafond du premier livret : 15 % du barème total estimé, avec plafond absolu de 19,5 points.
- Les questions `practice-only` restent exclues.
- L'historique récent est pris en compte par identifiants de questions.

## Contrôle de la question imposée

La question `math-nombres-livret1-steps-001` vaut 2 points, relève du domaine Nombres et indique explicitement « sans calculatrice ». Elle peut être sélectionnée lorsqu'elle n'est pas exclue par l'historique.

## Limites

Le présent audit corrige un défaut concret de répétition et vérifie les contraintes codées. Il ne constitue pas un test navigateur réel ni une validation officielle de la structure complète des livrets. Les durées et barèmes doivent encore être comparés systématiquement aux guides officiels de chaque session, car le format 41 questions/3 livrets est une simulation pédagogique de l'application.

Aucun appel Supabase ou OpenAI n'a été effectué. Aucun changement au login, aux comptes, badges ou progressions.
