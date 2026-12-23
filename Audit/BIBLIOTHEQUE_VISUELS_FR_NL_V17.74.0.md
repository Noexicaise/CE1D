# Audit des supports visuels officiels – Français et Néerlandais – V17.74.0

Date : 23/12/2026

## Périmètre et méthode

Les questionnaires PDF fournis dans `Matières & Épreuves.zip` ont été examinés. Les pages sélectionnées contiennent des cartes, photographies, affiches, illustrations ou documents visuels effectivement présents dans les originaux. Chaque page est rendue intégralement depuis le PDF source en WebP (échelle 1,45 ; qualité 84), ce qui préserve le texte, la mise en page et les éléments vectoriels. Aucun visuel n’a été recréé.

## Ressources intégrées

| Matière | Années | Type | Pages |
|---|---|---|---:|
| Français | 2022–2026 | Documents de lecture et dossiers informatifs | 23 |
| Néerlandais | 2025–2026 | Lecture, documents fonctionnels et fiches d’expression orale | 36 |
| **Total** | | | **59** |

Les fichiers sont dans `assets/official/language-supports/` et leur inventaire dans `manifest.json`. Taille totale des 59 rendus : environ 5 Mo.

## Accès dans l’application

Depuis les parcours Français ou Néerlandais, le bouton « Supports visuels officiels » ouvre une bibliothèque filtrable par matière, année et type de support. Chaque vignette ouvre la page en taille complète. Les images sont en chargement différé et mises en cache après leur première consultation ; elles ne sont pas toutes préchargées lors de l’installation de l’application.

## Fidélité et limites

- Les pages sont des rendus de pages PDF officielles, non des illustrations générées.
- Le numéro affiché est le numéro de page PDF, qui peut différer de la pagination imprimée sur le livret.
- Les 59 pages constituent une sélection des pages contenant des éléments visuels utiles ; ce n’est pas une conversion intégrale de tous les livrets.
- Les documents sont proposés comme ressources officielles consultables. Ils ne sont pas liés arbitrairement à des questions de la banque originale de Cap CE1D, car ces questions ne reprennent pas systématiquement les épreuves officielles.
- Les archives NL 2023/2024 et les autres années d’expression orale ne sont pas encore couvertes par cette première bibliothèque.

## Contrôles techniques

- 59 images WebP générées et décodées ; taille totale environ 5 Mo.
- 59 entrées du manifeste contrôlées : chaque fichier existe et n’est pas vide.
- Bibliothèque accessible depuis les parcours Français et Néerlandais.
- JavaScript de la page principale et de la bibliothèque contrôlé.
- Service Worker, README, CHANGELOG, VERSION et manifeste audio synchronisés en 17.74.0.
