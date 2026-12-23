# Audit – Restauration des images officielles – V17.71.0

Date : 22/12/2026  
Base de travail : archive complète V17.70.0 et dossier de sources « Matières & Épreuves » fourni.

## Résultat

- 155 références d’images officielles étaient absentes du dossier `assets/official/`.
- 155 fichiers ont été restaurés à partir des questionnaires PDF officiels de Sciences fournis pour les années 2022 à 2026.
- Après restauration, les 215 chemins d’images `assets/official/` référencés dans `index.html` existent sur disque.
- Aucun document officiel n’a été remplacé par une illustration générée.

| Année | Images restaurées |
|---|---:|
| 2022 | 36 |
| 2023 | 31 |
| 2024 | 31 |
| 2025 | 22 |
| 2026 | 35 |
| **Total** | **155** |

## Méthode de restauration

1. Extraction des questionnaires PDF originaux depuis l’archive « Matières & Épreuves ».
2. Repérage des références d’images dans les données des questions de `index.html`.
3. Rendu de la page PDF correspondant au numéro de page mentionné dans le chemin d’image (`page-02.png`, `02.png`, etc.).
4. Enregistrement dans le chemin exact attendu par l’application, sans retoucher le contenu du document.
5. Vérification automatisée de l’existence de chaque référence locale.

Le contrôle visuel de la page `assets/official/2025/page-02.png` confirme qu’elle reproduit bien la page 2 du questionnaire Sciences 2025, avec le schéma « Fonctionnement de la tour solaire » et le tableau des transferts d’énergie. Cette page correspond à la capture signalée.

## Contrôles

- Références officielles `assets/official/` dans `index.html` : 215 chemins uniques.
- Références introuvables après restauration : 0.
- Fichiers restaurés : 155.
- Source des rendus : questionnaires PDF officiels fournis, et non une génération d’images.
- Version : `VERSION.txt`, pieds de page de l’application et de la simulation orale, `README.md`, `CHANGELOG.md`, manifeste audio et cache Service Worker alignés sur `17.71.0`.

## Cache et affichage hors ligne

Le Service Worker conserve sa stratégie network-first : une page officielle consultée est mise en cache pour une consultation hors ligne ultérieure. Les 215 pages ne sont pas toutes ajoutées au pré-cache d’installation afin d’éviter d’alourdir inutilement le téléchargement initial ; les images sont mises en cache à leur première consultation.

## Limites de cet audit

Cet audit vérifie les chemins d’images effectivement référencés dans `index.html`. Il ne prétend pas identifier des illustrations qui auraient été supprimées de la banque de questions sans laisser de référence, ni auditer les éventuelles images hébergées à l’extérieur du projet. Les autres matières feront l’objet d’un inventaire distinct si des références officielles y sont ajoutées.
