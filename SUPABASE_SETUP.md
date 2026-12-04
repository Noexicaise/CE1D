# Configuration Supabase — Cap CE1D 2027 (V6.4.1)

Cette configuration correspond au fonctionnement retenu : **les parents s'inscrivent eux-mêmes sans confirmation par e-mail** ; chaque parent gère ensuite les codes et PIN des enfants depuis son espace parent.

## 1. Désactiver la confirmation par e-mail (indispensable)

Dans le Dashboard Supabase du projet :

1. Ouvrir **Authentication**.
2. Aller dans **Sign In / Providers** (le libellé peut apparaître comme « Providers » selon l'interface).
3. Ouvrir le fournisseur **Email**.
4. Désactiver l'option **Confirm email** / « Confirm email address ».
5. Enregistrer les changements.

Avec ce réglage, Supabase crée immédiatement une session après l'inscription. Le parent peut donc accéder à son espace sans recevoir ni cliquer sur un e-mail. **Aucun serveur SMTP, nom de domaine ou modèle d'e-mail personnalisé n'est nécessaire.**

> Important : cette option concerne tous les nouveaux comptes e-mail de ce projet Supabase. Comme l'application ne comporte pas de vérification d'adresse, un utilisateur peut s'inscrire avec une adresse qu'il ne contrôle pas. Utilise un mot de passe unique d'au moins 8 caractères et ne partage pas les identifiants.

Les comptes parents déjà créés restent utilisables. Désactiver la confirmation n'active pas rétroactivement les comptes qui seraient encore en attente de confirmation ; ceux-ci devront être confirmés ou recréés selon leur état dans Authentication → Users.

## 2. URL du site et redirections

Même si la confirmation par e-mail est désactivée, garde l'adresse publique correcte pour les autres flux d'authentification et les éventuelles évolutions :

1. Ouvrir **Authentication → URL Configuration**.
2. Dans **Site URL**, définir :

   `https://noexicaise.github.io/CE1D/`

3. Dans **Redirect URLs**, ajouter également :

   `https://noexicaise.github.io/CE1D/`

4. Enregistrer.

N'ajoute pas de redirection `http://localhost:3000` pour l'application publiée. N'utilise des URL locales que pour un véritable environnement de développement.

## 3. Connexion et création des comptes parents

- Chaque parent choisit son adresse e-mail et son mot de passe via **Créer un compte parent**.
- Avec « Confirm email » désactivé, la session est créée immédiatement et l'espace parent s'ouvre.
- Les connexions ultérieures se font avec la même adresse et le même mot de passe.
- Chaque compte parent ne voit et ne gère que les enfants rattachés à sa famille.

La V6.4.1 affiche un message explicite si Supabase renvoie malgré tout une inscription sans session : cela indique généralement que la confirmation par e-mail est encore activée côté Supabase.

## 4. Accès élèves (code + PIN)

Les parents gèrent les accès de leurs enfants depuis **Gestion des profils élèves** :

1. Sélectionner le profil de l'enfant.
2. Activer son accès élève et définir un PIN de 4 à 6 chiffres.
3. Communiquer à l'enfant son code élève et son PIN par un canal privé.
4. L'enfant se connecte depuis l'écran d'accueil avec ces deux éléments.

Aucune adresse e-mail n'est demandée à l'élève. Les données et la progression restent séparées par famille et par profil.

Le PIN est haché côté serveur. Ne jamais le stocker en clair ni exposer une clé `service_role` dans le navigateur.

## 5. Installation initiale Supabase (si elle n'a jamais été réalisée)

Dans le SQL Editor Supabase, exécuter dans cet ordre :

1. `supabase-v6-migration.sql`
2. `supabase-v6.1-student-access.sql`

Puis déployer la fonction Edge `student-access` depuis le dossier du projet :

```bash
supabase login
supabase link --project-ref VOTRE_PROJECT_REF
supabase functions deploy student-access --no-verify-jwt
```

Remplacer `VOTRE_PROJECT_REF` par la référence exacte du projet Supabase. L'option `--no-verify-jwt` permet à la fonction de recevoir une demande initiale de connexion élève sans session préalable ; la fonction contrôle elle-même l'authentification parentale pour les opérations protégées.

## 6. Mise à jour V6.4.0 vers V6.4.1

Aucune migration SQL et aucun redéploiement de la fonction Edge ne sont requis si la base V6/V6.1 et la fonction `student-access` sont déjà installées et opérationnelles.

1. Publier les fichiers statiques de cette archive sur GitHub Pages.
2. Conserver ton `supabase-config.js` actuel : il contient l'URL du projet et la clé publishable. Ne remplace pas ces valeurs par des exemples.
3. Désactiver **Confirm email** dans Supabase comme décrit à la section 1.
4. Recharger le site avec un rechargement forcé.
5. Tester une inscription avec une nouvelle adresse e-mail, puis vérifier que l'espace parent s'ouvre directement sans e-mail.

Ne remplace pas `supabase/functions/student-access/index.ts` et ne redéploie pas la fonction Edge pour cette mise à jour.

## 7. Sécurité

- La clé publishable Supabase peut être présente dans le navigateur ; ce n'est pas une clé secrète.
- La clé `service_role` doit rester exclusivement côté serveur.
- Vérifier que les règles RLS sont activées et correctes sur `families`, `students` et `student_progress`.
- L'accès élève est une authentification simplifiée pour un usage familial/scolaire ; il ne constitue pas un système d'identité à assurance élevée.
- Privilégier un PIN de 6 chiffres, unique et non évident.


## Assistance et mot de passe parent (V6.4.2)

Les mots de passe ne sont jamais affichés en clair dans Supabase. L’administrateur peut consulter les comptes dans Authentication → Users, mais ne peut pas retrouver le mot de passe existant. En cas de perte, contacter l’administrateur à julien.nicaise@gmail.com. Une réinitialisation automatique par e-mail nécessite un flux de récupération correctement configuré et un service d’envoi d’e-mails fiable (SMTP). Sans SMTP configuré, ne pas promettre l’envoi d’un lien de récupération. Pour un petit groupe, l’administrateur peut traiter la demande de manière contrôlée via un outil serveur utilisant l’API Admin Supabase ; ne jamais exposer la clé secret/service_role dans le navigateur ou dans GitHub.
