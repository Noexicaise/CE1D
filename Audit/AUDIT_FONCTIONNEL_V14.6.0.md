# Audit fonctionnel — Cap-CE1D V14.6.0

## 1. Objet

Audit statique du socle fonctionnel de l'application après les audits pédagogiques et transversaux des réussites. La source est l'archive V14.5.0.

## 2. Régression majeure identifiée dans V14.5.0

Le contrôle des déclarations JavaScript a révélé l'absence d'un ensemble de fonctions essentielles au fonctionnement local de l'application :
- chargement et sauvegarde de la progression (`loadProgress`, `saveProgress`) ;
- chargement de l'utilisation et du temps de session (`loadUsage`, `persistTime`, `closeSession`, `activeDays`, `weekSeconds`) ;
- gestion des profils (`readProfiles`, `persistProfiles`, `activeProfile`, `activateProfile`, création, renommage, suppression et avatar) ;
- affichage de l'identité et des sélecteurs de profils ;
- fonctions statistiques et de présentation utilisées par le tableau de bord.

Ces fonctions étaient absentes du script principal de V14.5.0, même si les appels correspondants subsistaient. Cette régression aurait provoqué des erreurs JavaScript à l'exécution et compromis le parcours élève/parent ainsi que les réussites.

## 3. Correctifs de V14.6.0

- Restauration du socle de progression et de profils à partir de la dernière version complète connue du moteur (V14.2.0).
- Conservation du moteur de compétences détaillées de V14.4.0 et des règles transversales de V14.5.0.
- Conservation du code d'authentification parent/élève et de synchronisation Supabase déjà présent dans V14.5.0.
- Correction de la clé de matière dans le résumé des badges élève : le code utilisait `sc` au lieu de `sci` pour les sciences.
- Mise à jour du pied de page, de `VERSION.txt`, du manifeste, du cache du service worker, du README et du CHANGELOG.

## 4. Contrôles statiques

- Toutes les fonctions fondamentales recherchées sont maintenant déclarées.
- Les trois scripts JavaScript non vides passent `node --check`.
- La banque pédagogique est valide en JSON.
- Effectifs inchangés : 255 mathématiques, 199 français, 152 sciences, 226 néerlandais, soit 832 exercices.
- Configuration Supabase et guide SQL présents dans l'archive.
- Version 14.6.0 cohérente dans le pied de page, le manifeste, `VERSION.txt` et le cache du service worker.
- Archive ZIP contrôlée sans erreur.

## 5. Limites de validation

Une tentative de test navigateur automatisé local a été bloquée par l'environnement d'exécution (`ERR_BLOCKED_BY_ADMINISTRATOR`). Il n'est donc pas possible de conclure à un test navigateur réussi.

Les tests suivants restent à réaliser dans l'environnement de déploiement avec un vrai projet Supabase :
1. connexion parent par e-mail/mot de passe ;
2. création et chargement du compte famille ;
3. connexion élève par code et PIN via l'Edge Function `student-access` ;
4. lecture et écriture dans `student_progress` avec les politiques RLS ;
5. enregistrement d'une tentative, puis vérification des compétences et badges ;
6. déconnexion/reconnexion et contrôle de persistance sur un second appareil.

Aucune clé secrète n'a été ajoutée au navigateur. Aucune donnée cloud n'a été modifiée ou supprimée pendant cet audit.
