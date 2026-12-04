# Cap CE1D 2027 – Version 6.3.2

Application web de préparation au CE1D, avec espaces séparés pour les parents et les élèves.

## Fonctionnalités

- Un compte parent Supabase Auth par famille.
- Un parent peut gérer plusieurs profils enfants au sein de sa famille.
- Chaque enfant conserve sa progression et son temps de travail.
- Le parent peut activer un accès élève individuel pour un profil.
- L'élève se connecte avec un code élève aléatoire de 8 caractères et un PIN de 4 à 6 chiffres.
- Le PIN est haché côté serveur (PBKDF2-SHA-256 avec sel individuel) et n'est pas stocké en clair.
- Chaque élève utilise un utilisateur Supabase Auth distinct.
- Les politiques RLS limitent l'accès de l'élève à son profil et à sa progression.
- Les sessions Supabase sont persistées dans le navigateur et restaurées au rechargement, sous réserve que le navigateur n'efface pas ses données de site.
- L'écran initial ne présente pas de nom, de photo, de matière ni de statistiques avant authentification.

## Mise à jour depuis la V6.3

La version 6.3.2 améliore l'identification du profil actif, clarifie le choix d'avatar, remonte le bloc « TON PARCOURS » et rend la déconnexion élève accessible depuis l'en-tête.

Consulte `CHANGELOG.md` pour l'historique des évolutions connues.

**Aucune nouvelle migration SQL et aucun redéploiement de la fonction Edge `student-access` ne sont nécessaires** si la base V6/V6.1 et la fonction Edge sont déjà installées et opérationnelles.

### Publication GitHub Pages

1. Décompresser l'archive.
2. Remplacer dans le dépôt GitHub les fichiers statiques par ceux du dossier `CE1D-main`.
3. Conserver le fichier `supabase-config.js` déjà configuré avec l'URL du projet et sa clé publishable.
4. Ne pas publier de clé `service_role`.
5. Commit et push, puis attendre la fin du déploiement GitHub Pages.
6. Recharger le site. Si l'ancienne interface reste affichée, effectuer un rechargement forcé ou vider le cache du site.

Ne pas remplacer ni redéployer `supabase/functions/student-access/index.ts` pour cette seule mise à jour.

## Installation initiale Supabase (uniquement si elle n'a pas déjà été faite)

### 1. Migration multi-familles V6

Dans Supabase → SQL Editor, exécuter `supabase-v6-migration.sql`.

### 2. Migration accès élève V6.1

Après la migration V6, exécuter `supabase-v6.1-student-access.sql`.

### 3. Fonction Edge `student-access`

Le code se trouve dans `supabase/functions/student-access/index.ts`.

Depuis un terminal, à la racine du projet contenant le dossier `supabase/` :

```bash
supabase login
supabase link --project-ref VOTRE_PROJECT_REF
supabase functions deploy student-access --no-verify-jwt
```

Remplacer `VOTRE_PROJECT_REF` par la référence exacte du projet visible dans Supabase. L'option `--no-verify-jwt` permet à la fonction de recevoir la demande initiale de connexion élève sans session préalable ; la fonction contrôle elle-même l'authentification parentale pour les opérations protégées.

La fonction utilise les variables d'environnement Supabase côté serveur. **Ne jamais placer la clé `service_role` dans les fichiers du site ou dans GitHub.**

Alternative : créer une fonction Edge nommée `student-access` dans le Dashboard Supabase, coller le contenu du fichier `supabase/functions/student-access/index.ts`, puis déployer.

## Activer un accès élève

1. Le parent se connecte à l'espace parent.
2. Dans « Gestion des profils élèves », sélectionner le profil concerné et choisir « Activer accès élève + PIN ».
3. Définir un PIN de 4 à 6 chiffres et le confirmer.
4. Communiquer le code élève et le PIN à l'enfant par un canal privé.
5. L'enfant ouvre le site et saisit son code élève et son PIN dans « Connexion élève ».

## Désactiver et réinitialiser

- « Désactiver l'accès élève » révoque l'accès élève sans supprimer le profil ni sa progression.
- « Réinitialiser son parcours » remet à zéro les données pédagogiques du profil selon les fonctions de l'application.
- Supprimer un profil enfant supprime les données associées selon les contraintes de la base.

## Sécurité et limites

- La clé publishable Supabase peut être présente dans le navigateur ; elle n'est pas un secret.
- La clé `service_role` doit rester exclusivement côté serveur.
- Le PIN est vérifié et haché dans la fonction Edge.
- Les politiques RLS assurent l'isolation des données entre profils.
- L'accès élève est une authentification simplifiée adaptée à un usage familial/scolaire ; il ne constitue pas un système d'identité à assurance élevée.
- Utiliser de préférence un PIN de 6 chiffres, unique et non évident.

## Fichiers principaux

- `index.html` : application web.\n- `CHANGELOG.md` : historique des versions et fonctionnalités.
- `supabase-config.js` : URL Supabase et clé publishable.
- `supabase-v6-migration.sql` : migration multi-familles V6.
- `supabase-v6.1-student-access.sql` : migration de l'accès élève.
- `supabase/functions/student-access/index.ts` : fonction Edge utilisée pour l'accès élève.
- `service-worker.js` : cache de l'application.
- `manifest.webmanifest`, `cap-ce1d-icon.svg` et `maya-avatar.jpg` : ressources de l'application.
