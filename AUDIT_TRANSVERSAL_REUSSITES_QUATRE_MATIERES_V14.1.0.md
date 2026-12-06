# V14.1.0 – Audit transversal des réussites des quatre matières

## 1. Périmètre

Audit technique et pédagogique du moteur de réussites et des badges de la V14.0.0. Les données étudiées comprennent 832 exercices : mathématiques 255, sciences 152, français 199 et néerlandais 226, répartis en 35 chapitres.

## 2. Granularité réelle des réussites

| Matière | Chapitres | Exercices | Mesure |
|---|---:|---:|---|
| Mathématiques | 9 | 255 | Par compétence |
| Sciences | 8 | 152 | Par chapitre |
| Français | 8 | 199 | Mixte : 6 chapitres par compétence, 2 globaux |
| Néerlandais | 10 | 226 | Par chapitre |

En mathématiques, les groupes de compétences varient de 3 à 26 questions. Les groupes les plus petits sont :
- Calculer avec les fractions : 3 questions ;
- Équations : 4 questions ;
- Événement contraire : 4 questions ;
- Multiples, diviseurs et divisibilité : 5 questions ;
- Volumes et conversions : 5 questions.

Les chapitres de sciences et de néerlandais utilisent une mesure globale. Cela peut être pertinent pour un chapitre qui forme un bloc cohérent, mais ne permet pas de distinguer les sous-domaines. Les résultats de sciences et de néerlandais ne doivent donc pas être présentés comme une maîtrise détaillée de chaque notion.

## 3. Règles de calcul vérifiées

Les règles observées dans le code sont les suivantes :
- Seules les tentatives d'exercices non marquées comme examens sont prises en compte.
- Les trois tentatives les plus récentes sont retenues, avec pondération 1, 2 et 3 de la plus ancienne à la plus récente.
- Dans les chapitres par compétence, seules les tentatives qui contiennent effectivement la compétence concernée sont prises en compte pour cette compétence.
- Le seuil est configurable par chapitre à 75 % ou 85 %.
- Le nombre minimal de tentatives est configurable par chapitre à 2 ou 3.
- Les valeurs par défaut du moteur sont 85 % et 2 tentatives.
- Un chapitre suivi par compétence est confirmé seulement lorsque toutes ses compétences sont confirmées.
- Les chapitres qui nécessitent une validation humaine ne sont confirmés qu'après une validation datée au moins aussi récemment que la dernière tentative.

### Effet des groupes courts

Avec trois questions dans une compétence, un résultat de 2/3 donne 66,7 % et 3/3 donne 100 %. Un seuil de 75 % ou 85 % aboutit donc au même résultat pratique sur cette tentative : il faut répondre correctement aux trois questions. Pour quatre questions, 3/4 donne 75 % : le seuil de 75 % l'accepte alors que le seuil de 85 % exige 4/4.

Cela signifie que le choix 75/85 n'a pas le même effet selon la taille de l'échantillon. Le moteur ne tient pas compte du nombre de questions ni de l'incertitude statistique associée.

### Pondération

La pondération 1-2-3 favorise les résultats les plus récents, ce qui est adapté à une mesure de progression. Elle peut toutefois permettre une amélioration rapide après une seule bonne tentative, si deux tentatives suffisent et que les résultats précédents sont proches du seuil. Ce choix doit être expliqué comme un indicateur de progression, pas comme une certification stable.

## 4. Validation humaine et productions

Les chapitres explicitement marqués pour validation humaine sont :
- Français : production écrite (35 exercices) ;
- Néerlandais : écriture A2 (30), expression orale (25) et interaction (30).

Le moteur invalide une validation humaine si une nouvelle tentative est postérieure à la date de validation. C'est cohérent : une validation antérieure ne doit pas couvrir automatiquement des productions ultérieures.

La correction IA de la production écrite fournit un retour détaillé et un score indicatif, mais ce score n'est pas enregistré dans les tentatives ni intégré à la moyenne des réussites. La validation humaine et le score IA doivent rester clairement différenciés.

Point à vérifier pédagogiquement : les chapitres de production néerlandaise `schrijven` (15 exercices) et `schrijven-a2` n'ont pas le même statut de validation humaine. Le premier n'est pas marqué `requiresHumanReview`; l'audit ne conclut pas qu'il s'agit d'une erreur, car son contenu peut être davantage centré sur les connaissances linguistiques. Il faut cependant vérifier que les exercices évaluent bien le niveau de production attendu.

