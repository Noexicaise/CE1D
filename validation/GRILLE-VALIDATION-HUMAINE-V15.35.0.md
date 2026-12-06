# Grille de validation humaine — correction IA

**Version : V15.35.0**  
**Statut : propositions à examiner — aucune annotation n'est considérée comme validée.**

## Consignes de revue

- Lire la réponse de l'élève et le critère exact du barème.
- Vérifier si les points proposés sont justifiés par les éléments réellement écrits.
- Ne pas attribuer une démarche qui n'est pas démontrée.
- Accepter une méthode alternative si elle est mathématiquement/scientifiquement valide et répond à la consigne.
- Pour un critère composite, ne pas inventer de demi-point : décider explicitement si une règle de fractionnement est pédagogiquement justifiée.
- Inscrire la décision, la note retenue et une justification dans le CSV.
- Faire valider chaque décision par un enseignant avant de transformer une annotation en référence normative.

## Cas à examiner

### math-pgcd-alternative-factorisation
- Matière : `math`
- Situation : Méthode alternative valide : décomposition en facteurs premiers, puis division pour obtenir les quantités par sachet.
- Question source : Une association prépare des sachets identiques. Elle dispose de 84 crayons et de 126 gommes. Elle veut utiliser tout le matériel, sans reste, en réalisant le plus grand nombre possible de sachets identiques. Combien de sachets peut-elle préparer ? Combien de crayons et de gommes y aura-t-il dans chaque sachet ? Explique ta démarche.
- Réponse fictive : 84 = 2 × 2 × 3 × 7 et 126 = 2 × 3 × 3 × 7. Le plus grand facteur commun est 2 × 3 × 7 = 42. On peut donc faire 42 sachets. 84 ÷ 42 = 2 crayons et 126 ÷ 42 = 3 gommes.
- Proposition actuelle (non validée) : [1, 1, 1]
- Justification proposée : La méthode diffère de l'algorithme d'Euclide mais identifie et calcule correctement le PGCD, puis les deux quantités.
- Décision enseignante : à compléter dans le CSV.

### math-pgcd-partiel-une-quantite
- Matière : `math`
- Situation : Réponse partielle : le PGCD et le nombre de sachets sont corrects ; seule la quantité de crayons est calculée.
- Question source : Une association prépare des sachets identiques. Elle dispose de 84 crayons et de 126 gommes. Elle veut utiliser tout le matériel, sans reste, en réalisant le plus grand nombre possible de sachets identiques. Combien de sachets peut-elle préparer ? Combien de crayons et de gommes y aura-t-il dans chaque sachet ? Explique ta démarche.
- Réponse fictive : Je cherche le PGCD de 84 et 126 : c'est 42. Il y aura 42 sachets. Pour les crayons : 84 ÷ 42 = 2.
- Proposition actuelle (non validée) : [1, 1, 0.5]
- Justification proposée : Les deux premiers critères sont démontrés. Le troisième est partiellement satisfait : une quantité sur deux est correcte, la quantité de gommes manque.
- Décision enseignante : à compléter dans le CSV.

### math-pgcd-result-only
- Matière : `math`
- Situation : Résultat juste sans démarche explicite.
- Question source : Une association prépare des sachets identiques. Elle dispose de 84 crayons et de 126 gommes. Elle veut utiliser tout le matériel, sans reste, en réalisant le plus grand nombre possible de sachets identiques. Combien de sachets peut-elle préparer ? Combien de crayons et de gommes y aura-t-il dans chaque sachet ? Explique ta démarche.
- Réponse fictive : 42 sachets, avec 2 crayons et 3 gommes dans chaque sachet.
- Proposition actuelle (non validée) : [0, 0, 1]
- Justification proposée : Le résultat et les quantités sont corrects, mais la recherche du PGCD n'est pas démontrée. Le barème ne doit pas inférer la démarche.
- Décision enseignante : à compléter dans le CSV.

### science-isolation-methode-alternative
- Matière : `sci`
- Situation : Protocole valide utilisant des sondes numériques et un graphique au lieu de relevés manuels.
- Question source :   🧪 Mission : tester un matériau isolant  
 Une classe souhaite vérifier si un manchon en laine permet de conserver plus longtemps la chaleur d’une boisson. Elle dispose de deux gobelets identiques, de la même quantité d’eau chaude, de deux thermomètres et d’un manchon en laine. 
