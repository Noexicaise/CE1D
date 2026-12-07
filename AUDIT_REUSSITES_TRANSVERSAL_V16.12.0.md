# Audit transversal des réussites et indicateurs de maîtrise — V16.12.0

## 1. Objet et périmètre

Audit statique du calcul des réussites dans les quatre matières de Cap-CE1D 2027 : badges de motivation, résultats par matière, compétences reconnues, maîtrise des chapitres et validations humaines. L’analyse porte sur le code et les 35 chapitres/865 questions de la banque intégrée. Aucun profil ni historique individuel n’a été utilisé.

## 2. Distinction essentielle des indicateurs

L’application distingue correctement trois notions qui ne doivent pas être confondues :

1. **Engagement** : nombre d’exercices/questions traités, jours actifs, temps de révision et régularité. Les badges associés récompensent l’effort, pas une compétence scolaire.
2. **Résultat ponctuel ou agrégé** : pourcentage obtenu à une question, moyenne pondérée par les points ou résultat d’un examen blanc. Un bon score isolé n’est pas une preuve de maîtrise durable.
3. **Maîtrise pédagogique** : chaque compétence suivie doit satisfaire le seuil configuré (75 % ou 85 %), le minimum de tentatives (2 ou 3), la diversité récente d’au moins deux questions distinctes, et, si nécessaire, une validation humaine. Le chapitre n’est confirmé que si toutes ses compétences suivies sont confirmées.

Cette séparation est pertinente et doit être conservée dans les libellés et les tableaux de bord.

## 3. Inventaire et règles observées

- 35 chapitres : Français 8, Mathématiques 9, Sciences 8, Néerlandais 10.
- 865 questions intégrées.
- 42 badges prédéfinis recensés.
- Les badges de volume, de temps et de régularité sont des marqueurs de participation.
- Les badges de scores (80 %, 90 %, 100 %) restent des résultats d’exercices et ne déclenchent pas directement une maîtrise de compétence.
- « Polyvalent » exige au moins cinq unités d’exercice et 75 % de moyenne pondérée dans chacune des quatre matières.
- « Connaisseur des chapitres », « Maîtrise confirmée » et les indicateurs de chapitre reposent sur les chapitres réellement maîtrisés.
- Le badge d’examen à 80 % est maintenant libellé « Bon résultat à un examen blanc » et précise qu’un résultat ponctuel ne certifie pas la préparation au CE1D.
- Les examens sont triés chronologiquement pour « Toujours mieux » ; les dix dernières unités sont triées par date pour « Solide comme un roc ».
- La maîtrise repose sur les trois tentatives récentes, avec moyenne pondérée temporellement et diversité calculée dans cette même fenêtre.
- Les validations humaines sont invalidées par une tentative ultérieure au chapitre, ce qui évite de conserver une validation devenue obsolète.

## 4. Anomalie pédagogique identifiée

Deux compétences du chapitre de rédaction en français ne possèdent qu’une seule question chacune :

- `fr_redaction_planifier` : 1 question ;
- `fr_redaction_coherer` : 1 question.

Or, le calcul de maîtrise demande deux questions distinctes dans les trois tentatives récentes. Ces deux compétences ne peuvent donc pas être confirmées avec la banque actuelle, même si l’élève réussit toutes ses tentatives. Ce n’est pas un défaut de seuil : c’est un défaut de couverture de la banque qui rend l’indicateur inatteignable.

**Décision :** ne pas affaiblir la règle de diversité pour masquer ce problème. Enrichir ultérieurement ces deux compétences avec au moins une deuxième tâche réellement distincte chacune, puis vérifier leur correction et leur alignement avec les attendus de production écrite. La matrice fournit les chapitres et les groupes concernés.

## 5. Points de vigilance sans anomalie bloquante

- **Échantillon de deux questions :** le minimum de diversité est atteint dès que les deux questions de la banque sont présentes dans la fenêtre récente. Cela reste une preuve limitée ; le tableau de bord ne doit pas présenter cette maîtrise comme une certification officielle.
- **Tentatives historiques sans détail de réponses :** elles peuvent contribuer à certains anciens résultats agrégés, mais ne permettent pas toujours de reconstituer la diversité des questions. La règle actuelle exige des identifiants de questions pour confirmer la diversité.
- **Badges d’effort intensif :** « La régularité paie » récompense cinq exercices sur une journée. Il s’agit d’un badge facultatif de motivation, pas d’une recommandation de stratégie d’apprentissage. Les badges de jours actifs et de semaines travaillées complètent cette mesure.
- **Moyenne globale :** elle est pondérée par les points et peut être dominée par une matière ou un chapitre. Elle doit rester distincte du badge « Polyvalent », qui impose un seuil dans chaque matière.
- **Progression entre examens :** « Toujours mieux » compare le premier et le dernier examen blanc chronologiques. Cela mesure une évolution entre deux points, pas une progression régulière sur chaque passation.
- **Validation humaine :** une validation n’est disponible que lorsque le seuil automatique est atteint et doit être réalisée par un adulte pour les chapitres signalés. Elle ne doit pas être remplacée par une autoévaluation de l’élève.

## 6. Décisions de cette version

Audit documentaire et automatisé uniquement. Aucun changement de règle de maîtrise, seuil, badge, question, correction, barème, profil, historique de progression, synchronisation ou configuration Supabase/RLS. Les corrections de libellés et de tri chronologique déjà présentes sont confirmées par le contrôle statique.

Le chantier prioritaire est l’enrichissement des deux compétences de rédaction françaises à une seule question. Une fois cet enrichissement réalisé, refaire l’audit de couverture et vérifier que chaque compétence peut effectivement atteindre son critère de diversité.

## 7. Contrôles automatisés

Le script `scripts/audit-reussites-v16.12.0.py` vérifie :

- l’extraction et la validité du JSON pédagogique ;
- l’inventaire des 35 chapitres et 865 questions ;
- la détection des groupes de compétence ayant moins de deux questions ;
- la fenêtre des trois tentatives récentes et la moyenne pondérée ;
- l’exigence de deux questions distinctes ;
- le tri chronologique des tentatives et examens ;
- le libellé non certificatif du badge d’examen ;
- le lien entre badge de maîtrise et chapitres confirmés ;
- le verrou de validation humaine.

Résultat : contrôles statiques réussis ; deux groupes de compétence sous-dotés identifiés.

## 8. Limites

Aucun test navigateur, aucune simulation sur profils réels, aucun test de synchronisation multi-appareils, aucun appel au module de correction OpenAI et aucun test Supabase/RLS. Le présent audit n’est pas une certification pédagogique externe.
