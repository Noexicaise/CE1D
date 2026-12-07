# Préparation de l'audit RLS Supabase — V15.73.0

## Constat
Le dossier de livraison contient `SUPABASE_SETUP.md`, qui référence des scripts historiques d'installation/migration V6, V6.1, V8.0 et V8.1, mais ces fichiers ne sont pas présents dans le dossier de travail. La seule migration SQL disponible est `supabase/migrations/20261206_correct_writing_quota.sql`, qui concerne un quota applicatif désormais désactivé dans la fonction `correct-writing`.

## Livrable
`supabase/audit-rls-readonly-v15.73.0.sql` fournit sept requêtes en lecture seule pour extraire :
1. Tables publiques et activation/forçage RLS.
2. Politiques RLS avec commandes, rôles, expressions USING et WITH CHECK.
3. Privilèges déclarés sur les tables.
4. Fonctions SECURITY DEFINER, propriétaire, paramètres et définition.
5. Privilèges EXECUTE sur les fonctions.
6. Triggers des tables publiques.
7. Présence des tables sensibles attendues.

Le script ne contient aucune instruction DDL/DML, aucun `INSERT`, `UPDATE`, `DELETE`, `ALTER`, `CREATE` ou `DROP`.

## Ce que l'inspection permettra de vérifier
- Si les tables exposées dans le schéma `public` ont RLS activé.
- Si les politiques limitent bien les données au parent propriétaire et à l'élève authentifié concerné.
- Si les politiques sociales contrôlent les appartenances, l'approbation parentale et les désactivations.
- Si les fonctions `SECURITY DEFINER` ont un `search_path` fixé et des contrôles d'autorisation adéquats.
- Si les privilèges EXECUTE sont trop largement attribués.

## Limites
Les métadonnées SQL ne suffisent pas à démontrer la sécurité complète. Il faudra lire les définitions de politiques/fonctions et tester des scénarios avec deux comptes distincts (parent A, parent B, élève A, élève B) sur un projet de test. Ne pas publier les résultats contenant des définitions sensibles ou des identifiants de projet.

## Action nécessaire
Exécuter le fichier dans Supabase → SQL Editor, puis fournir les résultats des sept requêtes (ou un export CSV/JSON). Aucun accès à Supabase n'a été tenté depuis cette session.

Aucun appel OpenAI ou Supabase n'a été effectué ; aucun crédit API consommé.
