# Audit V17.61.8 — Laboratoire interactif Sciences

## Périmètre
Ajout d’une ressource autonome `laboratoire-interactif-sciences.html` et d’un accès depuis chaque leçon Sciences. Trois laboratoires sont proposés : mesure et représentation graphique (C7, C8, C10, C14), protocole sur la lumière et croissance végétale (C1, C3, C5, C13, C15), comparaison de perméabilité (C5, C7, C8, C12, C13, C15).

## Choix pédagogiques
- Les notions sont expliquées avant la manipulation.
- Les élèves doivent choisir un instrument, associer valeur et unité, choisir les axes, identifier variables et contrôles, puis formuler une conclusion limitée aux données.
- Les jeux de données du robinet et des plantes sont explicitement présentés comme pédagogiques/fictifs.
- La simulation de perméabilité est un modèle simplifié, pas une prédiction expérimentale.
- Les retours de vérification restent locaux à la page : aucune donnée élève, aucun résultat ni progression n’est envoyé ou enregistré.

## Intégration
- Accès ajouté dans l’en-tête de chaque leçon Sciences, à côté du livret d’ateliers et des fiches visuelles.
- Ressource ajoutée au cache du service worker.
- VERSION.txt, README.md, CHANGELOG.md, pied de page et nom de cache mis à jour en V17.61.8.

## Contrôles effectués
- JSON `DATA` comparé intégralement avec l’archive V17.61.7 : identique.
- Scripts inline de l’application et script du laboratoire : syntaxe JavaScript vérifiée avec Node.js.
- Présence du lien dans les leçons et du fichier dans le cache : vérifiée.
- Aucun objet question, identifiant, réponse, barème ou progression modifié.
- Archive ZIP : test d’intégrité effectué séparément.

## Limites
Pas de test navigateur réel, d’essai auprès d’élèves ni de validation par un enseignant. Les simulations ne doivent pas être interprétées comme des résultats scientifiques réels.
