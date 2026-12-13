# Audit qualité des barèmes des réponses construites – V17.62.20

Date : 13 décembre 2026  
Périmètre : questions de type `written` des banques Français et Sciences, grilles de critères utilisées par l'auto-évaluation locale introduite en V17.62.19.

## 1. Résultat de l'inventaire

| Matière | Réponses construites | Critères de grille | Grilles dont le total correspond au barème |
|---|---:|---:|---:|
| Français | 95 | 389 | 95/95 |
| Sciences | 84 | 384 | 84/84 |
| **Total** | **179** | **773** | **179/179** |

Toutes les grilles inventoriées comportent des critères textuels et des points positifs ; la somme des points de chaque grille correspond exactement au barème de la question. Aucun énoncé, corrigé, identifiant, pointage ou contenu des banques n'a été modifié dans cette version.

## 2. Défaut fonctionnel identifié : le crédit partiel n'est pas appliqué

L'interface actuelle présente chaque critère sous forme d'une case à cocher. Une case cochée attribue la totalité des points du critère ; une case non cochée attribue zéro. Cette règle est appliquée dans les exercices et les examens chronométrés.

Or, 25 critères de Sciences contiennent explicitement des consignes de crédit partiel (par exemple 0,5 point par élément, 1/3 de point par réponse correcte, ou 0,25 point par condition). Ces indications sont présentes dans le texte des critères, mais le mécanisme de cases à cocher ne les applique pas : l'élève ne peut pas attribuer le crédit partiel annoncé.

Exemples vérifiés :
- `demarche-var01` : le critère annonce 0,25 point par condition pertinente, mais l'interface attribue 1 point entier.
- `matiere-var02` : classement et justification valent chacun 0,5 point dans le texte, mais la case attribue 1 point ou zéro.
- `environnement-var05` : trois calculs doivent chacun valoir 1/3 de point, mais la case attribue 1 point ou zéro.
- `histoire-v1637-q01` : deux pressions valent chacune 0,5 point, mais la case attribue 1 point ou zéro.

Les 748 autres critères (773 au total moins ces 25) restent eux aussi évalués de manière binaire, même si certains critères composés pourraient pédagogiquement justifier une gradation. Le présent audit ne conclut pas que tous doivent être fractionnés : cela nécessite une revue pédagogique critère par critère.

## 3. Conséquence pour l'élève

L'estimation est explicitement présentée comme une auto-évaluation provisoire et non comme une correction objective. Malgré cet avertissement, l'écart entre le barème écrit et le calcul affiché peut produire une estimation trop sévère ou trop généreuse, notamment lorsqu'une réponse est partiellement correcte.

Le problème ne bloque pas la progression et ne remet pas en cause le total des points de chaque question ; il concerne la finesse et la fidélité de l'auto-évaluation.

## 4. Recommandation de correction

Ne pas modifier automatiquement les critères existants. Prévoir un modèle de grille capable de représenter explicitement les sous-éléments et leurs valeurs (par exemple 0,25 / 0,5 / 0,75 / 1 point), puis adapter de façon cohérente :
1. l'affichage dans les exercices et examens ;
2. le calcul local et la validation ;
3. la sauvegarde et la reprise des sélections ;
4. le bilan de l'examen et l'export imprimable ;
5. les anciens brouillons qui contiennent des indices de cases cochées.

Pour chaque critère composé, les sous-éléments doivent être définis à partir du corrigé et du barème de référence, et leur somme doit rester égale au maximum du critère. Ne pas déduire une répartition arbitraire à partir d'une formulation vague.

## 5. Contrôles effectués

- Extraction et analyse de l'objet `DATA` embarqué dans `index.html`.
- Comptage par matière et par type de question.
- Vérification de la présence et de la cohérence arithmétique des grilles.
- Recherche des mentions explicites de crédit partiel dans les critères de Sciences.
- Vérification du mécanisme de rendu et de calcul : cases `data-rubric` / `data-erubric`, fonctions `estimateRubricSelfScore` et `updateRubricEstimate`.
- Aucune connexion à Supabase/OpenAI et aucun test navigateur réel dans le cadre de cet audit.

## Conclusion

La V17.62.19 a supprimé la dépendance obligatoire à l'IA pour poursuivre, mais son auto-évaluation par cases à cocher ne respecte pas encore les consignes de crédit partiel présentes dans 25 critères de Sciences. La prochaine amélioration doit porter sur une notation fractionnable, définie et vérifiable, sans réécrire les barèmes à l'aveugle.
