# Audit des 50 réussites et badges — V16.78.0

## Périmètre
Audit du moteur de réussites intégré à `renderStudentFeatures()` et des fonctions qui alimentent ses calculs. Le catalogue contient **50 badges intégrés**, avec 50 intitulés et 50 identifiants distincts. Les objectifs personnalisés définis par les parents sont séparés de cette collection.

## Contrôle du catalogue
Les 50 badges couvrent cinq familles :
- Progression : volumes de réponses et évolution des résultats.
- Résultats : précision, réponses parfaites, moyennes et régularité des scores.
- Compétences : diversité des matières, chapitres travaillés et chapitres maîtrisés.
- Régularité : temps de travail, jours actifs et semaines différentes.
- Examens : participation, seuils de résultats et progression entre examens.

Aucun doublon d'identifiant ou d'intitulé n'a été détecté. Les seuils progressifs sont cohérents entre eux : 10/25/50/100/150/200/300/400/500 réponses ; 20/30 chapitres travaillés ; 5/10 chapitres maîtrisés ; 1/2/3/5/10 examens blancs.

## Contrôle des conditions de déblocage
- Les volumes et résultats sont calculés à partir des réponses détaillées enregistrées ; les anciennes tentatives sans détail sont conservées comme une unité historique, conformément à la compatibilité des données antérieures.
- Les moyennes par matière utilisent les points obtenus rapportés aux points possibles.
- La polyvalence exige au moins cinq réponses dans chacune des quatre matières et une moyenne d'au moins 75 % dans chacune.
- Les badges de maîtrise s'appuient sur le moteur de confirmation des chapitres, et non sur une simple visite de chapitre. Les chapitres suivis par compétence exigent les critères configurés et, lorsqu'une validation humaine est requise, cette validation.
- Les badges d'examen utilisent les tentatives enregistrées avec `exam === true`.
- Les badges de régularité s'appuient sur les dates des tentatives et des sessions d'étude. Les seuils de 4 et 5 jours dans une semaine sont volontairement deux paliers distincts.
- Les badges personnalisés sont traités à part ; ils ne changent pas le décompte des 50 badges intégrés.

## Correction technique V16.78.0
Les regroupements par jour utilisaient `toLocaleDateString("en-CA")` et le calcul des semaines convertissait une date locale en UTC. Ces formats pouvaient dépendre du moteur de navigateur ou du fuseau horaire. Une fonction `localDateKey()` explicite (année-mois-jour local) est désormais utilisée pour les regroupements journaliers et hebdomadaires. Cela rend les seuils de jours actifs plus prévisibles, notamment autour des changements de date.

## Points d'attention conservés
- Le badge « En pleine progression » compare la moyenne des réponses de la seconde moitié à celle de la première moitié, sur les réponses datées. C'est un indicateur d'évolution, pas une preuve de progression pédagogique durable ; son libellé et sa description doivent être compris dans ce sens.
- « Bon résultat à un examen blanc » et « Examen remarquable » sont deux paliers (80 % et 90 %) ; ils peuvent être débloqués ensemble, ce qui est intentionnel.
- Les badges déjà obtenus sont conservés définitivement dans le profil, même si les résultats changent ensuite. Cette règle protège les réussites historiques ; une correction future d'un critère ne révoquera donc pas automatiquement un badge déjà acquis.
- La vérification est statique sur le code. Aucun navigateur, compte élève, compte parent, appareil mobile, Supabase ou scénario réel de synchronisation n'a été exécuté.

## Conclusion
Aucun défaut bloquant de logique n'a été identifié dans les 50 critères intégrés. Le seul ajustement appliqué concerne la robustesse du calcul des jours et semaines. Les 50 badges restent distincts et les données de progression ne sont pas migrées ni effacées.
