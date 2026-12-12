# V14.2.0 – Harmonisation des badges de maîtrise et régularité

## Objectif
Corriger deux incohérences identifiées dans l'audit transversal V14.1.0, sans toucher aux critères pédagogiques de réussite.

## 1. Badges de maîtrise : unité commune

Avant cette version, les badges « Connaisseur » et « Maîtrise confirmée » comptaient :
- les compétences détaillées individuellement dans les chapitres mathématiques et dans six chapitres français ;
- les chapitres entiers pour les sciences, le néerlandais et les chapitres français suivis globalement.

Les unités n'étaient donc pas comparables.

Désormais, ces deux badges comptent des **chapitres maîtrisés** dans les quatre matières :
- un chapitre suivi globalement compte comme maîtrisé lorsque ses critères de chapitre sont satisfaits ;
- un chapitre suivi par compétence ne compte que lorsque toutes ses compétences actives sont confirmées ;
- les seuils, le nombre minimal de tentatives, la pondération et les validations humaines restent inchangés.

Libellés :
- « Connaisseur des chapitres » : maîtriser 5 chapitres ;
- « Maîtrise confirmée » : maîtriser 10 chapitres.

## 2. Régularité : remplacement du sprint journalier

L'ancien badge « Sprint de révision » récompensait dix exercices effectués le même jour. Il valorisait le volume concentré et faisait doublon avec d'autres badges de volume.

Il est remplacé par « Régularité hebdomadaire » :
- objectif : travailler au moins quatre jours différents au cours d'une même semaine ;
- les dates sont regroupées par semaine commençant le lundi ;
- le badge se débloque si au moins une semaine atteint quatre jours actifs.

Le badge « La régularité paie » (cinq exercices dans une journée) est conservé : il s'agit d'un indicateur distinct, et non du badge de régularité à long terme.

## 3. Éléments inchangés

- Seuils 75 % / 85 % et minimum 2 / 3 tentatives.
- Pondération des trois dernières tentatives 1-2-3.
- Calcul des compétences, chapitres et validations humaines.
- Examens blancs, correction IA, Supabase et historique des résultats.
- Badges personnalisés et réglages parentaux.

Aucune progression, tentative, donnée Supabase ou configuration n'a été supprimée.

## 4. Contrôles effectués
- Scripts JavaScript intégrés contrôlés avec `node --check`.
- Structure JSON des 832 exercices conservée.
- Métadonnées de version et cache du service worker mis à jour.
- Archive ZIP contrôlée.
- Aucun test de bout en bout dans navigateur réel ni test d'intégration Supabase effectué.
