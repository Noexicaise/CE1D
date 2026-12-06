# V14.0.0 – Audit transversal des compétences de français

## 1. Périmètre et inventaire

L'audit porte sur les huit chapitres français et leurs 199 exercices.

| Chapitre | Exercices | Répartition des compétences | Suivi |
|---|---:|---|---|
| Lecture | 35 | 5 groupes : 10 / 4 / 9 / 6 / 6 | Par compétence |
| Écoute | 30 | 4 groupes : 5 / 15 / 5 / 5 | Par compétence |
| Production écrite | 35 | 5 groupes : 6 / 10 / 4 / 6 / 9 | Par compétence |
| Organisation des textes | 15 | 3 groupes : 5 / 6 / 4 | Par compétence |
| Vocabulaire | 15 | 3 groupes : 6 / 4 / 5 | Par compétence |
| Grammaire | 23 | 1 groupe global | Global |
| Conjugaison | 23 | 3 groupes : 8 / 9 / 6 | Par compétence |
| Orthographe | 23 | 1 groupe global | Global |
| **Total** | **199** | **23 groupes suivis dans 6 chapitres** | |

## 2. Cohérence de la granularité

Les 23 groupes activés ont chacun au moins quatre questions. La taille des groupes est donc généralement suffisante pour éviter les catégories reposant sur une seule question. Les chapitres grammaire et orthographe restent au niveau global : les audits V13.7.0 et V13.9.0 ont conclu qu'une ventilation plus fine serait trop fragile ou hétérogène.

Les chapitres lecture, écoute et organisation mobilisent des opérations voisines (prélever, inférer, organiser, établir des liens). Ce recoupement est pédagogique : les compétences sont mobilisées sur des supports différents. Les résultats restent toutefois calculés séparément par chapitre ; ils ne constituent pas une mesure consolidée unique de la compréhension.

Des recoupements existent aussi entre vocabulaire et orthographe lexicale, ainsi qu'entre grammaire, conjugaison et orthographe grammaticale. Ils ne constituent pas en soi des doublons, mais les intitulés et les objectifs doivent rester suffisamment distincts.

## 3. Limites importantes de la mesure

### 3.1 Production écrite : compétence parfois mesurée par des questions fermées

La ventilation des 35 questions par type montre :

| Compétence | QCM / choix | Réponses construites / écrites |
|---|---:|---:|
| Cohésion (6) | 6 | 0 |
| Organisation (10) | 7 | 3 |
| Révision (4) | 3 | 1 |
| Adaptation à l'intention et au destinataire (6) | 3 | 3 |
| Développement des idées (9) | 2 | 7 |

La réussite « Cohésion » peut donc être confirmée par des questions fermées sans production personnelle de texte. La révision repose également majoritairement sur des questions fermées. Ces scores mesurent des connaissances et des choix pertinents, mais ne prouvent pas à eux seuls la capacité à mobiliser la compétence dans un texte autonome.

Le contrôle humain au niveau du chapitre protège la réussite globale, mais les lignes détaillées par compétence ne comportent pas de validation humaine indépendante propre à chaque compétence. Recommandation : afficher explicitement la distinction entre « connaissances repérées » et « compétence mobilisée en production », ou enrichir les tâches écrites avant de présenter ces réussites comme une maîtrise complète.

### 3.2 Compréhension à l'écoute : absence d'audio natif

Les consignes demandent de faire lire le script à voix haute. Le chapitre propose donc un entraînement à l'écoute médiatisé par un lecteur humain, mais il ne contient pas de fichiers audio intégrés. Les résultats dépendent en partie de la qualité et du débit de lecture de la personne qui lit. Ne pas présenter cette version comme une simulation audio standardisée du CE1D.

### 3.3 Lecture et croisement documentaire

Le chapitre lecture comprend 35 questions réparties en cinq compétences. La compétence « analyser et croiser des documents » comporte six questions ; elle est représentée, mais la variété et l'authenticité des dossiers documentaires devront être vérifiées dans un audit qualitatif distinct. Le présent audit ne certifie pas à lui seul la conformité de chaque support aux épreuves officielles.