## 5. Audit des 41 badges intégrés

Les badges sont majoritairement des indicateurs de progression, de régularité ou de volume. Ils ne doivent pas être confondus avec les réussites pédagogiques.

Points positifs :
- Les badges de réussite aux examens distinguent désormais un résultat ponctuel d'une préparation complète.
- « Solide comme un roc » utilise les dix dernières tentatives ordonnées chronologiquement et exige au moins 8 résultats à 70 % ou plus.
- « Toujours mieux » compare le premier et le dernier examen blanc dans l'ordre chronologique.
- « Polyvalent » exige au moins cinq tentatives et une moyenne d'au moins 75 % dans chacune des quatre matières.
- « Connaisseur » et « Maîtrise confirmée » s'appuient sur les critères configurés dans l'espace parent.

Points de vigilance :
1. Le compteur utilisé par « Connaisseur » et « Maîtrise confirmée » additionne des unités de granularité différente : une compétence dans les chapitres mathématiques/français détaillés, mais un chapitre entier dans les sciences, le néerlandais et certains chapitres français. L'intitulé « compétences » est donc imprécis pour le moment.
2. « En pleine progression » compare la moyenne de la première moitié des tentatives à celle de la seconde moitié. Le résultat peut être influencé par un changement de difficulté ou de matière ; c'est un encouragement, pas une mesure isolée de progression dans une compétence.
3. « Sprint de révision » récompense dix exercices dans une même journée. Cela peut encourager le volume ou le bachotage plutôt que la régularité ; un badge valorisant une courte séance régulière serait pédagogiquement préférable.
4. Les badges « Diamant », « Éclatant » et « Pluie d'étoiles » valorisent des scores élevés, sans tenir compte de la difficulté des exercices. Ils sont acceptables comme badges ludiques, pas comme indicateurs de niveau.
5. Les badges de moyenne par matière sont calculés sur l'ensemble des tentatives historiques, et non uniquement les cinq dernières. Leur description indique bien une moyenne depuis au moins cinq exercices, mais l'interface devrait éviter de les présenter comme un état actuel des acquis.

## 6. Recommandations hiérarchisées

### Priorité 1 – Corriger la sémantique des badges de maîtrise
- Renommer les badges qui comptent des unités mixtes, ou ne compter que les compétences réellement suivies par compétence.
- Afficher séparément le nombre de compétences détaillées et le nombre de chapitres globaux confirmés.

### Priorité 2 – Adapter les critères aux petits groupes
- Ne pas appliquer mécaniquement 75/85 % sans tenir compte du nombre de questions par compétence.
- Pour les groupes de 3 ou 4 questions, envisager une règle minimale en nombre de réponses correctes et un nombre d'observations suffisant.
- Ne pas transformer une faible quantité de données en réussite définitive.

### Priorité 3 – Renforcer la visibilité des productions
- Conserver les validations humaines pour les productions qui exigent une appréciation qualitative.
- Vérifier les exercices du chapitre néerlandais `schrijven` pour décider s'ils nécessitent eux aussi une validation humaine.
- Conserver le score IA comme retour formatif tant qu'une règle explicite de traçabilité et de pondération n'a pas été définie.

### Priorité 4 – Revoir les badges de volume
- Remplacer ou rééquilibrer « Sprint de révision » au profit d'une récompense de régularité.
- Distinguer visuellement les badges ludiques des réussites pédagogiques.

### Priorité 5 – Envisager une granularité complémentaire
- Sciences : auditer les 8 chapitres et leurs 152 questions avant toute création de compétences.
- Néerlandais : auditer les 10 chapitres et leurs 226 questions, en séparant compréhension, connaissances linguistiques et productions.
- Ne pas activer de nouvelles compétences sans au moins plusieurs questions cohérentes et des modalités d'évaluation adaptées.

## 7. Décision pour V14.1.0

Version d'audit uniquement. Aucun seuil, badge, identifiant de compétence, exercice, réponse, barème ou calcul n'a été modifié. Aucun historique, profil, résultat ou donnée Supabase n'a été supprimé. Le rapport établit les corrections recommandées avant toute modification du moteur.

## 8. Limites

L'analyse vérifie le code local et la structure des données intégrées. Elle ne constitue pas un test de bout en bout dans un navigateur réel, un test Supabase/Gemini, ni une validation psychométrique des seuils. Les recommandations pédagogiques doivent être suivies d'un examen du contenu des questions et des productions elles-mêmes.
