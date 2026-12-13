# Audit – Notation fractionnable des réponses construites – V17.62.21

## Objectif
Permettre une auto-évaluation plus fine lorsque le critère de correction prévoit explicitement plusieurs éléments donnant chacun droit à une fraction des points. La modification ne transforme pas l'auto-évaluation en correction objective.

## Périmètre modifié
20 critères de la banque Sciences sont décomposés en sous-critères structurés :
- démarche scientifique : conditions à maintenir identiques, mesures comparables, valeurs relevées ;
- matière : classements et indices expérimentaux ;
- corps : paramètres contrôlés et observations ;
- environnement : comparaisons, comptages, relations écologiques et bilans ;
- histoire des sciences : preuves documentaires et calculs de pression.

Les fractions utilisées sont celles indiquées dans les formulations existantes (0,25 ou 0,5 point). Chaque somme des sous-critères est vérifiée contre le nombre de points du critère parent. Aucun barème maximal de question n'est changé.

## Comportement fonctionnel
- Les exercices et les examens affichent des cases distinctes pour les sous-éléments fractionnés.
- L'estimation additionne les sous-points cochés, sans dépasser le maximum de la question.
- Les critères non fractionnés restent affichés comme une seule case.
- Les sélections d'examen sont stockées sous forme de jetons `critère:sous-critère`, compatibles avec les tableaux de brouillon existants (les anciens indices simples restent acceptés).
- Le corrigé détaillé restitue les sous-éléments sélectionnés.

## Limites
Cette évolution structure le barème déjà écrit ; elle ne vérifie pas automatiquement la pertinence scientifique d'une réponse. Les libellés de sous-critères restent une aide d'auto-évaluation. Le français n'a pas été modifié dans cette version : aucune grille n'y a été fractionnée sans analyse dédiée.

## Contrôles réalisés
- 20 critères fractionnés, 42 sous-critères ; toutes les sommes correspondent au critère parent.
- Test unitaire isolé : crédit partiel, total complet, jeton historique de critère entier et restitution d’une sélection cochée.
- Banques comparées à la V17.62.20 : 280 questions Français, 489 Maths, 207 questions dans les chapitres Sciences et 231 Néerlandais ; aucune question ni propriété antérieure modifiée après retrait du seul champ `parts`.
- Les six scripts JavaScript intégrés et le service worker passent `node --check`.
- Le JSON DATA est décodable.

## Contrôles prévus
- validation des sommes sous-critères / critère parent ;
- parsing JSON de DATA ;
- syntaxe de chaque script JavaScript ;
- comparaison des banques avec V17.62.20 ;
- contrôle ZIP.

Tests navigateur, Supabase/OpenAI en production et déploiement GitHub non réalisés.
