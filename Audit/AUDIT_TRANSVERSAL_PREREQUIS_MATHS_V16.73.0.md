# Audit transversal des prérequis en mathématiques — V16.73.0

## Périmètre et méthode
Analyse de la banque intégrée à `index.html` et de la matrice `MATRICE_PRE-REQUIS_PROGRESSIONS_V16.11.0.csv` de l’archive V16.72.0. Les neuf chapitres et leurs 285 questions ont été parcourus. Contrôle des volumes, niveaux de difficulté, types d’activités, politiques calculatrice et cohérence de l’ordre des prérequis. Cet audit est une analyse statique du contenu : il ne remplace pas un test de navigation en navigateur.

## 1. Répartition de la banque

| Chapitre | Questions |
|---|---:|
| Nombres | 24 |
| Calcul | 25 |
| Algèbre | 28 |
| Géométrie | 51 |
| Solides | 34 |
| Grandeurs et proportionnalité | 38 |
| Fractions | 24 |
| Statistiques | 40 |
| Probabilités | 21 |
| **Total** | **285** |

La géométrie plane est le plus grand bloc (51 questions), tandis que les probabilités sont le plus petit (21). Les écarts ne prouvent pas à eux seuls un déséquilibre : ils doivent être rapprochés des pondérations des épreuves officielles et du temps réellement consacré à chaque domaine.

## 2. Difficulté et diversité

Les questions portent toutes une difficulté et un niveau taxonomique. La banque contient des niveaux 1, 2 et 3 dans chacun des neuf chapitres. Le niveau 2 est majoritaire dans tous les chapitres ; les niveaux 3 sont moins nombreux, notamment en probabilités (2/21), nombres (4/24) et calcul (4/25). Ces proportions invitent à vérifier que les évaluations de synthèse ne surreprésentent pas les tâches complexes, mais elles ne justifient pas de créer artificiellement des questions difficiles.

Les formats sont variés : QCM, réponses numériques, réponses construites, tableaux, justifications et constructions. Les activités de construction et de justification sont surtout présentes en géométrie et dans une moindre mesure en statistiques. Cette distribution est cohérente avec la nature des tâches, mais les constructions instrumentées doivent rester évaluées avec un protocole adapté (papier/crayon ou vérification humaine selon l’activité).

## 3. Point de vigilance principal : fractions avant proportionnalité

La matrice signale que le chapitre « Grandeurs, mesures et proportionnalité » précède actuellement « Fractions et nombres rationnels ». Or les pourcentages, les partages et certaines situations de proportionnalité mobilisent la représentation fractionnaire, les fractions équivalentes et le calcul d’une fraction d’une quantité.

### Correctif intégré
L’introduction du chapitre « Grandeurs, mesures et proportionnalité » rappelle désormais explicitement :
- de savoir lire une fraction ;
- de reconnaître des fractions équivalentes ;
- de calculer une fraction simple d’une quantité ;
- de revenir au chapitre « Fractions et nombres rationnels » si ces prérequis ne sont pas stabilisés.

Le rappel est non bloquant : il ne change pas l’ordre global des chapitres et ne force pas l’élève à quitter son parcours. La matrice des prérequis a été mise à jour pour refléter cette mesure.

## 4. Autres dépendances à maintenir visibles

- **Calcul → algèbre :** maîtrise des priorités opératoires, des nombres relatifs et des opérations avant transformation d’expressions et résolution d’équations.
- **Géométrie → solides :** propriétés des figures, représentation spatiale et mesures avant vues, patrons et volumes.
- **Grandeurs → solides :** conversions et distinction périmètre/aire/volume avant les problèmes de volumes composés.
- **Nombres et fractions → statistiques :** calculs, fractions et pourcentages utiles à la lecture des fréquences et à certaines moyennes.
- **Dénombrement → probabilités :** dénombrer des cas simples sans introduire prématurément une combinatoire formelle.

Ces dépendances sont des aides de progression, pas des conditions de verrouillage.

## 5. Calculatrice et consignes

Les politiques de calculatrice sont renseignées question par question (mental, autorisée, facultative, recommandée, interdite ou réponse écrite selon les cas). Les cas où la calculatrice est autorisée sont particulièrement fréquents dans les chapitres Solides et Grandeurs. Il faut conserver cette information visible dans l’énoncé et vérifier qu’une question ne devient pas artificiellement difficile à cause d’un calcul numérique non annoncé.

## 6. Limites et suites

- La présente analyse vérifie la structure et les métadonnées des questions ; elle ne constitue pas une relecture humaine exhaustive de chaque solution.
- La correspondance exacte avec les attendus officiels doit continuer à être contrôlée à partir des Socles et des épreuves 2026 en priorité, puis des années antérieures avec pondération dégressive.
- Les tests navigateur, mobile, impression, connexion et persistance Supabase ne sont pas exécutés par cet audit.
- À la prochaine revue, contrôler dans l’interface que le rappel de prérequis est lisible sur mobile et que l’élève peut revenir facilement au chapitre Fractions.

## Conclusion
Le parcours mathématique dispose d’une couverture transversale et de formats diversifiés. Le principal décalage d’ordre identifié — fractions après proportionnalité — est compensé par un renvoi pédagogique explicite, sans modifier la navigation, les comptes, les résultats ni les 285 questions.
