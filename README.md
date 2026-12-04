# Cap CE1D 2027 — Version 6.4.4

## Nouveautés de cette version
- Le lien de retour de l’espace parent est générique et ne mentionne plus Maya.
- À la création d’un profil élève, le parent peut cocher « Activer tout de suite l’accès élève (code + PIN) ». Il définit alors le PIN en deux saisies et reçoit le code élève à transmettre à l’enfant.
- Cette activation immédiate est facultative ; elle reste également disponible plus tard dans la gestion des profils.

# Cap CE1D 2027 — Version 6.4.4

Application web de préparation au CE1D avec comptes parents, profils élèves et progression synchronisée.

## Fonctionnalités

- Inscription autonome des parents par adresse e-mail et mot de passe, sans confirmation par e-mail (option Supabase à désactiver).
- Un compte parent par famille et plusieurs profils élèves par famille.
- Progression et temps de travail distincts pour chaque élève.
- Accès individuel élève activable par le parent avec code élève et PIN, sans adresse e-mail pour l'enfant.
- PIN haché côté serveur (PBKDF2-SHA-256 avec sel individuel), jamais stocké en clair.
- Utilisateur Supabase Auth distinct pour chaque accès élève et politiques RLS pour limiter l'accès aux données autorisées.
- Sessions Supabase persistées dans le navigateur.
- Avatar prédéfini ou photo personnalisée.
- Écran initial sans nom, photo, matière ni statistiques avant authentification.
- Gestion parentale des profils, des accès élèves et de la réinitialisation du parcours d'un enfant.

## Mise à jour V6.4.2 vers V6.4.3

Cette version simplifie le parcours des parents :

- Suppression du bandeau technique faisant référence à Supabase dans l'écran de connexion parent.
- Après inscription ou connexion parentale, ouverture directe de l'espace parent plutôt que de l'espace d'apprentissage élève.
- Lorsqu'une famille ne possède encore aucun profil élève, l'écran présente uniquement la création du premier profil. Les statistiques, rapports et paramètres avancés restent masqués.
- Après la création du premier profil, les fonctions habituelles de suivi parent deviennent disponibles.
- Le pied de page et le cache du service worker sont mis à jour en 6.4.3.

### Étapes

1. Décompresser l'archive.
2. Remplacer les fichiers du dépôt GitHub Pages par le contenu du dossier `CE1D_V6_4`.
3. **Conserver le fichier `supabase-config.js` déjà configuré** (ne pas le remplacer par un fichier vide ou un exemple).
4. Publier les changements sur GitHub Pages.
5. Faire un rechargement forcé du site.
6. Tester avec un compte parent sans profil élève : la gestion des profils doit être le seul contenu fonctionnel présenté. Créer un premier profil : le tableau de bord parent doit alors devenir accessible.

Aucune migration SQL et aucun redéploiement de la fonction Edge `student-access` ne sont nécessaires.

## Mise à jour V6.4.1 vers V6.4.2

Cette version améliore l’accompagnement des parents : message de confirmation après inscription, rappel de conserver les identifiants et lien de contact en cas de perte du mot de passe.

### Étapes

1. Remplacer les fichiers de l’application par ceux de cette archive, en conservant `supabase-config.js`.
2. Publier sur GitHub Pages.
3. Recharger le site avec un rechargement forcé ou vider le cache du navigateur si l’ancienne version reste affichée.
4. Vérifier l’affichage du lien de contact sur l’écran parent et tester une inscription avec une adresse de test.

Aucune migration SQL et aucun redéploiement de la fonction Edge `student-access` ne sont nécessaires.

## Mise à jour V6.4.0 vers V6.4.1

Cette version adapte l'inscription parentale au choix retenu : les parents créent eux-mêmes leur compte et accèdent immédiatement à l'application, sans e-mail de confirmation. Les parents continuent à gérer les accès élèves depuis leur espace.

### Étapes

1. Décompresser l'archive.
2. Publier le contenu du dossier `CE1D_V6_4` à la racine du dépôt GitHub Pages.
3. **Conserver le `supabase-config.js` actuel** afin de garder l'URL de ton projet et sa clé publishable.
4. Dans Supabase → Authentication → Sign In / Providers → Email, désactiver **Confirm email**, puis enregistrer.
5. Recharger le site publié avec un rechargement forcé.
6. Tester la création d'un compte parent avec une nouvelle adresse e-mail : l'espace parent doit s'ouvrir immédiatement, sans e-mail.

Aucune migration SQL et aucun redéploiement de la fonction Edge `student-access` ne sont nécessaires depuis une installation V6/V6.1 déjà opérationnelle.

## Installation initiale Supabase

Si la configuration de la base n'a jamais été réalisée :

1. Exécuter `supabase-v6-migration.sql` dans le SQL Editor.
2. Exécuter ensuite `supabase-v6.1-student-access.sql`.
3. Déployer la fonction Edge depuis le dossier du projet :

```bash
supabase login
supabase link --project-ref VOTRE_PROJECT_REF
supabase functions deploy student-access --no-verify-jwt
```

Ne jamais placer une clé `service_role` ou une clé secrète dans les fichiers du site ou sur GitHub.

## Fichiers principaux

- `index.html` : application web.
- `README.md` : présentation et procédure de mise à jour.
- `CHANGELOG.md` : historique des versions connues.
- `SUPABASE_SETUP.md` : configuration Supabase.
- `supabase-config.js` : URL Supabase et clé publishable.
- `supabase-v6-migration.sql` : migration multi-familles V6.
- `supabase-v6.1-student-access.sql` : migration de l'accès élève.
- `supabase/functions/student-access/index.ts` : fonction Edge d'accès élève.
- `service-worker.js` : cache de l'application.

## Sécurité et limites

La désactivation de la confirmation permet une inscription sans SMTP, mais Supabase ne vérifie alors pas que le parent contrôle l'adresse e-mail saisie. Les familles doivent utiliser des mots de passe uniques et ne pas les partager. La clé `service_role` reste strictement côté serveur. L'accès élève par code et PIN est conçu pour un usage familial/scolaire et ne remplace pas une authentification forte.
