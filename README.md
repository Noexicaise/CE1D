# Cap CE1D 2027 – Version 6.1.0

## Modèle de comptes

- Un compte parent Supabase Auth par famille.
- Un parent peut créer et gérer plusieurs profils enfants.
- Chaque enfant conserve sa progression et ses temps de travail.
- Le parent peut activer un compte élève individuel pour chaque profil.
- L'élève se connecte avec un code élève aléatoire de 8 caractères et un PIN de 4 à 6 chiffres.
- Le PIN est haché côté serveur (PBKDF2-SHA-256 avec sel individuel) et n'est jamais stocké en clair.
- Chaque élève dispose d'un utilisateur Supabase Auth distinct.
- Les politiques RLS limitent l'élève à son propre profil et à sa propre progression.
- Le parent peut changer le PIN en le reconfigurant ou désactiver l'accès ; le parcours reste conservé.

## Déploiement propre

### 1. Migration V6

Si ce n'est pas déjà fait, exécuter `supabase-v6-migration.sql` dans Supabase SQL Editor.

### 2. Migration V6.1

Exécuter `supabase-v6.1-student-access.sql` dans Supabase SQL Editor. Elle ajoute les champs d'accès et les politiques RLS pour les élèves.

### 3. Déployer la fonction Edge

Le dossier `supabase/functions/student-access/` doit être placé à la racine du projet Supabase local.

Avec Supabase CLI :
```bash
supabase login
supabase link --project-ref uybznxcgqruwymvbrxsa
supabase functions deploy student-access --no-verify-jwt
```
Remplacer le project-ref par l'identifiant exact du projet affiché dans Supabase (sans espaces). La fonction utilise automatiquement `SUPABASE_URL`, `SUPABASE_ANON_KEY` et `SUPABASE_SERVICE_ROLE_KEY` côté serveur. Le paramètre `--no-verify-jwt` est nécessaire car l'action de connexion élève doit accepter une requête sans session préalable ; la fonction vérifie elle-même le jeton parent pour les actions `set_pin` et `disable`. Ne jamais placer la clé `service_role` dans le site GitHub.

Alternative : créer une Edge Function `student-access` dans le Dashboard Supabase et coller le contenu de `supabase/functions/student-access/index.ts`, puis déployer.

### 4. Publier le site

Remplacer les fichiers statiques du dépôt GitHub par ceux de l'archive V6.1. Conserver `supabase-config.js` avec l'URL et la clé publishable du projet. Commit + Push.

## Première activation d'un accès élève

1. Connecte-toi avec le compte parent.
2. Dans « Gestion des profils élèves », choisis « Activer accès élève + PIN ».
3. Définis puis confirme un PIN de 4 à 6 chiffres.
4. L'application affiche un code élève aléatoire de 8 caractères.
5. Transmets le code et le PIN à l'enfant de manière privée.
6. Sur un autre appareil, l'enfant ouvre le site, saisit le code élève et son PIN.
7. Sa progression se charge depuis Supabase. Elle se synchronise lorsqu'il travaille.

L'élève ne voit pas le tableau de bord parent et ne peut pas sélectionner les profils de ses frères/sœurs. Le parent garde le contrôle de l'activation, de la désactivation et du parcours.

## Désactivation et réinitialisation

- « Désactiver l'accès élève » révoque le compte Auth élève et conserve son profil et sa progression.
- « Réinitialiser son parcours » efface uniquement les exercices, chapitres et temps de travail, pas l'identifiant élève.
- Supprimer un profil enfant supprime ses données associées. Si l'accès élève était activé, son code n'est plus reconnu par le service de connexion.

## Protection contre les PIN devinés

Le service limite les essais : après 5 tentatives erronées, le code élève est bloqué pendant 15 minutes. Utiliser un PIN non évident et ne pas le partager publiquement. Pour une sécurité accrue, préférer 6 chiffres.

## Sécurité

- La clé `sb_publishable_...` peut être utilisée côté navigateur.
- La clé `service_role` reste exclusivement dans l'environnement serveur Supabase.
- La validation du PIN, son hachage et la création de session sont effectués dans la fonction Edge.
- Les règles RLS isolent les progressions des enfants.
- Les identifiants élèves sont distincts des comptes parents.
- La connexion élève est une authentification simplifiée adaptée à un usage familial/scolaire ; ne pas la considérer comme un système d'identité à assurance élevée.

## Contenu de l'archive

- `index.html` : application web.
- `supabase-config.js` : URL et clé publishable.
- `supabase-v6-migration.sql` : schéma multi-familles V6.
- `supabase-v6.1-student-access.sql` : migration accès élève.
- `supabase/functions/student-access/index.ts` : fonction Edge à déployer.
- `service-worker.js` : cache statique V6.1, sans cache des API Supabase.
- `maya-avatar.jpg` et `manifest.webmanifest`.
