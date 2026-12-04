# Configuration Supabase — Cap CE1D 2027 (V6.4.0)

Ce guide décrit les réglages Supabase nécessaires à l'application Cap CE1D 2027.

## 1. URL du site et redirections

Dans le Dashboard Supabase :

1. Ouvrir **Authentication → URL Configuration**.
2. Dans **Site URL**, définir l'adresse canonique de l'application :

   `https://noexicaise.github.io/CE1D/`

3. Dans **Redirect URLs**, ajouter également :

   `https://noexicaise.github.io/CE1D/`

4. Enregistrer.

L'application transmet désormais explicitement cette URL comme `emailRedirectTo` lors de la création d'un compte parent. La confirmation ne doit donc pas renvoyer vers `http://localhost:3000`.

Si tu utilises un domaine personnalisé ou un environnement de test, ajouter chaque URL réellement utilisée à la liste des redirections autorisées. Ne pas ajouter de joker large inutilement.

## 2. Personnaliser l'e-mail de confirmation

Dans **Authentication → Email Templates → Confirm signup** :

- Objet recommandé : `Confirme ton adresse e-mail – Cap CE1D 2027`
- Remplacer le contenu anglais par un message en français.
- Conserver impérativement le lien de confirmation Supabase `{{ .ConfirmationURL }}`.

Exemple de contenu HTML simple :

```html
<h2>Bienvenue sur Cap CE1D 2027 !</h2>
<p>Ton compte parent a bien été créé.</p>
<p>Pour activer ton espace parent et gérer les profils des élèves de ta famille, confirme ton adresse e-mail en cliquant sur le bouton ci-dessous.</p>
<p><a href="{{ .ConfirmationURL }}">Confirmer mon adresse e-mail</a></p>
<p>Après confirmation, tu seras redirigé vers Cap CE1D 2027 pour te connecter.</p>
<p>Si tu n'es pas à l'origine de cette inscription, tu peux ignorer cet e-mail.</p>
<p>À bientôt,<br>L'équipe Cap CE1D 2027</p>
```

Ne remplace pas `{{ .ConfirmationURL }}` par une URL écrite en dur : Supabase génère un lien unique et temporaire.

## 3. À propos des liens expirés ou déjà utilisés

Un lien de confirmation est temporaire et ne doit être utilisé qu'une fois. Si un outil de sécurité de messagerie ou un aperçu automatique ouvre le lien avant toi, il peut être consommé. En cas d'erreur `otp_expired`, demander un nouvel e-mail de confirmation et ouvrir le nouveau lien rapidement.

Si le problème se reproduit :
- vérifier que l'adresse publique est bien autorisée dans **Redirect URLs** ;
- vérifier le modèle `Confirm signup` et la présence de `{{ .ConfirmationURL }}` ;
- tester avec un nouvel e-mail de confirmation, sans réutiliser l'ancien lien ;
- vérifier si le système de messagerie ouvre automatiquement les liens pour les analyser.

La V6.4 affiche maintenant un message compréhensible lorsque Supabase renvoie une erreur de lien expiré ou invalide. Cela ne permet toutefois pas de réactiver un lien déjà consommé.

## 4. Authentification parent

L'application utilise Supabase Auth avec :
- création de compte par e-mail et mot de passe ;
- confirmation de l'adresse e-mail ;
- connexion par mot de passe ;
- session persistante dans le navigateur.

Les sessions peuvent être perdues si l'utilisateur efface les données du site, utilise une navigation privée ou si le navigateur bloque le stockage local.

## 5. Accès élève

L'accès élève est géré par la fonction Edge `student-access`. Le parent active un accès individuel depuis la gestion des profils et communique le code et le PIN à l'élève.

Le PIN est haché côté serveur. Ne jamais le stocker en clair ni exposer une clé `service_role` dans le navigateur.

## 6. Mise à jour V6.3.2 vers V6.4.0

Aucune migration SQL supplémentaire et aucun redéploiement de la fonction Edge ne sont requis pour cette version si la configuration V6/V6.1 est déjà opérationnelle.

Il suffit de publier les fichiers statiques sur GitHub Pages et de vérifier les réglages des sections 1 et 2 de ce guide.

## 7. Installation initiale (uniquement si elle n'a jamais été réalisée)

1. Exécuter `supabase-v6-migration.sql` dans le SQL Editor.
2. Exécuter ensuite `supabase-v6.1-student-access.sql`.
3. Déployer la fonction Edge `student-access` :

```bash
supabase login
supabase link --project-ref VOTRE_PROJECT_REF
supabase functions deploy student-access --no-verify-jwt
```

Remplacer `VOTRE_PROJECT_REF` par la référence exacte du projet Supabase.

Ne pas redéployer la fonction pour une simple mise à jour de `index.html`, du README ou du service worker.

## 8. Clés et sécurité

Le fichier `supabase-config.js` contient l'URL du projet et la clé publishable. C'est prévu pour le navigateur. Une clé `service_role` ou une clé secrète ne doit jamais être publiée dans GitHub Pages.

Vérifier régulièrement les règles RLS des tables `families`, `students` et `student_progress`.
