# Audit transversal — Réussites, compétences et barèmes — V15.23.0

## 1. Périmètre observé

Analyse statique de la banque embarquée et des fonctions de suivi pédagogique :
- 4 matières ;
- 35 chapitres ;
- 858 questions ;
- 306 questions à plusieurs points ;
- aucune question sans `competencyId` dans la banque analysée.

Cet audit vérifie notamment la manière dont les résultats par compétence sont calculés et utilisés pour confirmer les réussites. Il ne constitue pas une validation externe de chaque compétence au regard des référentiels officiels.

## 2. Défaut avéré corrigé

Le suivi par compétence calculait auparavant le pourcentage à partir du nombre de réponses entièrement correctes divisé par le nombre de questions. Cette méthode ne tenait pas compte des points attribués à chaque question.

Conséquence : une question à 1 point et une question à 5 points pesaient le même poids dans la réussite d'une compétence, alors que le score global du chapitre était calculé en points.

### Correction V15.23.0

Le pourcentage d'une compétence est maintenant calculé selon :

`100 × somme des points obtenus / somme des points possibles`

Les points partiels accordés par la correction IA des réponses rédigées sont donc pris en compte. Le nombre de réponses entièrement correctes reste conservé comme indicateur descriptif.

## 3. Rétrocompatibilité

Pour les tentatives anciennes qui contiennent les réponses détaillées, le suivi recalcule le pourcentage par compétence à partir de ces réponses. Lorsque les détails ne sont pas disponibles, l'ancien pourcentage enregistré reste utilisé : aucune donnée historique n'est supprimée.

## 4. Règles de réussite conservées

- Les seuils configurés (75 % ou 85 %) sont inchangés.
- Le nombre minimum de tentatives (2 ou 3 selon la configuration) est inchangé.
- La pondération temporelle des trois tentatives récentes est conservée.
- Les chapitres nécessitant une validation humaine continuent de l'exiger.
- Les badges et réussites restent distincts d'une certification officielle.

## 5. Points de vigilance non modifiés

- La liste des chapitres suivis par compétence n'est pas uniforme entre les matières. Certaines sections sont suivies globalement au niveau du chapitre. Cette différence doit faire l'objet d'une décision pédagogique explicite avant harmonisation.
- Les libellés de compétences sont repris des données de la banque ; leur conformité exacte aux référentiels officiels doit être vérifiée séparément.
- Les critères de réussite sont des indicateurs de progression internes à l'application, pas des seuils officiels CE1D.

## 6. Vérifications

Les contrôles statiques doivent vérifier :
- la syntaxe JavaScript ;
- la cohérence des versions dans le pied de page, `VERSION.txt`, manifeste et service worker ;
- le maintien de 858 questions et de 35 chapitres ;
- l'intégrité de l'archive.

Aucun test navigateur complet ni appel réel à OpenAI/Supabase n'est revendiqué dans cet audit.
