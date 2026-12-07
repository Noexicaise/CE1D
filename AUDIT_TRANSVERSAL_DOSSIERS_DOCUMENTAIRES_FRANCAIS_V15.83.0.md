# Audit transversal des dossiers documentaires français — V15.83.0

## Périmètre
Relecture des deux dossiers documentaires de français et des 16 questions `fr-info-001` à `fr-info-016`, avec un contrôle spécifique des deux tâches obligatoires de sélection de source (`fr-info-015` et `fr-info-016`). Les documents supports et réponses attendues ont été comparés entre eux dans l'application. Les épreuves officielles 2022–2026 servent de référence de format, avec pondération dégressive : 2026 prioritaire, puis 2025, 2024, 2023 et 2022.

## Résultat principal : correction du barème de sélection de source
Dans la V15.82.0, les consignes demandaient une justification pour chaque document choisi, mais le barème attribuait le point uniquement à l’association du numéro de document. La justification était donc demandée sans être réellement évaluée. C’était une incohérence entre consigne et évaluation.

V15.83.0 corrige ce point pour les deux dossiers : chaque association vaut désormais 1 point, partagé en 0,5 point pour le document correct et 0,5 point pour une justification pertinente. Les quatre associations représentent toujours 4 points. Les critères sont explicites et conservés dans le flux de correction IA des réponses `written`.

## Contrôle de cohérence et de formulation

### Dossier 1 — Une cour d’école plus verte
- Les questions 001–005 ciblent le prélèvement, la lecture de données, le calcul et le croisement de documents.
- La question 006 exige une synthèse argumentée mobilisant au moins deux documents ; sa grille distingue besoins, contrainte budgétaire et accessibilité.
- La question 013 vérifie quatre affirmations et demande de rectifier les deux inexactes. Les nombres du questionnaire sont correctement distingués : 78 pour l’ombre et 66 pour l’espace calme.
- La question 015 demande de sélectionner le document pertinent pour quatre informations distinctes. Les documents attendus (2, 3, 4, 1) correspondent aux supports présentés.
- Point de vigilance conservé : la question 003 et la question 004 sont toutes deux des calculs de coût à partir du document 3. Elles évaluent des opérations différentes (deux postes vs quatre postes), mais leur proximité peut réduire la diversité cognitive si elles apparaissent ensemble dans le même examen.

### Dossier 2 — Préparer une sortie à la réserve naturelle
- Les questions 007–011 portent sur horaires, durée, tarifs et conditions pratiques.
- La question 008 nécessite de calculer l’arrivée à pied (9 h 40 + 12 min = 9 h 52) et de la comparer à l’heure de présentation (10 h 15).
- La question 009 applique correctement la gratuité d’un accompagnateur pour 28 élèves : 28 × 6 € + 2 × 8 € = 184 € pour trois adultes dont un gratuit.
- La question 010 distingue correctement la réservation à 14 jours du délai de 10 jours pour la salle de pique-nique.
- La question 012 demande une organisation synthétique qui distingue arrivée à l’accueil, présentation avant visite et conditions du repas.
- La question 014 vérifie la conformité des horaires et délais ; la question 016 cible quatre documents distincts. Les réponses attendues sont cohérentes avec les supports intégrés.

## Indices et distracteurs
- Les QCM ont des distracteurs plausibles construits autour d’erreurs fréquentes : confusion entre horaires, inversion de nombres, addition partielle, confusion de délais et mauvaise application de la gratuité.
- Les questions de sélection de source ne donnent pas le numéro du document dans leur formulation. Les thèmes des questions orientent naturellement vers les documents, ce qui est inhérent à la compétence évaluée ; la justification écrite permet de vérifier que le choix n’est pas un simple hasard.
- Les questions de conformité nomment les faits à vérifier sans révéler leur statut vrai/faux. Les rectifications attendues sont identifiables dans les documents.

## Générateur et évaluation
- L’examen blanc français de 40 questions sélectionne obligatoirement une tâche de conformité et une tâche de sélection de source dans le dossier documentaire choisi, puis quatre autres questions du dossier.
- Le bloc documentaire conserve six questions. La structure de l’examen et les deux blocs de 20 questions ne sont pas modifiés.
- Les tâches écrites continuent d’emprunter le mécanisme de correction IA existant. Les critères de sélection de source évaluent désormais à la fois le choix et la justification.

## Limites
- Audit statique des contenus et du code ; aucun test navigateur automatisé, aucune session utilisateur réelle et aucun appel réel au service IA n’ont été exécutés.
- La pertinence de la tolérance sémantique de la correction IA doit encore être validée par des réponses réelles (réponses partielles, synonymes, justification correcte sans numéro explicite, etc.).
- La proximité des questions 003 et 004 du dossier 1 est signalée comme point de vigilance, sans suppression afin de préserver la banque et la couverture de compétences.

## Contrôles de livraison
- IDs de questions 001–016 conservés et uniques.
- Barèmes de sélection de source totalisant 4 points par tâche.
- Métadonnées de version synchronisées : `VERSION.txt`, manifeste, pied de page et cache du service worker.
- Historique du README conservé ; entrée de version ajoutée au changelog.
