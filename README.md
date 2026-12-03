# Cap CE1D 2027 – Version 6.0.0

## V6 : comptes parent et familles séparées

- Chaque parent s'inscrit avec son propre compte Supabase Auth.
- Une famille est créée automatiquement à l'inscription.
- Un parent peut créer, renommer, réinitialiser et supprimer plusieurs profils enfants.
- Chaque enfant possède sa propre progression et ses temps de travail.
- Les données sont synchronisées entre iPad, ordinateur et autres appareils.
- Les politiques RLS limitent l'accès aux enfants de la famille du parent connecté.
- Le cache local est remplacé par les données de la famille à chaque connexion : il n'est plus fusionné avec les données d'un autre compte.
- Le service worker ne met jamais en cache les réponses Supabase Auth / Data API, afin d'éviter les données périmées ou croisées.

## Déploiement

1. Dans Supabase, ouvre **SQL Editor**.
2. Copie et exécute `supabase-v6-migration.sql` (script idempotent).
3. Vérifie que les tables `families`, `students` et `student_progress` sont créées.
4. Le script crée une famille pour les comptes Auth déjà existants.
5. Le script migre les anciennes données de `ce1d_progress` vers un profil « Maya » dans la famille correspondante. Ne supprime pas l'ancienne table avant d'avoir vérifié les données.
6. Remplace les fichiers du dépôt GitHub par ceux de cette archive.
7. Conserve `supabase-config.js` avec l'URL et la clé `sb_publishable_...` du projet.
8. Commit et Push. Recharge l'application ; le service worker V6 remplace le cache précédent.

## Première connexion

- Le bouton « Créer un compte parent » crée un compte Supabase Auth.
- Selon le paramétrage Supabase, une confirmation de l'adresse e-mail peut être demandée avant la première connexion.
- Connecte-toi ensuite et crée les profils enfants depuis l'espace parent.
- Pour les comptes existants, la progression historique de Maya est migrée par le script SQL.

## Réinitialiser le parcours d'un enfant

Dans l'espace parent, sélectionne l'enfant puis utilise « Réinitialiser son parcours ». Cette action supprime ses tentatives, chapitres validés et temps de travail, mais conserve son compte enfant. Une confirmation est demandée.

La suppression d'un profil enfant supprime aussi sa progression associée.

## Diagnostic de progression fantôme

La V5 stockait les profils dans le `localStorage` partagé par le navigateur. Les profils pouvaient donc être fusionnés lors d'une connexion avec un autre compte parent. La V6 ne fusionne plus les profils locaux avec les données cloud à la connexion. Les données cloud du compte authentifié sont la source de vérité. Les réponses Supabase ne sont plus mises en cache par le service worker.

Si un ancien résultat erroné subsiste déjà dans Supabase, connecte-toi au bon compte parent, sélectionne le bon enfant et utilise « Réinitialiser son parcours ». Ne fais cela qu'après avoir confirmé qu'il s'agit bien d'un profil de test et non des résultats réels de Maya.

## Sécurité et limites

- La clé `sb_publishable_...` peut être utilisée côté navigateur ; ne jamais publier une clé `service_role` ou une clé secrète.
- La protection des données repose sur les politiques RLS du script SQL.
- La V6 fournit des comptes parents et des profils enfants gérés par le parent. Les enfants n'ont pas encore de compte Auth autonome.
- La V6.1 ajoutera les groupes d'étude, invitations et défis entre amis, avec partage limité aux données explicitement choisies.
- Les contenus pédagogiques restent à enrichir dans une version ultérieure.

## Fichiers

- `index.html` : application.
- `supabase-config.js` : URL et clé publishable du projet.
- `supabase-v6-migration.sql` : schéma multi-familles et migration des données existantes.
- `supabase-setup.sql` : copie du script de migration V6.
- `service-worker.js` : cache V6 sans mise en cache des API Supabase.
- `maya-avatar.jpg` : avatar actuel.
- `manifest.webmanifest` : métadonnées PWA.
