# Audit transversal des dossiers informatifs français — V15.80.0

**Date :** 7 décembre 2026  
**Base examinée :** Cap-CE1D V15.79.0 puis corrections V15.80.0.  
**Périmètre :** deux dossiers documentaires originaux (« Une cour d’école plus verte » et « Préparer une sortie à la réserve naturelle »), leurs 12 questions et leur intégration à l’examen blanc français.  
**Sources :** cahiers de questions et corrigés CE1D français 2022, 2023, 2024, 2025 et 2026 présents dans l’espace de travail ; Socles de compétences français ; code de l’application. Les épreuves officielles sont pondérées de manière dégressive : 2026 prioritaire, puis 2025, 2024, 2023 et 2022.

## 1. Enseignements tirés des épreuves officielles

### 2026 — référence prioritaire
Le dossier japonais demande d’abord d’identifier le document pertinent pour cinq questions, puis de sélectionner des informations correctes, d’expliquer une différence entre Okinawa et le reste du Japon, de citer des bienfaits, de donner des preuves, des techniques et des raisons, et enfin de vérifier la conformité d’un article en corrigeant les informations erronées. La tâche d’écriture est distincte et demande un courriel argumenté de 150 à 200 mots.

**Conséquence :** l’entraînement documentaire doit dépasser le calcul appliqué. Il doit faire travailler la sélection du document, le prélèvement, la reformulation, l’explication et la vérification d’informations.

### 2025
Le dossier sur les océans demande de retrouver l’article à consulter, de donner deux informations, de vérifier et corriger des énoncés, de citer des éléments, d’expliquer une signalétique à partir du portefeuille et de classer des caractéristiques. La présence d’une justification et d’une correction précise est notable.

### 2024
Le dossier sur l’engagement culturel et environnemental comprend l’identification du document, le choix du sens d’un mot en contexte, l’association de projets à des actions précises, la vérification/correction d’énoncés, puis des questions d’interprétation et de synthèse.

### 2023
Le dossier sur le livre et la lecture demande d’identifier les documents pertinents, de vérifier la conformité d’énoncés en précisant le numéro du document et en corrigeant, d’expliquer une situation à partir de plusieurs raisons et de construire une argumentation.

### 2022 — référence la moins pondérée
Le dossier sur les nouvelles technologies demande de relever des impacts positifs et négatifs dans plusieurs documents, de reformuler plusieurs éléments, et d’expliquer une situation en mobilisant le dossier. Il confirme l’importance des réponses construites et de la mise en relation.

## 2. Diagnostic des dossiers de l’application

### « Une cour d’école plus verte »
**Atouts :** quatre documents de genres distincts (extrait institutionnel, résultats de questionnaire, tableau budgétaire, message associatif) ; diversité des informations ; possibilité de confronter besoins, budget et accessibilité.

**Points faibles relevés :**
- L’ancienne question 004 annonçait « Justifie » mais proposait uniquement un QCM : la consigne et le format ne correspondaient pas.
- L’ancienne question 003 était présentée comme un croisement de documents alors que les deux montants se trouvaient dans le même tableau du document 3.
- Les six questions étaient toutes des QCM, ce qui sous-représentait la reformulation et la réponse construite observées dans les sessions récentes.

**Corrections V15.80.0 :** clarification du domaine de la question 003 ; question 004 recentrée sur le total à lire dans le tableau ; question 006 transformée en réponse rédigée de synthèse, notée sur 3 points, demandant deux informations provenant de documents différents.

### « Préparer une sortie à la réserve naturelle »
**Atouts :** situation fonctionnelle crédible, quatre documents complémentaires, lecture d’horaires, d’un tarif, d’un délai et de conditions pratiques.

**Points faibles relevés :**
- La question 007 employait « arriver » alors que le document 1 fixe une heure de présentation quinze minutes avant la visite.
- La question 012 pouvait faire confondre l’arrivée physique à l’accueil (9 h 52) et l’heure de présentation (10 h 15). L’expression « réserver avant le 4 juin » était également moins précise que le délai indiqué dans le document.
- Les six questions étaient des QCM, sans réponse construite de synthèse.

**Corrections V15.80.0 :** reformulation de la question 007 ; question 012 transformée en réponse rédigée de synthèse notée sur 3 points. Le barème distingue le calcul de l’arrivée à 9 h 52, l’heure de présentation à 10 h 15, le délai de réservation et l’organisation du pique-nique.

## 3. Correspondance avec les Socles

Les tâches mobilisent principalement LIRE : orienter sa lecture, élaborer des significations, sélectionner des informations, établir des relations, reformuler et synthétiser. Les réponses rédigées mobilisent également ÉCRIRE, notamment l’organisation d’une réponse cohérente et l’appui sur des éléments pertinents. Les questions de vocabulaire en contexte et d’interprétation doivent être poursuivies dans d’autres supports.

## 4. Contrôle du mécanisme de correction IA

Les deux questions ouvertes sont de type `written`, disposent d’une réponse de référence, d’une explication, d’un libellé de saisie et d’un barème analytique de trois points. Le générateur de l’examen blanc conserve le type de question et transmet le barème au mécanisme de correction IA existant. La correction IA reste un soutien à l’évaluation et doit être validée par des essais réels de passation ; aucun appel au service IA n’a été exécuté pendant cet audit statique.

## 5. Contrôles techniques et limites

- Les identifiants des 12 questions documentaires sont conservés.
- Les deux supports et leurs quatre documents respectifs sont conservés.
- Deux questions sont désormais des réponses construites ; la sélection du dossier conserve les six questions associées au même support.
- Le générateur conserve `type`, `rubric`, `answer` et `explanation` des questions du dossier.
- Aucun profil, progrès, résultat, donnée Supabase ou politique RLS n’a été modifié.
- Archive ZIP testée et fichiers de version synchronisés.

**Limites :** audit statique des textes et du code ; aucun test navigateur complet, aucune passation élève chronométrée et aucun appel réel à la correction IA. Les dossiers sont des créations originales d’entraînement, pas des reproductions d’épreuves officielles.

## 6. Suite recommandée

Compléter le dossier informatif par une tâche de vérification de conformité avec correction précise, puis réaliser un audit transversal des compétences de lecture en comparant récits, dossiers et tâches de sélection de documents. Ne pas augmenter le nombre de questions uniquement pour augmenter le volume : privilégier la variété des opérations de lecture et la qualité des réponses attendues.
