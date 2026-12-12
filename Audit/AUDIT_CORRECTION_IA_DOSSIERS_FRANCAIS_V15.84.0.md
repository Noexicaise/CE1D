# Audit ciblé de la correction IA des dossiers documentaires français — V15.84.0

## Objectif
Vérifier que les réponses rédigées des dossiers documentaires français sont évaluables avec une tolérance sémantique adaptée : formulation alternative, réponse partielle, erreur de langue sans critère linguistique, distinction entre choix d'un document et justification, rectification exacte et raisonnement en plusieurs étapes.

## Constats et améliorations

### 1. Tolérance sémantique ciblée
Le prompt français du mode `rubric` précise désormais trois cas directement liés aux dossiers :
- sélection de source : distinguer le choix du document de sa justification, sans exiger la reprise mot à mot du corrigé ;
- conformité : noter séparément le classement et la rectification, en acceptant une correction exacte formulée autrement ; une simple négation ne suffit pas lorsque le critère demande de rétablir le fait exact ;
- synthèse : accepter une mise en relation pertinente des informations sans exiger les numéros des documents, sauf demande explicite de la consigne ou du barème.

Les règles générales déjà présentes sont conservées : crédit partiel, preuve tirée de la réponse, absence de double pénalisation, protection du contenu en présence de fautes linguistiques et respect des critères réellement définis.

### 2. Garde-fous supplémentaires côté serveur
Avant tout appel au modèle, le backend rejette maintenant une grille `rubric` si :
- deux critères partagent le même identifiant ;
- un maximum de critère est négatif ou non fini ;
- la somme des maxima des critères ne correspond pas au maximum global de la question (tolérance 0,001).

Ces contrôles évitent une grille ambiguë ou un total incohérent qui rendrait la note finale inexploitable. Les contrôles existants de filtrage des identifiants, de plafonnement individuel, de réintégration à zéro des critères omis et de recalcul du score global restent inchangés.

### 3. Cas de référence
Huit cas ciblés sont documentés dans `fixtures/french-dossier-ai-reference-cases-v15.84.0.json` :
- synthèse paraphrasée ;
- contenu correct avec fautes de langue ;
- classifications correctes sans rectifications ;
- rectifications exactes formulées autrement ;
- calcul d'arrivée et distinction entre 9 h 52 et 10 h 15 ;
- confusion entre les délais de 14 et 10 jours ;
- sélection de source avec justifications paraphrasées ;
- bons numéros de documents sans justifications.

Les plages de points sont des repères pour une validation humaine, pas des sorties de l'IA. Aucun cas n'a été soumis au modèle.

## Tests et résultats
- Contrôle statique du prompt et du contrat serveur : voir `scripts/audit-french-dossier-ai-v15.84.0.py`.
- Contrôle des barèmes de réponses construites : 179 réponses et 643 critères, 0 anomalie (script existant `scripts/written-rubric-audit.py`).
- Contrat d'appel de correction IA : 179 questions, 0 anomalie (script existant `scripts/written-ai-contract-audit.py`).
- Audit du prompt français : 14/14 contrôles (script existant `scripts/french-ai-correction-audit.py`).
- Les scénarios de référence sont documentés et contrôlés structurellement ; ils ne sont pas exécutés sur le modèle.

## Limites
Aucun appel à OpenAI, aucune requête Supabase, aucun test navigateur/E2E et aucun test avec session authentifiée n'ont été effectués. Les contrôles supplémentaires de cohérence de barème doivent être testés sur une instance de préproduction avant déploiement. La qualité réelle des notes IA ne peut être confirmée que par comparaison à des corrections humaines sur des réponses anonymisées.

## Périmètre préservé
Aucune question, réponse attendue ou grille pédagogique n'a été modifiée. Aucune donnée de profil/progression, aucun réglage Supabase/RLS et aucune migration SQL n'ont été modifiés. Le modèle configuré par secret serveur n'a pas été changé.
