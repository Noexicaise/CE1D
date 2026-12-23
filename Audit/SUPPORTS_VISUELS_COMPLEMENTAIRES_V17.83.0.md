# Supports visuels complémentaires en sciences — V17.83.0

Base de travail : archive V17.82.0.

## Modifications

- `energie-son-q002` : schéma du montage de la sonnette sous cloche, avec retrait progressif de l’air. Le visuel ne prétend pas que le son cesse instantanément.
- `environnement-v1637-q03` : comparaison des deux parcelles. Le visuel reprend seulement les conditions et observations présentes dans l’énoncé ; il ne fournit aucune mesure inventée.
- `histoire-v1639-q06` : coupe schématique du dispositif de récupération de la rosée, montrant le trajet des gouttelettes vers le récipient, sans chiffre ni rendement ajouté.

## Limite volontaire

La question sur l’évolution de la proportion d’insectes foncés (`histoire-v1639-q03`) reste sans graphique : aucune série de données numériques n’est fournie. En fabriquer une donnerait une information expérimentale fictive.

Tous les visuels ajoutés sont des schémas pédagogiques originaux, et non des documents officiels.

## Contrôles effectués

- Vérification de l’unicité des trois identifiants de taxonomie ciblés avant insertion.
- Vérification de la validité JSON de l’objet `DATA` embarqué.
- Vérification de la présence des trois champs `visual` dans les questions attendues.
- Synchronisation de `VERSION.txt`, `README.md`, `CHANGELOG.md`, des pieds de page et du cache du service worker.
- Aucun test réel dans Safari iOS/iPadOS n’a été exécuté.
