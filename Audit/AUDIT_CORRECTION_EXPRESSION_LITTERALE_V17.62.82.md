# Audit – V17.62.82

## Problème observé
Pour la question CE1D 2024, livret 1, Q9A, l’élève saisit plusieurs étapes correctes et termine par « Donc 2a+b ». L’évaluation stricte de la chaîne entière ne reconnaissait pas toujours ce résultat final. Le conseil de chapitre affiché concernait à tort les deux membres d’une équation.

## Correction
- La validation des réponses mathématiques développées examine désormais aussi la dernière ligne après retrait d’un introducteur de conclusion (donc, ainsi, réponse, résultat).
- La question Q9A fournit un conseil spécifique : regrouper les termes semblables et conserver leur partie littérale.
- La remédiation rappelle de traiter séparément les termes en a et en b.

## Limite
Cette correction est déterministe et ciblée. Elle ne délègue pas la notation de cette question à une IA : pour une réduction algébrique simple, une validation mathématique explicite est plus fiable et reproductible. Les réponses équivalentes plus complexes peuvent nécessiter une extension dédiée du moteur mathématique.
