# Audit des corrections — V16.30.0

## Demandes traitées

1. **Numérotation des leçons** : le numéro vert reste affiché dans sa pastille ; le préfixe numérique éventuel du titre est retiré à l’affichage. Les données sources des autres matières ne sont pas réécrites pour cette présentation.
2. **Conjugaison néerlandaise** : le passage sur `zijn`, `hebben` et `gaan` devient un tableau à quatre lignes de personnes (ik, jij, hij/zij, wij) et trois colonnes de verbes. Le rappel de l’inversion dans les questions est conservé.
3. **Exports parentaux** : la fonction `printReport()` génère maintenant une page HTML complète avec sa propre feuille CSS, styles A4 et lancement de l’impression après chargement. La feuille de style globale de l’application ne fuit plus dans le document imprimé.
4. **Bilan hebdomadaire** : les chapitres indiqués sont ceux travaillés pendant la période ; le temps par matière est explicitement signalé comme non ventilé dans les données hebdomadaires. Le bilan global conserve les chapitres maîtrisés et le temps cumulé.
5. **Chevauchements** : ajout de règles de retour à la ligne et de largeur maximale pour les liens des ateliers/ressources, y compris sur petits écrans.

## Contrôles

- JSON DATA extrait et analysé : réussi.
- Vérification présence du tableau de conjugaison et des trois verbes : réussi.
- Vérification du rendu sans double numérotation dans `lessonGuideHTML` : réussi.
- Vérification du document de bilan autonome (`<head>`, `<style>`, `<body>`, `window.print`) : réussi.
- Syntaxe JavaScript des blocs inline : à vérifier dans le script d’audit ci-joint avant diffusion.
- Aucun test d’impression réel dans Chrome/Safari ni test visuel multi-appareils effectué dans cet environnement.

