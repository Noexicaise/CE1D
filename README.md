# Cap CE1D 2027 — Version 6.4.0

Application web de préparation au CE1D, avec espaces séparés pour les parents et les élèves.

## Fonctionnalités présentes

- Un compte parent Supabase Auth par famille.
- Plusieurs profils élèves rattachés à une famille.
- Progression et temps de travail distincts pour chaque élève.
- Accès individuel élève activable par le parent, avec code élève et PIN.
- PIN haché côté serveur (PBKDF2-SHA-256 avec sel individuel), jamais stocké en clair.
- Utilisateur Supabase Auth distinct pour chaque accès élève.
- Politiques RLS prévues pour limiter l'accès de l'élève à son profil et à sa progression.
- Sessions Supabase persistées dans le navigateur.
- Avatar prédéfini ou photo personnalisée.
- Écran initial sans nom, photo, matière ni statistiques avant authentification.
- Redirection explicite vers l'adresse publique de l'application lors de la confirmation d'un compte parent.
- Message utilisateur en cas de lien de confirmation expiré ou invalide.
- Réinitialisation du parcours avec le nom de l'élève ciblé et un avertissement détaillé.

## Mise à jour vers la V6.4.0

Cette version améliore le parcours de création du compte parent et clarifie la gestion des profils.

**Aucune migration SQL et aucun redéploiement de la fonction Edge `student-access` ne sont nécessaires** pour passer de la V6.3.2 à la V6.4.0, si la base V6/V6.1 et la fonction sont déjà installées et opérationnelles.

### Étapes à effectuer

1. Décompresser l'archive.
2. Remplacer les fichiers statiques du dépôt GitHub par ceux du dossier `CE1D-main` (ou copier le contenu du dossier à la racine du dépôt).
3. Conserver ton fichier `supabase-config.js` actuel : il contient l'URL de ton projet et sa clé publishable. Ne pas remplacer ces valeurs par des exemples.
4. Dans Supabase, vérifier les réglages de redirection décrits dans `SUPABASE_SETUP.md`.
5. Commit et push vers GitHub Pages.
6. Attendre la fin du déploiement, puis recharger le site avec un rechargement forcé.

**Ne remplace pas** `supabase/functions/student-access/index.ts` et ne redéploie pas la fonction Edge pour cette mise à jour.

## Configuration Supabase

Suivre `SUPABASE_SETUP.md`, en particulier la section « Confirmation de l'adresse e-mail parent ». Les réglages de redirection se font dans le Dashboard Supabase et ne peuvent pas être modifiés par le seul déploiement GitHub Pages.

## Installation initiale Supabase (si elle n'a jamais été faite)

1. Dans Supabase → SQL Editor, exécuter `supabase-v6-migration.sql`.
2. Ensuite, exécuter `supabase-v6.1-student-access.sql`.
3. Déployer la fonction Edge `student-access` depuis le dossier du projet :

```bash
supabase login
supabase link --project-ref VOTRE_PROJECT_REF
supabase functions deploy student-access --no-verify-jwt
```

Remplacer `VOTRE_PROJECT_REF` par la référence exacte du projet Supabase. L'option `--no-verify-jwt` permet à la fonction de recevoir une demande initiale de connexion élève sans session préalable ; la fonction contrôle elle-même l'authentification parentale pour les opérations protégées.

Ne jamais placer une clé `service_role` ou une clé secrète dans les fichiers du site ou dans GitHub.

## Activer un accès élève

1. Le parent se connecte à l'espace parent.
2. Dans « Gestion des profils élèves », choisir le profil concerné.
3. Cliquer sur « Activer accès élève + PIN » et définir un PIN de 4 à 6 chiffres.
4. Transmettre le code élève et le PIN à l'enfant par un canal privé.
5. L'enfant saisit ces identifiants sur l'écran d'accueil.

## Réinitialiser un parcours

Dans l'espace parent, le bouton indique désormais le prénom du profil sélectionné. La confirmation précise les données supprimées : résultats, chapitres validés et temps de travail. Le profil, la photo et le code d'accès élève sont conservés.

## Sécurité

- La clé publishable Supabase peut être présente dans le navigateur ; elle n'est pas une clé secrète.
- La clé `service_role` doit rester exclusivement côté serveur.
- Les règles RLS doivent être activées et vérifiées sur les tables concernées.
- Le PIN est haché et vérifié dans la fonction Edge.
- L'accès élève est une authentification simplifiée pour un usage familial/scolaire ; il ne constitue pas un système d'identité à assurance élevée.
- Privilégier un PIN de 6 chiffres, unique et non évident.

## Fichiers principaux

- `index.html` : application web.
- `README.md` : présentation et procédure de mise à jour.
- `CHANGELOG.md` : historique des versions connues.
- `SUPABASE_SETUP.md` : configuration Supabase et redirections e-mail.
- `supabase-config.js` : URL Supabase et clé publishable.
- `supabase-v6-migration.sql` : migration multi-familles V6.
- `supabase-v6.1-student-access.sql` : migration de l'accès élève.
- `supabase/functions/student-access/index.ts` : fonction Edge d'accès élève.
- `service-worker.js` : cache de l'application.
