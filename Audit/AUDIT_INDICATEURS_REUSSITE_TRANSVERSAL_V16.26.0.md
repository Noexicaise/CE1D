# Audit transversal des indicateurs de réussite — V16.26.0

## 1. Périmètre

Audit statique du code applicatif et de la banque actuelle pour les quatre matières : français, mathématiques, sciences et néerlandais. L’audit porte sur les compteurs, moyennes, badges de motivation, couverture des questions, maîtrise par compétence/chapitre, fenêtre temporelle, diversité des questions et validations humaines.

Il ne porte pas sur les données personnelles réelles d’un élève : aucun historique n’a été chargé, modifié ou recalculé. Aucun appel Supabase ou OpenAI n’a été effectué.

## 2. Constat important : une unité de comptage était mal nommée

`getExerciseResultUnits()` transforme chaque réponse enregistrée dans `attempt.answers` en une unité de résultat. Une séance peut donc produire plusieurs unités. Les compteurs et plusieurs badges utilisaient ce total tout en parlant d’« exercices terminés ». Cela pouvait laisser croire qu’un élève avait terminé 50 séances alors que le compteur représentait 50 réponses à des questions.

**Correction V16.26.0 :** libellés de l’accueil, de l’espace parent et des badges alignés sur la réalité : « questions traitées », « réponses », « moyenne par réponse ». Les seuils numériques ne changent pas. Les badges de volume restent des récompenses d’engagement et ne sont pas présentés comme des preuves de maîtrise.

La progression globale reste calculée à partir des questions distinctes traitées, et non du nombre de répétitions. La moyenne reste pondérée par les points des réponses enregistrées.

## 3. Maîtrise pédagogique : critères vérifiés

Les chapitres sont suivis par compétence dans les quatre matières. Pour une compétence donnée, le code :

1. isole les réponses rattachées à cette compétence ;
2. trie les tentatives par date ;
3. ne retient que les trois tentatives les plus récentes pour cette compétence ;
4. calcule une moyenne pondérée temporellement sur cette fenêtre ;
5. exige le minimum configurable de 2 ou 3 tentatives ;
6. exige au moins deux identifiants de questions distincts dans cette même fenêtre récente ;
7. compare la moyenne au seuil configurable de 75 % ou 85 %.

Une répétition d’une seule question ne suffit donc pas. Les examens blancs sont exclus de ce calcul de maîtrise. Les chapitres exigeant une production écrite/orale ou une interaction conservent la validation humaine lorsqu’elle est prévue ; une validation antérieure est invalidée par une tentative plus récente dans le chapitre.

Les critères sont cohérents avec les limites déjà documentées : deux identifiants distincts ne garantissent pas deux démarches cognitives entièrement différentes ; la variété sémantique doit continuer à être contrôlée dans les audits pédagogiques.

## 4. Lacune de classification corrigée : production narrative française

Avant correction, la compétence `fr_redaction_narrer` ne comportait qu’une seule question (`q047`). Or la règle de maîtrise exige deux questions distinctes : cette compétence ne pouvait donc jamais être confirmée, quel que soit le résultat de l’élève.

Les tâches `q043` (amplification d’une scène narrative) et `q044` (suite narrative à la première personne) étaient classées dans `fr_redaction_developper`, alors que leur objet principal est la production narrative. Elles sont désormais rattachées à `fr_redaction_narrer`, avec un nom de compétence cohérent. q047 reste dans cette compétence.

Après reclassement :
- `fr_redaction_narrer` : 3 tâches distinctes (q043, q044, q047) ;
- `fr_redaction_developper` : 2 tâches distinctes ;
- `fr_redaction_argumenter` : 2 tâches distinctes.

Aucun prompt, corrigé, barème, critère IA, identifiant de question ou éligibilité au générateur n’a été changé.

## 5. Inventaire de couverture

| Matière | Chapitres | Questions | Compétences suivies | Compétences à une seule question |
|---|---:|---:|---:|---:|
| Français | 8 | 211 | 29 | 0 |
| Mathématiques | 9 | 285 | 25 | 0 |
| Sciences | 8 | 152 | 18 | 0 |
| Néerlandais | 10 | 226 | 11 | 0 |
| **Total** | **35** | **874** | **83** | **0** |

Trois compétences françaises disposent exactement de deux questions et sont donc au minimum de couverture compatible avec le critère de diversité. Les autres compétences ont au moins trois questions. Les compétences à deux questions restent sensibles à la représentativité de ces deux tâches ; elles sont signalées dans la matrice CSV.

## 6. Badges de motivation

Le code comporte 41 badges prédéfinis et permet des objectifs personnalisés. Leur logique est distinguée de la maîtrise pédagogique :

- volume, jours actifs, temps de révision et diversité des matières : engagement ;
- scores ponctuels, moyennes et résultats d’examens : résultats observés ;
- chapitres/compétences confirmés : maîtrise selon les critères paramétrés.

Les badges fondés sur le nombre de réponses ou leurs résultats ont été reformulés pour ne plus parler à tort de séances complètes. « Bon résultat à un examen blanc » rappelle explicitement qu’un résultat ponctuel ne certifie pas une préparation complète au CE1D. Les badges d’amélioration et de résultats récents utilisent un tri chronologique explicite.

## 7. Limites et points de vigilance

- Un score de réponse construite évalué par IA peut alimenter la maîtrise selon le barème enregistré ; la qualité réelle de cette estimation dépend toujours de la validation du correcteur et d’une revue pédagogique humaine.
- Les activités néerlandaises de type texte ne prouvent pas à elles seules une production orale réellement prononcée. Les chapitres concernés nécessitent la validation humaine prévue ; l’audit de la compétence orale doit rester distinct d’un simple entraînement écrit.
- Une compétence avec exactement deux questions peut satisfaire la règle de diversité sans garantir une diversité cognitive suffisante.
- Les anciens historiques sans détail `answers` ne permettent pas toujours de retrouver les identifiants des questions ; ils ne sont pas artificiellement transformés en preuves de diversité.
- Le score d’un examen blanc est séparé du calcul de maîtrise, ce qui évite qu’un seul examen puisse confirmer automatiquement une compétence.

## 8. Modifications appliquées

- Libellés de compteurs et de badges alignés sur le comptage réel par réponse.
- Reclassement des métadonnées de q043/q044 dans la compétence narrative.
- Ajout de la matrice transversale et du script reproductible.
- Aucun seuil, badge prédéfini, profil, historique, résultat, question, corrigé, barème, générateur, configuration OpenAI ou paramètre Supabase/RLS modifié.

## 9. Contrôles automatisés

Le script `scripts/audit-indicateurs-reussite-v16.26.0.py` contrôle le JSON DATA, les identifiants uniques, la couverture minimale par compétence, les libellés, les critères de maîtrise et la synchronisation des versions.

Résultat : 23 contrôles PASS ; 874 questions, 35 chapitres, 83 compétences suivies, aucun singleton et aucun identifiant de question dupliqué.

Contrôles syntaxiques des scripts JavaScript intégrés, intégrité ZIP et tests navigateur/mobile non assimilés à des tests E2E. Aucun test réel OpenAI/Supabase et aucune validation enseignante n’ont été réalisés.
