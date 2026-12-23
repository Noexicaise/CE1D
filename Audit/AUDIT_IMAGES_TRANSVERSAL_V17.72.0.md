# Audit transversal des images – V17.72.0

Date : 22/12/2026  
Périmètre : ressources locales référencées dans les pages HTML, scripts et données de l'application, ainsi que les fichiers raster présents dans `assets/`.

## Résultat

- 217 références locales uniques analysées par le script d'audit.
- 0 référence manquante.
- 0 référence vide.
- 0 fichier raster illisible après correction.
- 238 fichiers raster officiels présents dans `assets/official/`, tous décodables.
- Les références officielles organisées par année couvrent 2022 à 2026. Le nombre de chemins distincts relevés dans `index.html` est : 2022 (43), 2023 (52), 2024 (49), 2025 (33), 2026 (35), auxquels s'ajoutent trois noms de pages 2026 sans dossier d'année.

## Anomalie corrigée

Le chemin `assets/official/2024/31.png` existait, mais le fichier était vide (0 octet). Il était référencé par la question 11 de l'épreuve officielle de Sciences 2024, consacrée à la digestion.

La page a été extraite du PDF source fourni (`2024_CE1D_SC_questionnaires.pdf`), puis restaurée au même emplacement. Le fichier restauré mesure 993 × 1404 pixels et pèse 107 515 octets. Il s'agit de la page officielle, pas d'une illustration reconstituée.

## Robustesse d'affichage

Un gestionnaire d'erreur d'image a été ajouté à l'application. Si une image ne peut pas être chargée (réseau, cache ou fichier ultérieurement supprimé), l'icône cassée est remplacée par un message accessible qui reprend le texte alternatif de l'image. Le mécanisme couvre aussi les images ajoutées dynamiquement lors de l'affichage des questions.

## Contrôles techniques

- `scripts/audit-image-assets.py` : contrôle des références locales, des fichiers vides et du décodage des images raster.
- Résultat du script : 217 références, aucune anomalie.
- Syntaxe des six scripts JavaScript intégrés à `index.html` : OK.
- Syntaxe de `service-worker.js` : OK.
- Version : `VERSION.txt`, pied de page, README et CHANGELOG synchronisés en 17.72.0.
- Cache Service Worker : `cap-ce1d-2027-v17-72-0`.
- Archive ZIP : test d'intégrité réussi.

## Limites de cet audit

Cet audit vérifie les références déjà présentes dans le code et l'intégrité des fichiers. Il ne prouve pas qu'une question qui ne contient aucune référence visuelle ne devrait pas en avoir une. La comparaison pédagogique exhaustive de chaque question des quatre matières avec tous les livrets PDF reste un chantier distinct. Aucune illustration de remplacement n'a été inventée pour les documents officiels.
