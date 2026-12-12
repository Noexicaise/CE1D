# Audit ciblé — Algèbre, géométrie et problèmes multi-étapes (V10.41.0)

## Périmètre

Relecture ciblée des questions présentes dans les chapitres d’algèbre, de géométrie, de solides et de calcul/problèmes de la banque mathématique. Cette passe vérifie les calculs, les propriétés mobilisées et l’alignement entre la consigne, l’interface de réponse et le corrigé. Elle ne constitue pas une certification complète de la banque ni une validation par un enseignant.

## Anomalies certaines corrigées

1. **`geometrie-q018` — identification de l’angle droit** : les points A(2 ; 1), B(7 ; 1) et C(2 ; 5) donnent AB horizontal et AC vertical. L’angle droit est donc en A. Le corrigé sélectionnait à tort « rectangle en B » ; la réponse attendue est maintenant « rectangle en A ».
2. **`algebre-q011` — formulation ambiguë** : « le double d’un nombre diminué de 5 » peut se lire comme `2(x − 5)` ou `2x − 5`. La consigne précise maintenant « prendre le double d’un nombre, puis diminuer le résultat de 5 », ce qui correspond sans ambiguïté à `2x − 5`.
3. **`math-calcul-multi-001` — sens du solde** : le calcul disponible déterminait les moyens (participations + aide) moins le coût de la sortie, soit un excédent de 216 €. L’expression « somme qui reste à payer » contredisait le calcul. La consigne demande désormais la somme restant après paiement. Les valeurs et le corrigé sont cohérents : 208 élèves, 1 456 € de participations, 1 636 € avec l’aide, puis 216 € après paiement des 1 420 €.

## Contrôles complémentaires

- **Algèbre** : substitution dans les expressions, réduction, distributivité, factorisation et équations linéaires simples revérifiées sur les questions consultées. Les résultats des corrigés concordent avec les calculs, hormis l’ambiguïté de formulation signalée.
- **Solides** : volumes de pavés droits, cubes, prismes et cylindres ; conversions `cm³`/`dm³`/litres ; propriétés usuelles des faces, arêtes et sommets revérifiées sur les questions consultées. Les calculs concordent avec les corrigés.
- **Grandeurs et proportionnalité** : conversions, échelles, vitesses, débits, prix unitaires, recettes et évolutions successives vérifiés sur les questions consultées. Les valeurs numériques concordent.
- **Géométrie** : autres questions examinées sur les angles, symétries, quadrilatères, triangles et coordonnées ; aucune autre erreur certaine n’a été retenue dans cette passe ciblée.

## Limites et points de vigilance

- La vérification ne remplace pas une relecture complète des figures, patrons et constructions dans le navigateur ; les éléments visuels doivent encore être contrôlés en situation réelle.
- Les réponses ouvertes courtes et les justifications peuvent dépendre de la tolérance du correcteur applicatif (accents, variantes de formulation, unités et séparateurs décimaux). Aucun changement global du moteur de correction n’a été effectué.
- L’adéquation fine au niveau attendu du CE1D et la qualité des distracteurs nécessitent une validation enseignante.

## Compatibilité

Les changements concernent deux champs de contenu et une correction de réponse dans la banque mathématique. Aucun barème, historique de tentative, donnée élève, critère de réussite ou schéma Supabase n’est modifié. Aucune migration ni réinitialisation. Le README et le CHANGELOG restent cumulatifs.
