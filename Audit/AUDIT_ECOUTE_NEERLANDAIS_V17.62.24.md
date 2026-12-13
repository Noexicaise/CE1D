# Audit et enrichissement – compréhension à l’audition en néerlandais – V17.62.24

## Périmètre observé

Le chapitre `luisteren` comptait 31 activités et 26 fichiers audio néerlandais référencés (`assets/audio/nl-listening-01.mp3` à `nl-listening-26.mp3`). Les 26 références et fichiers sont conservés. Les nouvelles activités réutilisent uniquement des extraits dont le script néerlandais est déjà présent dans les données de la banque. Aucun fichier audio n’a été créé ou remplacé.

## Constat pédagogique

La banque proposait déjà des repérages de détails isolés (heure, quai, arrêt, durée), des réponses construites et plusieurs productions écrites avec barèmes. L’activité Q31 introduisait déjà la comparaison entre deux changements annoncés. L’enrichissement vise donc des opérations complémentaires, plutôt que de multiplier les questions de repérage élémentaire.

## Ajouts V17.62.24

| ID | Support audio | Opération travaillée | Barème |
|---|---|---|---:|
| Q32 | `nl-listening-26.mp3` | Distinguer une information inchangée des changements annoncés | 2 points |
| Q33 | `nl-listening-17.mp3` | Organiser trois étapes dans l’ordre chronologique | 3 points |
| Q34 | `nl-listening-19.mp3` | Distinguer la date de l’événement de la date limite d’inscription | 2 points |
| Q35 | `nl-listening-06.mp3` | Sélectionner et organiser transport, activités et montant | 4 points |

Les consignes et les explications pédagogiques restent en français. Les documents sonores et les expressions ciblées restent en néerlandais. Les barèmes attribuent un point par élément attendu, sans exiger la traduction intégrale du message.

## Contrôles effectués

- 35 activités au total dans le chapitre après ajout.
- Les 4 nouveaux identifiants `luisteren-q032` à `luisteren-q035` sont uniques.
- Les barèmes totalisent respectivement 2, 3, 2 et 4 points, conformément au maximum de chaque activité.
- Chaque référence audio ajoutée existe dans `assets/audio/`.
- Les 26 fichiers audio NL présents avant modification sont conservés.
- Aucun contenu antérieur du chapitre n’a été modifié ; seules deux sections méthodologiques ont été ajoutées et quatre activités ont été ajoutées à la fin.

## Limites

Les fichiers MP3 n’ont pas été réécoutés dans ce contrôle ; l’audit repose sur les scripts `audioText` présents dans les données et sur la vérification des références de fichiers. Aucun test navigateur, mobile, Supabase ou déploiement GitHub Pages n’a été réalisé.
