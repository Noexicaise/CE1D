# Correctifs V17.117.0 — Sciences, IA et remédiation

## Question `sci-mission-sol-roches-001`
Le champ `supportHtml` contenait les deux documents (profil du sol et tableau comparatif des roches), mais les rendus de questions n’inséraient que les supports officiels. Les documents étaient donc absents de l’écran malgré la consigne qui y renvoyait. Le rendu insère désormais le HTML documentaire intégré à la question avant les supports officiels.

La remédiation précise les trois étapes de raisonnement : identification des couches, choix/application d’un critère observable, puis distinction entre altération par le gel et transport/érosion par l’eau.

## Utilisation de l’IA
La confirmation de transmission est désormais mémorisée dans le stockage local du navigateur après acceptation. Elle n’est plus répétée à chaque demande sur cet appareil. Le parent doit toujours être authentifié ; aucun appel IA n’est effectué sans session parent. Effacer les données du site ou changer d’appareil fait réapparaître l’avertissement.

## Réponse incorrecte
Ajout d’un accès direct à la notion de cours liée à la question, sans perdre la réponse ni la position dans le parcours.

## Ressources officielles sciences 2025
Intégration des deux fichiers fournis : `page-05.png` (page 5, organigramme/question 3) remplace l’image erronée ; `page-22.png` est ajoutée pour la page 22/question 12. Les deux sont ajoutées au cache hors ligne.

## Limites des vérifications
Contrôles structurels et syntaxiques uniquement. Pas de test navigateur réel, mobile, Supabase ou de validation pédagogique externe.
