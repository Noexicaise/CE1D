# QA – Affichage des supports officiels V17.81.0

## Modifications
- Agrandissement intégré depuis les questions et la bibliothèque, sans quitter le parcours.
- Fermeture par bouton, clic sur l’arrière-plan ou touche Échap (comportement natif de `<dialog>`).
- Lien distinct pour ouvrir l’image originale dans un onglet.
- Mise en page responsive pour les petits écrans.
- Bouton facultatif de mise en cache des pages de la bibliothèque, par lots de cinq, avec progression et décompte des échecs.
- Pré-cache des 102 fichiers sources distincts réellement associés aux questions officielles (environ 4,2 Mo), en complément des ressources déjà listées.
- Installation du Service Worker rendue tolérante aux erreurs individuelles : une ressource manquante ou un dépassement de quota ne bloque plus toute la mise en cache.

## Contrôles effectués
- Les 102 chemins `officialSupports` existent et sont inscrits dans la liste du Service Worker.
- Les 420 entrées du manifeste visuel ont un fichier source présent et décodable (aucune erreur Pillow).
- Tous les 365 chemins de pré-cache du Service Worker existent dans l'archive.
- La liste de pré-cache représente environ 79,1 Mo ; les pages associées directement aux questions sont donc disponibles hors ligne après installation réussie du Service Worker.
- La bibliothèque propose en plus le téléchargement facultatif des 420 pages de son manifeste pour consultation hors ligne.
- Syntaxe JavaScript vérifiée avec Node.js pour `index.html`, `supports-visuels-officiels.html` et `service-worker.js`.
- Versions synchronisées : `VERSION.txt`, pieds de page de l’application et de la bibliothèque, README, CHANGELOG, manifeste audio et nom du cache Service Worker.

## Limites du contrôle
Le navigateur headless disponible dans l’environnement de construction a refusé la navigation locale (`ERR_BLOCKED_BY_ADMINISTRATOR`). L’ouverture réelle du dialogue, le zoom sur appareil tactile et la consultation hors ligne n’ont donc pas pu être validés en test de bout en bout sur un navigateur. Les vérifications ci-dessus sont des contrôles statiques et d’intégrité des fichiers ; un essai final sur GitHub Pages et un téléphone reste recommandé.
