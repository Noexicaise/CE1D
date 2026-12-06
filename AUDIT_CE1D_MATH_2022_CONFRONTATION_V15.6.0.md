# Audit de confrontation — Mathématiques CE1D 2022 / banque Cap-CE1D — V15.6.0

Date : 06/12/2026  
Base applicative : V15.5.0  
Source officielle examinée : `2022_CE1D_MATH_correction.pdf` (guide de passation et grilles de correction, en particulier pp. 7–8 et 20–31).  
Périmètre : confrontation des attendus, des modalités de correction et de la couverture de la banque mathématique. Cet audit ne prétend pas certifier les 255 exercices ni reproduire le sujet officiel.

## 1. Modalités officielles de l'épreuve 2022

Le guide 2022 décrit deux blocs de 100 minutes :
- Bloc 1 / livret 1 : calculatrice interdite ;
- Bloc 2 / livret 2 : calculatrice autorisée.

Cette organisation historique ne doit pas être confondue avec le format long 2026 déjà documenté dans `AUDIT_COUVERTURE_MATHEMATIQUES.md`, qui comporte trois livrets et une répartition différente des durées et de l'autorisation de la calculatrice. Les deux formats ne sont donc pas interchangeables.

## 2. Attendus visibles dans les grilles 2022

Les grilles de correction (pp. 20–31) confirment plusieurs principes structurants :
- Une méthode différente ou une démarche équivalente à celle du solutionnaire doit pouvoir être reconnue ; des crédits partiels peuvent être attribués.
- Pour les constructions, la maîtrise du concept prime sur la précision graphique pure.
- Les démarches sont valorisées séparément des résultats : équations, calculs d'aires, proportionnalité, problèmes à étapes et justifications géométriques comportent des critères intermédiaires.
- Les erreurs ne sont pas systématiquement répercutées sur toutes les étapes suivantes : plusieurs grilles précisent qu'une erreur ne pénalise que l'étape concernée.
- Des réponses alternatives sont explicitement admises lorsque la démarche est équivalente ; certaines grilles acceptent même une valeur différente si elle témoigne de la propriété attendue et respecte l'intention de l'item.

## 3. Cartographie thématique du sujet 2022 vers la banque V15.5.0

La banque contient 255 questions réparties dans neuf chapitres. Le tableau ci-dessous indique une couverture thématique observée dans la banque ; il ne signifie pas que les items sont identiques aux questions officielles.

| Attendu repéré dans le corrigé 2022 | Chapitre(s) de la banque | Constat |
|---|---|---|
| Repérage dans un plan, coordonnées, nombres relatifs | Nombres ; Géométrie | Couverture présente |
| Calculs numériques et fractions | Calcul ; Fractions | Couverture présente |
| Puissances et écritures numériques | Nombres ; Calcul | Couverture présente, à vérifier par niveau de complexité |
| Vérification d'une affirmation par substitution | Algèbre | Couverture présente |
| Résolution d'équations avec démarche et crédits partiels | Algèbre | Couverture présente ; préserver la distinction démarche/résultat |
| Nombres premiers, décomposition et PPCM | Nombres | Couverture présente |
| Expressions littérales, réduction et distributivité | Algèbre | Couverture présente |
| Identités remarquables mobilisées explicitement en Q27 (différence de deux carrés et carré d'une différence) | Algèbre | **Lacune à traiter** : aucune question de la liste actuelle ne cible explicitement ces deux identités remarquables |
| Aires, rapports d'aires et figures géométriques | Géométrie ; Grandeurs | Couverture partielle à contrôler sur les figures et les démarches |
| Proportionnalité, règle de trois et pourcentages | Grandeurs ; Données | Couverture présente |
| Angles, triangles, quadrilatères et propriétés des diagonales | Géométrie | Couverture présente |
| Constructions : médiatrices, cercles, bissectrices, parallélogrammes | Géométrie | Couverture présente sous forme de constructions numériques/repérées ; validation visuelle nécessaire |
| Moyennes, fréquences et lecture de données | Données | Couverture présente |

## 4. Points d'attention pour le moteur de correction

La correction automatique actuelle ne peut pas être assimilée à la grille officielle 2022. En particulier :
1. Les questions `written` évaluées par critères doivent continuer à attribuer les points critère par critère, sans réduire toute la réponse à une comparaison de chaîne.
2. Pour les questions textuelles courtes, les variantes mathématiquement équivalentes doivent être définies explicitement dans `accepted` lorsque c'est nécessaire ; la tolérance lexicale générale ne remplace pas une analyse mathématique.
3. Les constructions doivent être évaluées sur les propriétés attendues et les étapes observables, pas uniquement sur la proximité visuelle brute.
4. Les questions à plusieurs étapes doivent permettre une correction locale des erreurs et éviter la pénalisation en cascade lorsque les étapes ultérieures restent cohérentes.
5. L'IA de correction des productions écrites peut fournir une appréciation argumentée, mais ne doit pas être présentée comme une reproduction certifiée de la correction officielle.

## 5. Priorité pédagogique issue de cette confrontation

**Priorité haute : ajouter une séquence dédiée aux identités remarquables**, au minimum :
- reconnaître et développer `(a-b)²` et `(a+b)²` ;
- reconnaître et factoriser `a²-b²` ;
- distinguer une identité remarquable d'une distributivité simple ;
- expliquer ou vérifier une transformation par développement.

Cette priorité découle directement de la présence de ces formes dans la question 27 du livret 2 de 2022. Il est préférable de créer des exercices gradués avec corrigés détaillés plutôt que de considérer la factorisation simple déjà présente comme une couverture suffisante.

## 6. Limites

- La confrontation a porté sur le guide de correction 2022 fourni et sur la structure de la banque de la V15.5.0 ; elle ne constitue pas encore une confrontation exhaustive des cinq sujets 2022–2026.
- Les figures des sujets doivent être contrôlées visuellement en parallèle des textes extraits.
- Les formats courts de la banque ne reproduisent pas nécessairement les barèmes et la pondération des livrets officiels.
- Aucune équivalence item-à-item avec le CE1D officiel n'est revendiquée.

## 7. Conclusion

La banque couvre déjà la majorité des domaines repérés dans le corrigé 2022, mais une lacune nette ressort en algèbre : les identités remarquables ne sont pas explicitement entraînées. Les règles officielles de correction plaident également pour un renforcement de la correction par étapes, des méthodes alternatives et des crédits partiels. Le format 2022 (2 × 100 minutes, calculatrice interdite puis autorisée) doit rester distinct du format 2026 à trois livrets.


## Addendum V15.7.0 — Requalification selon la pondération temporelle

La conclusion de priorité sur les identités remarquables doit être lue comme un constat issu de la session 2022 uniquement. Selon la méthode désormais adoptée, 2022 ne représente que 5 % du poids comparatif. Il faut vérifier les sujets et guides 2023 à 2026 ainsi que le référentiel applicable à 2027 avant de décider d'ajouter ou de prioriser cette séquence. La présence en 2022 demeure un indice historique, pas une preuve suffisante de priorité actuelle.