<div style="margin:14px auto;max-width:620px;padding:10px;border:1px solid #cbd5e1;border-radius:12px;background:#f8fafc">
<svg viewBox="0 0 620 230" role="img" aria-label="Schéma de deux gobelets identiques contenant la même quantité d’eau chaude. Le gobelet A n’est pas isolé et sert de témoin. Le gobelet B est entouré d’un manchon en laine. Les deux sont mesurés avec un thermomètre." style="display:block;width:100
- Réponse fictive : La laine ralentit-elle le refroidissement ? Je pense que oui. Je change seulement la présence du manchon. Le gobelet sans laine est le témoin et celui avec laine est le test. Je garde les mêmes gobelets, le même volume et la même température de départ, dans la même pièce. Deux sondes enregistrent les températures chaque minute pendant vingt minutes. Je répète trois fois et compare les courbes. Si le gobelet isolé refroidit moins vite, les résultats soutiennent l'hypothèse dans ces conditions.
- Proposition actuelle (non validée) : [1, 1, 1, 1, 1, 1]
- Justification proposée : La méthode de mesure est différente de l'exemple mais fournit une comparaison contrôlée, répétée et une conclusion prudente.
- Décision enseignante : à compléter dans le CSV.

### science-isolation-partial-controls
- Matière : `sci`
- Situation : Protocole partiellement complet : variable, témoin et hypothèse présents, mais conditions de comparaison insuffisantes.
- Question source :   🧪 Mission : tester un matériau isolant  
 Une classe souhaite vérifier si un manchon en laine permet de conserver plus longtemps la chaleur d’une boisson. Elle dispose de deux gobelets identiques, de la même quantité d’eau chaude, de deux thermomètres et d’un manchon en laine. 
<div style="margin:14px auto;max-width:620px;padding:10px;border:1px solid #cbd5e1;border-radius:12px;background:#f8fafc">
<svg viewBox="0 0 620 230" role="img" aria-label="Schéma de deux gobelets identiques contenant la même quantité d’eau chaude. Le gobelet A n’est pas isolé et sert de témoin. Le gobelet B est entouré d’un manchon en laine. Les deux sont mesurés avec un thermomètre." style="display:block;width:100
- Réponse fictive : Je veux savoir si la laine garde l'eau chaude. Je pense que le gobelet avec laine refroidira moins vite. Je mets de la laine autour du gobelet B ; A reste sans laine. Je mesure la température au début et à la fin.
- Proposition actuelle (non validée) : [1, 1, 1, 1, 0, 0]
- Justification proposée : La question, l’hypothèse, la variable et les rôles témoin/test sont identifiables. Le critère des conditions contrôlées exige au moins trois conditions : elles ne sont pas citées. Le dernier critère regroupe un protocole cohérent et une conclusion prudente ; la mesure début/fin seule ne suffit pas à démontrer ces deux éléments. Cette proposition doit être discutée avec un enseignant.
- Décision enseignante : à compléter dans le CSV.

### science-isolation-keywords-only
- Matière : `sci`
- Situation : Mots-clés sans relation scientifique ni protocole démontré.
- Question source :   🧪 Mission : tester un matériau isolant  
 Une classe souhaite vérifier si un manchon en laine permet de conserver plus longtemps la chaleur d’une boisson. Elle dispose de deux gobelets identiques, de la même quantité d’eau chaude, de deux thermomètres et d’un manchon en laine. 
<div style="margin:14px auto;max-width:620px;padding:10px;border:1px solid #cbd5e1;border-radius:12px;background:#f8fafc">
<svg viewBox="0 0 620 230" role="img" aria-label="Schéma de deux gobelets identiques contenant la même quantité d’eau chaude. Le gobelet A n’est pas isolé et sert de témoin. Le gobelet B est entouré d’un manchon en laine. Les deux sont mesurés avec un thermomètre." style="display:block;width:100
- Réponse fictive : Laine, chaleur, isolant, thermomètre, gobelet.
- Proposition actuelle (non validée) : [0, 0, 0, 0, 0, 0]
- Justification proposée : La présence de mots du sujet ne démontre ni question, ni hypothèse, ni variable, ni comparaison, ni protocole.
- Décision enseignante : à compléter dans le CSV.

## Points de vigilance identifiés

- **PGCD** : le critère sur les quantités par sachet demande les deux quantités (2 et 3) dans un seul point. Le barème ne précise pas de sous-pondération.
- **Isolation thermique** : le critère 5 exige au moins trois conditions contrôlées et des mesures comparables/répétées. Le critère 6 regroupe protocole cohérent et conclusion prudente.
- Les scores du fichier JSON sont des hypothèses de travail, pas des décisions d'un jury ni des résultats d'un test du modèle.
- Aucun appel OpenAI/Supabase n'a été effectué pour créer cette grille.
