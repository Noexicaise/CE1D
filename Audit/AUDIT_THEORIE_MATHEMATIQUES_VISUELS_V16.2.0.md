# Audit approfondi — apprentissage visuel des mathématiques (V16.2.0)

## Objectif
Compléter l'audit de théorie V16.1.0 par une amélioration de la représentation des notions. Le principe retenu est didactique : un schéma doit rendre visible une relation mathématique, une étape ou une propriété ; il ne doit pas être une décoration.

## Modifications intégrées
Neuf représentations vectorielles SVG spécifiques ont été ajoutées aux neuf chapitres de mathématiques. Elles sont affichées dans la zone « À visualiser » déjà prévue dans le parcours de leçon :

| Chapitre | Représentation | Intention pédagogique |
|---|---|---|
| Numération | Tableau de position pour 18,374 | Voir la valeur de position et la décomposition décimale |
| Calcul | Paliers des priorités opératoires | Mémoriser l'ordre et rappeler le calcul de gauche à droite à niveau égal |
| Algèbre | Balance d'équation | Comprendre l'égalité comme équilibre et justifier les opérations sur les deux membres |
| Géométrie | Triangle annoté | Distinguer hauteur, médiane et bissectrice ; rappeler séparément la médiatrice |
| Solides | Pavé droit en perspective | Identifier longueur, largeur, hauteur et formule du volume |
| Grandeurs / proportionnalité | Tableau à deux colonnes de valeurs | Visualiser l'application du même coefficient multiplicateur |
| Fractions | Bande partagée en quatre parts | Relier numérateur, dénominateur, décimal et pourcentage |
| Statistiques | Série ordonnée de cinq valeurs | Localiser la médiane dans une série impaire |
| Probabilités | Sac de cinq boules | Distinguer issues favorables et issues possibles, sous équiprobabilité |

Les schémas sont des SVG intégrés au code de l'application : ils ne nécessitent ni téléchargement d'image, ni appel réseau. Les libellés accessibles (`role="img"` et `aria-label`) sont présents. Les cartes utilisent le composant visuel déjà existant, qui adapte les SVG à la largeur disponible ; un contrôle réel sur plusieurs navigateurs et appareils reste à effectuer.

## Corrections de présentation et de notation
- Le titre de la section géométrie précise désormais les quatre droites remarquables : médiane, hauteur, bissectrice et médiatrice.
- L'exemple de division de puissances utilise une écriture explicite : `5⁴ ÷ 5² = 5² = 25`, plus lisible que l'exposant parenthésé précédent.
- Le dessin géométrique distingue les trois tracés et rappelle dans sa légende que la médiatrice n'est pas nécessairement une droite issue d'un sommet.

## Cohérence mathématique des schémas
- Le tableau de numération représente correctement `18,374 = 10 + 8 + 0,3 + 0,07 + 0,004`.
- La hiérarchie des opérations conserve la règle de traitement de gauche à droite pour les opérations de même priorité.
- La balance illustre une équation sans prétendre que les deux expressions ont une valeur numérique visible indépendamment de l'égalité.
- Le triangle est un schéma de principe ; les longueurs et angles ne sont pas donnés comme des mesures à relever.
- La formule `V = L × l × h` est explicitement rattachée au pavé droit.
- Le tableau proportionnel illustre le coefficient `1,5` appliqué aux deux grandeurs, après reconnaissance de la proportionnalité.
- La représentation `3/4 = 0,75 = 75 %` utilise quatre parts égales dont trois sont colorées.
- La médiane illustrée concerne une série de cinq valeurs déjà ordonnées ; le cas pair reste expliqué dans la légende.
- La probabilité `3/5` est accompagnée de la condition d'équiprobabilité.

## Sources et priorisation CE1D
Le présent lot est un enrichissement visuel de la leçon et ne prétend pas refaire une confrontation exhaustive item par item. La matrice officielle 2022–2026 déjà conservée dans `AUDIT_MATH_CE1D_2022_2026.md` sert de référence de priorisation : pondération dégressive 2026 ×5, 2025 ×4, 2024 ×3, 2023 ×2, 2022 ×1. Elle rappelle les poids par domaine : nombres 39,8 %, solides et figures 30,6 %, grandeurs 14,7 %, traitement de données 15,0 %. Cette pondération guide le temps consacré aux domaines, sans supprimer une compétence prescrite.

## Périmètre préservé
Aucune question, réponse attendue, banque d'examens, règle de notation, progression, profil, correcteur IA, configuration Supabase ou politique RLS n'a été modifiée. Les 285 questions mathématiques sont conservées.

## Contrôles effectués
- Analyse JSON de l'objet `DATA` embarqué dans `index.html`.
- Vérification des neuf chapitres et des 285 questions.
- Vérification de la présence des neuf schémas dédiés et de leurs libellés accessibles.
- Vérification de la structure des SVG (balises et attributs de base) et de la syntaxe JavaScript des scripts extraits.
- Intégrité de l'archive ZIP.

## Limites
Aucun test E2E navigateur, test sur iPhone/Android réel, test d'impression papier, ni test d'authentification/Supabase n'est revendiqué. La géométrie SVG est un dessin explicatif, pas un outil de construction à l'échelle. Les schémas facilitent la compréhension mais ne remplacent pas la manipulation d'instruments (règle, équerre, compas) lorsque la compétence l'exige.
