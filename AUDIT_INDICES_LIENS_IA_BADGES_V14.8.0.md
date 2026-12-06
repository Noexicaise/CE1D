# Audit pédagogique et évolutions — V14.8.0

Date : 06/12/2026

## 1. Indices

La banque contient 832 questions : 199 en français, 255 en mathématiques, 152 en sciences et 226 en néerlandais. Les 832 questions possèdent déjà un champ `hint`.

L'audit a relevé des formulations répétées et peu discriminantes, notamment « Relis la consigne… », « Repère les données utiles… » et, en néerlandais, « Lis attentivement la consigne… ». La fonction `questionHintText` détecte désormais ces familles de formulations et fournit à leur place une aide méthodologique fondée sur le type de question et la matière. Les indices non génériques restent prioritaires.

Limite : cette évolution améliore le ciblage à l'affichage ; elle ne constitue pas encore une réécriture éditoriale manuelle, question par question, de la totalité des 832 indices. Les indices très proches mais non détectés par les motifs restent à examiner lors d'une passe éditoriale dédiée.

## 2. Liens entre exercices et cours

Chaque exercice conserve son lien vers le cours du chapitre. Lorsqu'une question porte une compétence ou une description de compétence, le retour au cours cherche maintenant un titre de section correspondant dans le contenu de la leçon et fait défiler jusqu'à ce titre, qui est temporairement mis en évidence.

Audit indicatif des titres de section rapprochés à partir des libellés de compétence (au moins un terme significatif partagé) :

| Matière | Questions | Correspondance potentielle |
|---|---:|---:|
| Français | 199 | 126 (63 %) |
| Mathématiques | 255 | 217 (85 %) |
| Sciences | 152 | 58 (38 %) |
| Néerlandais | 226 | 60 (27 %) |
| **Total** | **832** | **461 (55 %) ** |

Ces taux mesurent un rapprochement lexical, pas une validation pédagogique de chaque association. Quand aucune section ne correspond, l'application ouvre le cours du chapitre sans inventer d'ancre. Les matières de sciences et de néerlandais nécessitent donc une cartographie explicite plus approfondie des sous-notions.

## 3. Analyse IA des réponses avec barème

153 questions `written` disposent d'une grille de critères : français 24, mathématiques 22, sciences 39, néerlandais 68. Elles bénéficient maintenant d'un bouton d'analyse IA après l'auto-correction guidée.

Le service existant `correct-writing` accepte un mode `rubric` en plus du mode historique `writing`. L'analyse IA :
- examine chaque critère indépendamment ;
- cherche une preuve dans la réponse de l'élève ;
- reconnaît les formulations équivalentes et les méthodes alternatives valides ;
- propose des points indicatifs sans dépasser le maximum du critère ni le barème total ;
- explique les éléments présents ou manquants.

L'IA ne coche pas les cases de la grille, ne modifie pas le score calculé par l'auto-correction et ne remplace pas une correction enseignante. Le consentement explicite, l'avertissement de confidentialité et la session parent authentifiée sont conservés. Le code de la fonction Edge doit être redéployé sur Supabase avant utilisation en production.

## 4. Cartes de réussite

La grille utilise maintenant des lignes de hauteur homogène sur grand écran, une zone de texte flexible, des retours à la ligne sûrs pour les titres longs et une règle dédiée aux petits écrans. Les descriptions ne sont pas tronquées.

## 5. Contrôles et limites

- Banque de 832 questions conservée.
- 153 grilles d'auto-correction recensées.
- Aucune réinitialisation de progression, de profils ou d'historique.
- Contrôles de syntaxe et cohérence des métadonnées à effectuer dans le contrôle final de livraison.
- Pas de test réel Gemini/Supabase possible depuis l'environnement de préparation ; un essai authentifié après déploiement reste indispensable.
