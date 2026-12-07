# Refonte ciblée de la compréhension de lecture — V15.75.0

**Base :** Cap-CE1D V15.74.0  
**Périmètre fonctionnel :** examen blanc français long, bloc 2 — dossier informatif.  
**Nature des contenus :** dossier documentaire entièrement original, créé pour l'entraînement ; il ne reproduit pas une épreuve officielle.

## 1. Objectif

Rendre le bloc 2 plus proche d'une tâche authentique de lecture sélective : l'élève consulte plusieurs documents portant sur un même sujet, extrait des informations, lit des données, croise des sources et formule une conclusion appuyée sur le dossier.

## 2. Modifications apportées

### Dossier original « Une cour d’école plus verte »

Le dossier rassemble quatre supports complémentaires :
1. un extrait de décision communale décrivant le projet et ses contraintes ;
2. les résultats d'un questionnaire auprès de 120 élèves ;
3. un tableau d'estimation des coûts et un budget disponible ;
4. un message de l'association des parents présentant un point de vue et des précautions.

Six questions sont liées au même dossier et couvrent :
- le prélèvement d'une information explicite ;
- la lecture et la comparaison de données chiffrées ;
- le calcul et la confrontation d'un total à un budget ;
- le croisement de deux documents ;
- la synthèse d'informations provenant de plusieurs sources.

Le dossier est présenté dans un panneau commun avant chaque question liée, afin que l'élève puisse revenir aux documents pendant toute la tâche.

### Nouveau blueprint de l'examen blanc français

| Partie | Sélection V15.75.0 |
|---|---|
| Bloc 1 | 10 questions d'écoute + 10 questions de récit/lecture |
| Bloc 2 — lecture | 6 questions sur un dossier multi-documents + 4 questions d'organisation/vocabulaire |
| Bloc 2 — écriture | 1 production écrite longue + 9 questions de préparation à l'écriture |

Le générateur ne mélange donc plus dix productions longues et QCM dans le même lot rédactionnel. Une seule tâche écrite longue est garantie dans le bloc 2.

## 3. Pondération et provenance des sources

Le dossier est une création originale et n'est rattaché à aucune session officielle 2022–2026. Il ne reçoit donc pas artificiellement un poids d'année. La pondération des épreuves officielles ne pourra être appliquée qu'aux items dont la provenance exacte (année, livret, tâche et compétence) aura été vérifiée.

## 4. Préservation et compatibilité

- Les 199 questions françaises existantes restent inchangées.
- Les neuf activités dynamiques restent inchangées.
- Les contenus des autres matières ne sont pas modifiés.
- Aucun identifiant historique n'est supprimé ou renommé.
- Aucun profil, résultat, réussite ou progrès n'est supprimé.
- Aucune migration, requête ou modification Supabase/RLS.
- Aucun appel API IA.
- Le comportement des examens blancs des autres matières n'est pas modifié.

## 5. Contrôles effectués

- Contrôle statique du dossier : quatre documents, six items, identifiants uniques.
- Contrôle statique du générateur : sélection garantie de six questions du dossier, quatre questions de lecture complémentaire, une production écrite et neuf items de préparation non rédigés.
- Contrôle qualité général de la banque et des identifiants.
- Archive ZIP testée.

Aucun test navigateur complet ni essai de passation réelle n'a été effectué dans cette livraison. Le rendu responsive, la sauvegarde/reprise pendant l'examen et l'expérience élève devront être vérifiés lors de la recette.

## 6. Étape suivante

Construire un second dossier informatif avec une autre structure documentaire, puis enrichir le récit de fiction avec des questions ouvertes justifiées par des indices. Ensuite, établir la provenance année par année des contenus issus des épreuves officielles et appliquer la pondération documentaire au sélecteur d'examen.
