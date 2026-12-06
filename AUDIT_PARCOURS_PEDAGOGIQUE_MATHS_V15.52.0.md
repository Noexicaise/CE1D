# Audit — parcours pédagogique des mathématiques — V15.53.0

Date : 7 décembre 2026  
Base : Cap-CE1D V15.51.0  
Périmètre : navigation et activités des neuf chapitres de mathématiques.

## 1. Constat de départ

La vue de leçon présentait auparavant une succession de quatre libellés, alors que l’interface proposait principalement deux modes explicites : théorie et exercices. L’étape « Transférer » figurait dans la taxonomie, mais aucune activité de transfert dédiée n’était disponible. Les 281 questions mathématiques demeuraient classées `practice` à l’issue de l’audit V15.51.0.

## 2. Parcours ajouté

Le parcours en cinq étapes est maintenant affiché dans chacun des neuf chapitres de mathématiques :

1. **Découvrir** : accès direct à l’illustration ou à la représentation d’ouverture du chapitre.
2. **Comprendre** : accès au cours, aux explications, aux méthodes, aux exemples guidés et aux points de vigilance.
3. **S’entraîner** : ouverture du sélecteur de session existant (5, 10, 15 ou toutes les questions). La banque, le mélange, l’adaptation et la sauvegarde restent inchangés.
4. **Vérifier** : lancement direct d’une courte session de cinq questions tirées aléatoirement de la banque du chapitre. Cette session reste une vérification courte à partir des exercices existants ; elle n’est pas présentée comme une épreuve indépendante.
5. **Transférer** : étape visible mais désactivée, explicitement marquée « en préparation ». Elle n’est pas artificiellement alimentée par des exercices d’entraînement renommés.

## 3. Limites assumées

- Les étapes Découvrir et Comprendre sont actuellement des points d’entrée de navigation dans les contenus existants, pas deux corpus de contenus nouvellement rédigés.
- La vérification réutilise la banque existante et n’introduit pas de nouvelle notation ni de seuil spécifique.
- Le transfert nécessite de créer des situations réellement nouvelles, avec changement de représentation ou de stratégie, puis de valider les consignes, réponses et barèmes. Cette étape reste donc non disponible.
- Le parcours n’ajoute pas de nouvel indicateur de maîtrise et ne modifie pas les réussites.

## 4. Préservation

Aucune question, réponse attendue, explication, aide, remédiation, rubrique de correction IA, barème, règle de calculatrice ou seuil de réussite n’a été modifié. Les données de progression locales et Supabase ne sont pas migrées ni réinitialisées par cette version.

## 5. Contrôles

Le script `scripts/audit-math-learning-route-v15.53.0.py` vérifie les neuf chapitres, les cinq étapes, les actions attendues, la désactivation du transfert et la préservation des 281 questions. Les scripts de qualité existants sont également exécutés dans la mesure de leur disponibilité.

Contrôles JavaScript : syntaxe vérifiée statiquement avec Node.js. Archive ZIP : intégrité testée. Aucun test navigateur réel, test de déploiement, appel OpenAI ou appel Supabase n’est effectué dans cet audit.
