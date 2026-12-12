# Audit pédagogique global — V10.23.0

## Portée de la revue

L'audit porte sur les quatre matières et leurs chapitres de la version V10.22.0, enrichis dans V10.23.0. Les contrôles automatiques examinent la présence et la structure des contenus ; ils ne prétendent pas certifier à eux seuls l'exhaustivité pédagogique ni prédire le résultat à l'épreuve externe.

## Résultats de l’inventaire des banques

| Matière | Chapitres | Activités | Leçons avec au moins 250 mots cumulés | Sections structurées (≥ 3) |
|---|---:|---:|---:|---:|
| Français | 8 | 199 | 8/8 | 8/8 |
| Mathématiques | 9 | 255 | 9/9 | 9/9 |
| Sciences | 8 | 151 | 8/8 | 8/8 |
| Néerlandais | 10 | 226 | 10/10 | 10/10 |
| **Total** | **35** | **831** | **35/35** | **35/35** |

Le volume est calculé sur le texte de théorie, les sections guidées, les exemples et les encadrés de méthode. C’est un contrôle de présence et de profondeur minimale, pas une notation de la qualité rédactionnelle.

## Renforcement du néerlandais

Les 10 chapitres disposent maintenant de quatre étapes d'apprentissage structurées, d'un exemple guidé, d'un piège à éviter, d'une méthode et d'une pause active. La langue d'explication est explicitement le français. Les phrases néerlandaises sont conservées comme objets d'apprentissage et traduites en français.

Chapitres : présent des verbes, vocabulaire, ordre des mots et négation, compréhension de texte, production écrite et orale, compréhension à l'écoute, lecture de documents A2-, rédaction A2-, expression orale et interaction.

## Schémas et supports visuels

Les 35 chapitres disposent d’une carte de synthèse dédiée.

- Français : schémas de synthèse conservés dans les 8 chapitres.
- Sciences : schémas de synthèse conservés dans les 8 chapitres.
- Néerlandais : 10 cartes de synthèse ajoutées.
- Mathématiques : 9 cartes de synthèse ajoutées, en complément des outils interactifs déjà présents.

Les schémas sont accompagnés d'explications textuelles et ne reposent pas uniquement sur les couleurs.

## Filtres avancés

Dans chaque matière, l'élève peut filtrer les chapitres par :
- recherche dans le titre, l'objectif, les thèmes et les énoncés ;
- état : à découvrir, à consolider ou maîtrisé ;
- domaine du programme ;
- niveau ;
- nombre d'activités disponibles.

L'état « maîtrisé » se fonde sur `chapterCompetency()` : seuil, nombre minimal de tentatives et moyenne pondérée des trois derniers essais selon les réglages parentaux. Les examens blancs ne valident pas une compétence de chapitre.

## Accueil élève

L'accueil présente désormais les compétences confirmées les plus récemment (d'après la date des dernières tentatives), les badges actuellement débloqués et une prochaine étape de révision. La recommandation ouvre directement le chapitre concerné.

## Audit des critères de réussite

L'audit des 35 compétences, les seuils 75/85 %, les minima de 2/3 tentatives et les badges personnalisés sont conservés. Les indicateurs de l'accueil et les cartes de chapitres se réfèrent à la même règle de maîtrise.

## Limites et validation humaine requise

- Le volume de mots et le nombre d'activités sont des indicateurs de dépistage, pas une mesure de qualité ou d'exhaustivité.
- Les productions écrites et orales ne peuvent pas être pleinement évaluées par un simple score automatisé ; la prononciation n'est pas mesurée par l'application.
- Les notions et formulations doivent rester confrontées aux documents vus en classe, aux Socles de compétences et aux épreuves CE1D officielles.
- Les seuils de maîtrise sont des réglages de suivi pédagogique, pas des seuils officiels de réussite au CE1D. Les deux compétences orales néerlandaises demandent une validation humaine complémentaire.

## Intégrité technique

- Aucun changement de schéma Supabase.
- Aucune migration SQL.
- Aucune suppression, remise à zéro ou réécriture de l'historique élève.
- Les filtres sont locaux à l'affichage et ne modifient pas les résultats.
