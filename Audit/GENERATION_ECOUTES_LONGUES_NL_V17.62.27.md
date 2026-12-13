# Génération des écoutes longues NL — V17.62.27

## Objet
Préparer la génération contrôlée des deux nouveaux documents oraux conçus en V17.62.26, sans toucher aux 26 MP3 néerlandais déjà présents.

## Fichiers ajoutés
- `audio-manifest-nl-long.json` : deux entrées (`nl-listening-27` et `nl-listening-28`), voix `piper|nl_BE-nathalie-medium`, débit 0,88 et sorties `assets/audio/nl-listening-27.mp3` / `assets/audio/nl-listening-28.mp3`.
- `generate_nl_long_audio.py` : script dédié à ces deux fichiers. Il vérifie `/api/health` et `/api/voices`, attend chaque tâche, valide une taille minimale du résultat et saute les fichiers déjà présents. L'option `--force` est nécessaire pour remplacer les deux fichiers cibles.
- `audio-scripts/nl/NL-LISTENING-27-schooluitstap.txt` et `NL-LISTENING-28-jeugdcentrum.txt` : scripts relus et balisés avec deux interlocuteurs (`emma`, `lucas`).

## Exécution sur un poste ayant accès au NAS

```bash
python3 -m pip install requests
python3 generate_nl_long_audio.py https://tts-dev.noexicaise.synology.me ./assets/audio
```

Le script doit être lancé depuis la racine du projet extrait. Les MP3 produits doivent ensuite être écoutés pour contrôler la prononciation belge, les heures, les nombres, les changements d'interlocuteur et la durée. Ne pas intégrer les deux activités dans le parcours avant cette validation audio.

## Limitation de cette livraison
L'environnement de travail ne peut pas résoudre le nom DNS du NAS de développement ni joindre son adresse locale `192.168.1.10:8086`. La génération effective des MP3 n'a donc pas été exécutée ici. Aucun MP3 n'a été ajouté et aucune question active de la banque n'a été modifiée.

## Préservation
- 38 activités actives dans `nl/luisteren` inchangées.
- Les 26 fichiers `assets/audio/nl-listening-01.mp3` à `nl-listening-26.mp3` inchangés.
- Données pédagogiques intégrées dans `index.html` inchangées.
