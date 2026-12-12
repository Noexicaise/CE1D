# Audit de réconciliation — Français V10.63.0

## Objet

Vérifier la différence entre le nombre d’activités présentes dans l’objet `DATA.fr` et le nombre réellement proposé dans l’application après exécution du module `FR_VARIETY_QUESTIONS`.

## Constat vérifié dans le code

- `DATA.fr` contient 199 activités réparties en huit chapitres.
- Le module `FR_VARIETY_QUESTIONS` injecte neuf activités supplémentaires au chargement.
- Le parcours français exécuté comporte donc 208 activités, sous réserve qu’aucun autre module ne modifie cette banque après cette injection.

## Détail des ajouts

| Chapitre | Nombre | Identifiants générés | Formats |
|---|---:|---|---|
| Lecture | 3 | `fr16-lecture-1` à `fr16-lecture-3` | Association, mise en ordre, réponse construite |
| Rédaction | 2 | `fr16-redaction-1` à `fr16-redaction-2` | 2 productions écrites |
| Organisation | 2 | `fr16-organisation-1` à `fr16-organisation-2` | Mise en ordre, association |
| Vocabulaire | 2 | `fr16-vocabulaire-1` à `fr16-vocabulaire-2` | Association, réponse construite |
| **Total** | **9** | | |

## Inventaire exécuté réconcilié

| Chapitre | DATA.fr | Ajouts runtime | Total exécuté |
|---|---:|---:|---:|
| Lecture | 35 | 3 | 38 |
| Grammaire | 23 | 0 | 23 |
| Conjugaison | 23 | 0 | 23 |
| Orthographe | 23 | 0 | 23 |
| Rédaction | 35 | 2 | 37 |
| Écoute | 30 | 0 | 30 |
| Organisation | 15 | 2 | 17 |
| Vocabulaire | 15 | 2 | 17 |
| **Total** | **199** | **9** | **208** |

## Conséquences pour la matrice des Socles

1. Les neuf ajouts doivent être inclus dans toute matrice de couverture réelle.
2. Les compétences des activités ajoutées sont plus ciblées que le seul `competencyId` générique : lecture mobilise l’inférence prudente et l’organisation chronologique ; rédaction exerce l’élaboration et la cohérence ; organisation exerce les organisateurs et la progression ; vocabulaire travaille le sens figuré et la précision lexicale.
3. Les identifiants `fr16-*` sont générés dynamiquement à partir du chapitre et de l’index de l’ajout. Ils ne sont pas présents dans le tableau `DATA.fr`.
4. Les filtres définitifs ne doivent pas être activés sur la base de cette seule réconciliation : les 208 activités doivent encore recevoir une qualification individuelle, avec compétence principale, compétences secondaires, degré direct/indirect et justification.

## Point particulier : productions écrites

La banque `DATA.fr` compte 14 activités `written` dans le chapitre rédaction. Les deux ajouts runtime sont également des productions écrites, soit 16 dans le chapitre rédaction après injection. D’autres activités `written` existent dans les chapitres lecture, écoute et organisation. Il faut donc distinguer le nombre de productions écrites du seul chapitre rédaction et le nombre total de réponses ouvertes dans toute la matière.

## Portée de la livraison

Cette version corrige la documentation et l’inventaire de la matrice. Elle ne modifie ni les exercices, ni les critères de réussite, ni les filtres de l’application, ni les données Supabase. Elle ne prétend pas achever le rattachement détaillé des 208 activités aux libellés officiels des Socles.
