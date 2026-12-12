# Audit transversal des réussites — V14.5.0

## 1. Périmètre

Audit du moteur de réussites sur les quatre matières, à partir de la banque intégrée à l'application :
- 4 matières ;
- 35 chapitres ;
- 832 exercices.

L'audit porte sur la granularité des compétences, le calcul des moyennes récentes, les critères configurables, la validation humaine, l'affichage élève/parent et les badges transversaux.

## 2. Répartition de la granularité

| Matière | Chapitres | Chapitres suivis par compétence | Compétences | Questions suivies par compétence |
|---|---:|---:|---:|---:|
| Mathématiques | 9 | 9 | 23 | 255 |
| Français | 8 | 6 | 23 | 153 |
| Sciences | 8 | 5 | 15 | 116 |
| Néerlandais | 10 | 1 | 2 | 36 |
| **Total** | **35** | **21** | **63** | **560** |

Les 14 autres chapitres restent suivis globalement, soit 272 exercices. Cette décision est conservée : un suivi fin n'est activé que lorsque les regroupements sont suffisamment cohérents.

## 3. Fragilité des petits groupes

17 groupes de compétences contiennent 5 questions ou moins. Les plus petits groupes en comptent 3 :
- Fractions — calculer : 3 questions.
- Plusieurs groupes en français et sciences comptent 4 ou 5 questions.

Conséquence : sur un groupe de 3 questions, une seule erreur représente environ 33 points de pourcentage. Les seuils de 75 % et 85 % peuvent alors produire le même résultat pratique sur une tentative. Le suivi reste utile pour observer une tendance sur plusieurs tentatives, mais ne doit pas être interprété comme une mesure très fine.

Aucune modification automatique des seuils n'est appliquée : les critères restent configurables dans l'espace parent et les seuils historiques sont conservés.

## 4. Règles de calcul vérifiées dans le code

- Les examens blancs sont exclus du calcul des réussites d'entraînement.
- Pour chaque compétence suivie, les trois dernières tentatives comportant cette compétence sont prises en compte.
- La moyenne récente est pondérée : poids 1 pour la plus ancienne, 2 pour la suivante, 3 pour la plus récente.
- Le nombre minimal de tentatives et le seuil de réussite restent configurables par chapitre (2 ou 3 tentatives ; 75 % ou 85 %).
- Dans un chapitre suivi par compétence, le chapitre n'est maîtrisé que si toutes ses compétences sont maîtrisées.
- Pour un chapitre demandant une validation humaine, la validation doit être postérieure ou égale à la dernière tentative du chapitre. Une nouvelle tentative invalide donc une validation devenue obsolète.
- Les badges « Connaisseur des chapitres » et « Maîtrise confirmée » comptent des chapitres maîtrisés, et non un mélange de chapitres et de sous-compétences.
- Le résumé de l'audit parent distingue désormais les unités de suivi (compétences ou chapitres suivis globalement) du nombre de chapitres désactivés ; il ne soustrait plus un nombre de compétences d'un nombre de chapitres.
- Le badge de régularité hebdomadaire exige quatre jours distincts dans une même semaine, du lundi au dimanche.

## 5. Régression technique détectée et corrigée

L'inspection de l'archive V14.4.0 a révélé une régression dans le script principal :
- le littéral `DATA` n'était pas correctement terminé avant la déclaration des fonctions suivantes ;
- un fragment orphelin de fonction subsistait ;
- les constantes `SUBJECT_KEYS`, `LABELS`, `ICONS` ainsi que les fonctions `defaultAchievementCriteria()`, `getAchievementCriteria()` et `renderStudentFeatures()` étaient absentes.

Cette combinaison empêchait l'analyse du script principal et compromettait l'initialisation de l'affichage des réussites. Les trois scripts JavaScript sont désormais syntaxiquement valides. Les fonctions et constantes manquantes ont été restaurées depuis la dernière version complète connue du moteur de badges (V14.2.0), tout en conservant le moteur de compétences plus récent de V14.4.0.

## 6. Conservation des données

- Aucun identifiant de progression n'a été changé.
- Aucun historique d'exercices n'a été supprimé.
- Aucune donnée Supabase n'a été supprimée.
- Les tentatives antérieures à l'activation d'une compétence ne sont pas redistribuées artificiellement vers cette compétence.
- Les critères personnalisés enregistrés sont conservés.

## 7. Contrôles effectués

- Parsing JSON de la banque pédagogique.
- Vérification des effectifs : 255 mathématiques, 199 français, 152 sciences, 226 néerlandais ; total 832.
- Vérification des 63 compétences détaillées et de leurs effectifs.
- Vérification syntaxique avec `node --check` des trois scripts JavaScript intégrés.
- Vérification des versions dans le pied de page, `VERSION.txt`, le manifeste et le cache du service worker.
- Vérification de l'intégrité de l'archive ZIP.

## 8. Limites

Aucun test navigateur complet n'a été exécuté et aucune synchronisation réelle avec un projet Supabase n'a été effectuée dans cet audit. Les contrôles réalisés sont des vérifications statiques et structurelles. Un test fonctionnel de bout en bout doit encore couvrir la connexion élève, l'espace parent, l'enregistrement d'une tentative, la synchronisation et l'affichage des réussites après reconnexion.
