# Audit du correcteur IA de français — V15.42.0

## Périmètre

Cette version vérifie le contrat de correction des réponses rédigées en français, de l'interface jusqu'au traitement serveur dans `supabase/functions/correct-writing/index.ts`.

Les contrôles portent sur :
- les instructions du mode `rubric` lorsque `language === "fr"` ;
- la séparation entre contenu et qualité linguistique ;
- la prévention de la double pénalisation ;
- l'acceptation des formulations alternatives ;
- le traitement de la longueur demandée sans critère explicite ;
- le bornage et la normalisation des points au retour du modèle ;
- l'utilisation du score IA dans les examens blancs.

## Constat et correction apportée

Le prompt précédent demandait déjà de ne pas évaluer la qualité rédactionnelle sauf si elle était explicitement évaluée et interdisait les pénalités répétées de façon générale. Il ne détaillait toutefois pas assez les frontières entre les critères de production écrite en français.

Ajout d'instructions conditionnelles, appliquées uniquement au mode `rubric` en français :
1. une même erreur observable ne peut être pénalisée que dans le critère qui évalue directement cette dimension ;
2. les critères de contenu, organisation, syntaxe, vocabulaire, ponctuation et orthographe doivent rester distincts selon le barème présent ;
3. une faute de langue ne doit pas annuler les points de contenu lorsque le contenu est correct ;
4. les formulations et interprétations alternatives sont acceptées lorsqu'elles sont justifiées ;
5. une longueur mentionnée dans la consigne ne génère ni bonus ni pénalité autonome si le barème ne contient pas de critère correspondant ;
6. un critère global de langue ne peut pas être transformé en plusieurs pénalités cumulatives non annoncées.

Ces consignes sont insérées dans le message système et rappelées dans le message utilisateur transmis au modèle. Elles ne modifient pas le barème ni les points des questions. Le mode néerlandais et le mode de retour général (`writing`) ne sont pas modifiés par ces règles spécifiques.

## Vérification du traitement serveur

Le code serveur :
- ignore les identifiants de critères inconnus ;
- ne conserve qu'une attribution par identifiant de critère ;
- réordonne les critères selon le barème d'origine ;
- borne les points entre zéro et le maximum du critère ;
- attribue zéro à un critère omis par le modèle ;
- recalcule le score global à partir de la somme des critères et le borne au maximum de la question.

Une simulation locale reproduit ces règles sur un jeu synthétique : doublon, identifiant inconnu, dépassement du maximum et critère omis. Cette simulation vérifie le contrat de normalisation, pas le comportement du modèle.

## Scénarios de référence

Six scénarios pédagogiques sont documentés dans `fixtures/french-ai-correction-scenarios-v15.42.0.json` :
- double pénalisation ;
- formulation alternative ;
- longueur sans critère ;
- idée correcte avec faute de langue ;
- critère global de langue ;
- identifiant dupliqué et dépassement du maximum.

**Ils ne sont pas exécutés sur le modèle.** Ils servent de cas de référence pour une future validation humaine ou un test d'intégration contrôlé.

## Résultats des contrôles

- Audit statique du contrat français : 14/14 contrôles.
- Simulation locale du bornage serveur : réussie.
- Vérification de l'interface : l'analyse IA reste obligatoire pour valider une réponse construite en examen blanc ; l'auto-évaluation reste informative.
- Aucun changement des questions, réponses de référence ou barèmes.

## Limites

Aucun appel à l'API OpenAI, aucune requête Supabase, aucun test de correction réel et aucun test navigateur/E2E n'ont été effectués. Le prompt est amélioré statiquement, mais la qualité effective des notes proposées par le modèle devra être évaluée sur des réponses anonymisées et validées par un enseignant.