## 4. Moteur de calcul des réussites

Le code confirme les règles suivantes pour les chapitres suivis par compétence :

- Les tentatives d'exercices sont prises en compte ; les examens blancs sont exclus.
- Chaque compétence utilise ses trois dernières tentatives qui contiennent effectivement cette compétence.
- Les tentatives sont pondérées 1, 2 et 3 de la plus ancienne à la plus récente.
- Le seuil et le nombre minimal de tentatives sont réglables par chapitre : 75 % ou 85 %, et 2 ou 3 tentatives.
- Une compétence n'est confirmée que si le seuil est atteint et que le nombre minimal de tentatives est satisfait.
- La réussite du chapitre à suivi par compétence n'est confirmée que lorsque toutes les compétences du chapitre sont confirmées.
- La désactivation d'un chapitre dans les critères désactive la confirmation de ses compétences.

Point de vigilance : le nombre minimal de tentatives est configuré au niveau du chapitre et s'applique à chaque compétence. Une compétence rarement rencontrée dans un quiz adaptatif peut donc rester « à confirmer » plus longtemps. C'est préférable à une validation sur une seule observation, mais l'interface doit expliquer clairement cette règle.

## 5. Production écrite et correction IA

La production écrite est identifiée par `requiresHumanReview:true`. Une validation humaine, postérieure à la dernière tentative, est requise pour confirmer la réussite du chapitre.

Le module de correction IA est bien présent dans le parcours :
- appréciation générale ;
- points forts et améliorations ;
- conseil de progression ;
- commentaires par critère ;
- corrections ciblées ;
- score indicatif proposé.

Le code transmet la consigne, la réponse, le barème et le contexte à la fonction Supabase `correct-writing`, après confirmation de l'utilisateur et avec une session parent authentifiée. L'interface précise que le score est indicatif et ne remplace pas une correction enseignante.

**Limite fonctionnelle vérifiée :** le score proposé par l'IA n'est pas enregistré comme tentative, ne met pas à jour `attempt.competencies` et n'entre pas dans le calcul des réussites. La correction IA contribue à l'évaluation formative et au retour pédagogique, mais pas directement à la moyenne de maîtrise. Il faut préserver cette distinction dans l'interface et la documentation.

## 6. Seuils et fréquence des tentatives : conclusion provisoire

Le moteur permet 75 % ou 85 % et deux ou trois tentatives. Les valeurs par défaut observées dans le code sont 85 % et deux tentatives. Le présent audit confirme le fonctionnement technique, pas la pertinence psychométrique universelle de ces valeurs.

Recommandations :
1. Ne pas abaisser uniformément les seuils sans tenir compte de la difficulté et du nombre de questions de chaque compétence.
2. Conserver l'état « données insuffisantes / à confirmer » lorsqu'il manque des tentatives.
3. Ne pas assimiler un score de QCM à une production écrite autonome.
4. Ne pas intégrer le score IA au moteur sans définir une règle de validation, de traçabilité et de pondération explicite.
5. Conserver les examens blancs comme indicateur séparé de préparation, et non comme tentatives ordinaires de maîtrise.

## 7. Décisions pour cette version

- Audit documentaire et technique uniquement.
- Aucune modification de question, de compétence, de seuil, de barème ou de calcul.
- Aucun historique, profil élève, résultat ou donnée Supabase supprimé.
- Correction IA inchangée.
- Les chapitres grammaire et orthographe restent suivis globalement.
- Les limites de la production écrite et de l'écoute sont consignées comme priorités d'amélioration.

## 8. Limites de validation

Les scripts JavaScript et la structure locale peuvent être contrôlés, mais cet audit ne constitue pas un test de bout en bout dans un navigateur réel ni un test d'intégration avec Supabase/Gemini. Il ne remplace pas non plus une validation par comparaison exhaustive avec les consignes officielles et les dossiers CE1D de chaque année.
