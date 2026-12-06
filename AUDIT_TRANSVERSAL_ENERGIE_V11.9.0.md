# Audit transversal du chapitre Énergie – V11.9.0

**Base examinée :** archive complète V11.8.0.
**Périmètre :** théorie du chapitre `energie`, ses 23 activités, les métadonnées pédagogiques et leur cohérence interne.
**Nature de cette livraison :** audit transversal et correction de métadonnées uniquement. Aucun énoncé, corrigé, identifiant d’activité ou barème n’a été modifié.

## 1. Inventaire vérifié

- 23 activités : 15 QCM, 5 réponses rédigées, 2 associations et 1 réponse textuelle numérique.
- Niveaux déclarés : 7 découverte, 11 application, 5 approfondissement.
- Priorités : 14 très hautes, 7 hautes, 2 moyennes. Cette forte concentration en priorité très haute est peu discriminante et mérite une réévaluation globale à la lumière du référentiel et des épreuves réellement travaillées.
- Les 15 QCM valent chacun 1 point. Les activités ouvertes totalisent 5 réponses rédigées, une réponse numérique et deux associations.
- 8 sections théoriques sont présentes.

## 2. Cohérences confirmées

- Les activités sur les circuits fermés, conducteurs/isolants, transformations énergétiques, transferts thermiques, énergie cinétique et forces réciproques sont globalement reliées à des notions expliquées dans le cours.
- Les identifiants `energie-q014`, `energie-var05` et `energie-var08` sont conservés dans la banque.
- Les activités ouvertes de plusieurs points sont accompagnées de réponses attendues et de barèmes d’autoévaluation ; il ne faut pas laisser croire que les productions libres sont corrigées automatiquement.
- Le cours distingue correctement chaleur (transfert d’énergie thermique) et température (état thermique), ainsi que forces réciproques et résultante appliquée à un seul objet.

## 3. Écarts et limites pédagogiques

### 3.1 Optique insuffisamment enseignée

`energie-var07` évalue la réflexion, la réfraction et l’ombre, alors que le cours ne développe pas ces trois notions. La section 6 évoque seulement la lumière et le son comme phénomènes d’observation. C’est un écart théorie-exercice réel. Recommandation : soit ajouter une courte explication illustrée de ces trois phénomènes et les relier au référentiel applicable, soit reclasser/réviser l’activité si ces notions ne sont pas attendues. Ne pas ajouter de théorie sans vérifier l’attendu curriculaire de la classe.

### 3.2 Notions enseignées mais peu ou pas exercées

La section 5 présente masse, poids et pression, mais aucune des 23 activités ne vérifie explicitement ces trois notions. La théorie sur les forces est surtout évaluée par les forces réciproques ; aucune activité ne demande de distinguer masse et poids ou d’exploiter la pression et la surface de contact. Recommandation : confronter ces notions au programme de référence et aux apprentissages vus en classe avant de créer des exercices.

### 3.3 Déséquilibre des formats

Les QCM représentent 15/23 activités (environ 65 %). Ils sont tous notés sur un point. Les réponses rédigées existent, mais restent minoritaires. Pour un chapitre qui vise aussi à décrire des transferts, analyser des schémas et expliquer des phénomènes, davantage de lecture de schémas, d’interprétation de données et de réponses construites serait utile. Cela ne justifie pas d’ajouter artificiellement des exercices : il faut d’abord traiter les lacunes ciblées ci-dessus.

### 3.4 Priorités trop concentrées

14 activités sur 23 sont déclarées « très haute priorité ». Cette distribution réduit l’utilité du classement pour aider l’élève à prioriser ses révisions. Une réévaluation des priorités est recommandée après validation du référentiel exact et de la session CE1D visée.

### 3.5 Redondance et structure de la théorie

Les sections 7 (« Suivre un transfert d’énergie ») et 8 (« Comprendre les transferts de chaleur ») reprennent en partie les contenus des sections 2–4 et 6. Une consolidation éditoriale ultérieure pourrait supprimer les répétitions ou mieux distinguer les méthodes d’analyse des notions. Pas de suppression dans cette version afin de ne pas altérer le contenu pédagogique sans validation.

## 4. Corrections techniques de métadonnées en V11.9.0

- Le domaine taxonomique du chapitre était `matiere-energie`, valeur absente de la liste contrôlée globale. Il est aligné sur `energie`, déjà présent dans le référentiel taxonomique et dans le domaine du chapitre.
- `domainLabel` est harmonisé en « Énergie ».
- `theoryTypes` était vide malgré la présence de sections de type concept, explication et méthode. Il est renseigné avec ces trois types.
- Les sections 7 et 8 n’avaient pas de métadonnées taxonomiques, contrairement aux six premières. Elles sont maintenant renseignées avec leurs identifiants, types et domaine.

## 5. Conclusion et ordre de travail recommandé

Le chapitre est exploitable et dispose d’une base théorique assez large, mais il n’est pas encore parfaitement équilibré. Les priorités d’amélioration sont :

1. Vérifier la place de l’optique et décider du maintien ou du reclassement de `energie-var07`.
2. Vérifier les attendus relatifs à la masse, au poids et à la pression ; ne créer des exercices que si ces notions sont réellement requises.
3. Rééquilibrer ensuite les formats et les priorités, sans augmenter le nombre d’activités par principe.
4. Réduire les répétitions entre sections théoriques 2–4 et 7–8.

## 6. Intégrité et contrôles

- Aucune question, réponse, explication, valeur numérique, barème ou identifiant d’activité n’a été modifié.
- Les données des matières Français, Mathématiques et Néerlandais sont identiques à la base V11.8.0.
- Les activités des autres chapitres de Sciences sont identiques à la base V11.8.0.
- Aucune modification Supabase ni donnée élève.
- Contrôles statiques du JavaScript, du manifeste et de l’intégrité de l’archive effectués ; aucun test navigateur réel n’est revendiqué.
