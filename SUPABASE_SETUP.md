# Configuration Supabase — Cap CE1D 2027 (V15.3.0)

La configuration Supabase actuelle est décrite dans la section V15.3.0 ci-dessous. Les notes historiques de migration des versions précédentes sont conservées dans ce document.

## Configuration actuelle — V15.3.0 (OpenAI)

La fonction Edge `correct-writing` utilise l'API OpenAI Responses. Le modèle par défaut est `gpt-6-luna`, conformément au modèle retenu pour ce projet. Les secrets Supabase facultatifs/nécessaires sont :

- `OPENAI_API_KEY` : clé API obligatoire, conservée côté serveur.
- `OPENAI_MODEL` : facultatif ; modèle à utiliser. Par défaut : `gpt-6-luna`.
- `OPENAI_REASONING_EFFORT` : facultatif ; `low`, `medium`, `high`, `xhigh`, `max` ou `none`. Par défaut : `medium`.

Dans le Dashboard Supabase, ouvrir **Project Settings → Edge Functions → Secrets** et configurer ces valeurs. Ne jamais placer la clé OpenAI dans `index.html`, `supabase-config.js` ou un autre fichier public.

Après modification du code Edge, redéployer la fonction :

```bash
supabase functions deploy correct-writing
```

La fonction conserve la validation de la session parent, la sortie structurée `json_schema` et `store: false`. Pour GPT-6, le code utilise `reasoning.effort` et n'envoie pas `temperature`. Pour un autre modèle configuré, le réglage de température historique est conservé.

La V15.3.0 ne nécessite aucune migration SQL ni réinitialisation des données de progression. Le secret `GEMINI_API_KEY` de l'ancienne intégration peut être supprimé si la migration OpenAI a été testée et validée.

---

## 1. Inscription parentale sans confirmation par e-mail

Dans le Dashboard Supabase :

1. Ouvrir **Authentication**.
2. Aller dans **Sign In / Providers**.
3. Dans le fournisseur **Email**, désactiver **Confirm email**.
4. Enregistrer.

Avec ce réglage, les parents peuvent créer leur compte et ouvrir immédiatement leur espace sans SMTP ni e-mail de confirmation. En contrepartie, Supabase ne vérifie pas que l'adresse saisie appartient au parent. Conseiller un mot de passe unique et robuste.

## 2. URL du site

Dans **Authentication → URL Configuration** :

- Site URL : `https://noexicaise.github.io/CE1D/`
- Redirect URLs : `https://noexicaise.github.io/CE1D/`

Ne pas utiliser `http://localhost:3000` pour l'application publiée.

## 3. Accès élèves

Le parent crée les profils et peut activer immédiatement ou ultérieurement un accès élève par code et PIN. L'enfant n'a pas besoin d'adresse e-mail. Le PIN est haché côté serveur ; ne jamais le stocker en clair.

## 4. Mise à jour depuis la V6.4.4 vers la V7.0.0

**Aucune opération Supabase n'est requise pour cette mise à jour.**

- Ne pas exécuter à nouveau les migrations SQL.
- Ne pas supprimer ou recréer les tables.
- Ne pas remplacer `supabase-config.js` : conserver l'URL du projet et la clé publishable existantes.
- Ne pas remplacer `supabase/functions/student-access/index.ts`.
- Ne pas redéployer la fonction Edge `student-access`.

La V7.0.0 conserve les mêmes clés de progression et identifiants de chapitres pour assurer la continuité des données.

## 5. Installation initiale uniquement

Si Supabase n'a jamais été configuré pour ce projet, et seulement dans ce cas, exécuter dans le SQL Editor :

1. `supabase-v6-migration.sql`
2. `supabase-v6.1-student-access.sql`

Puis déployer la fonction Edge depuis le dossier du projet :

```bash
supabase login
supabase link --project-ref VOTRE_PROJECT_REF
supabase functions deploy student-access --no-verify-jwt
```

Remplacer `VOTRE_PROJECT_REF` par la référence exacte du projet Supabase. L'option `--no-verify-jwt` permet à la fonction de recevoir une demande initiale de connexion élève sans session préalable ; la fonction contrôle elle-même les opérations parentales protégées.

## 6. Sécurité

- La clé publishable peut être présente dans le navigateur ; ce n'est pas une clé secrète.
- La clé `service_role` ou toute clé secrète doit rester exclusivement côté serveur.
- Vérifier que RLS est activé et que les politiques des tables `families`, `students` et `student_progress` sont en place.
- L'accès élève par code et PIN est conçu pour un usage familial/scolaire et ne constitue pas une authentification à assurance élevée.

## 7. Mot de passe parent oublié

Supabase ne permet pas de retrouver un mot de passe existant en clair. L'application V7.0.0 n'ajoute pas de flux automatique de récupération. Pour un petit groupe d'utilisateurs, contacter l'administrateur à `julien.nicaise@gmail.com`. Ne jamais demander aux parents de communiquer leur ancien mot de passe.


## V7.3.0 — Compatibilité

Aucune nouvelle table ni colonne Supabase n’est requise pour le moteur adaptatif. Les détails des réponses et les indicateurs de compétences sont stockés dans le champ JSON de progression déjà utilisé par l’application. Ne remplace pas `supabase-config.js` et ne redéploie pas la fonction Edge `student-access` pour cette mise à jour.


## V7.3.0 – Données de progression
Aucune migration supplémentaire n'est requise. Les informations de compétences et les réponses détaillées sont conservées dans l'objet `progress` déjà synchronisé pour chaque profil élève. Les anciens historiques restent lisibles ; les détails par compétence apparaissent à mesure que l'élève réalise de nouveaux entraînements.


## Mise à niveau V8.0 — groupes privés et défis

Après avoir déployé les fichiers V8.0 sur GitHub Pages :

1. Ouvre le tableau de bord Supabase du projet.
2. Va dans **SQL Editor** puis crée une nouvelle requête.
3. Copie le contenu du fichier `supabase-v8.0-social.sql` et exécute-le une seule fois.
4. Vérifie que l'exécution se termine sans erreur.
5. Recharge Cap CE1D 2027. Si l'ancienne version reste affichée, vide le cache du navigateur ou recharge complètement la page.

Le script V8.0 s'ajoute aux migrations V6 et V6.1 déjà appliquées. Il ne remplace ni ne supprime les tables de progression existantes.

### Validation parentale facultative
Par défaut, `require_parent_approval` vaut `false` : un élève connecté peut rejoindre un groupe avec son code d'invitation sans attendre une validation.
Dans l'espace parent, le réglage **Demander mon approbation avant qu’un élève rejoigne un groupe** permet d'activer cette étape pour le profil sélectionné. Les demandes en attente apparaissent alors dans l'espace parent.

Le parent peut aussi désactiver toutes les fonctions sociales pour un profil. Les groupes restent privés et les accès sont contrôlés par les politiques RLS et les fonctions SQL. V8.0 ne comprend pas encore de messagerie.


## Mise à niveau V8.0.1

Cette version ne nécessite aucune nouvelle migration SQL. Elle conserve les tables, fonctions, politiques RLS et paramètres sociaux installés en V8.0. Remplace les fichiers de l'application par ceux de l'archive V8.0.1, en conservant ton `supabase-config.js` actuel.


## Mise à niveau V8.0.2

Aucune migration SQL n'est nécessaire. Cette version ne modifie ni les tables, ni les fonctions RPC, ni les politiques RLS. Conserve le `supabase-config.js` actuel lors du remplacement des fichiers de l'application.


## Mise à niveau V8.0.3

Aucune migration SQL n'est nécessaire. La progression est calculée à partir des réponses déjà stockées dans `student_progress.progress`. Conserve le `supabase-config.js` actuel.


## Migration V8.1 — Communication et modération
1. Ouvre Supabase > SQL Editor.
2. Exécute le fichier `supabase-v8.1-communication.sql` après la migration V8.0 sociale.
3. Vérifie que le résultat indique `Success`.
4. Déploie ensuite les fichiers de l'application.
Cette migration ajoute les tables de messages, réactions, blocages, signalements et journal de modération, les politiques RLS et les fonctions RPC contrôlées. Elle ajoute aussi le réglage `messaging_enabled` aux préférences sociales. Elle ne modifie pas les données de progression. Conserve le `supabase-config.js` actuel.


## Mise à jour V8.1.1
Exécuter à nouveau `supabase-v8.1-communication.sql` dans SQL Editor. Cette réexécution ajoute la fonction sécurisée de lecture des noms des membres actifs du groupe et corrige la politique de lecture des messages. Elle ne supprime pas les groupes, les défis, les comptes ni la progression.


## Mise à jour V8.2.0

Aucune nouvelle migration SQL n’est requise pour V8.2.0. La réinitialisation du PIN réutilise l’Edge Function `student-access` déjà déployée et l’action `set_pin`. Le tableau de bord parent actualise désormais ses données depuis le profil actif lors d’un changement d’enfant. Conserve impérativement ton fichier `supabase-config.js` existant et la fonction Edge `student-access` déjà déployée.


## Activation facultative de la correction IA des productions françaises et néerlandaises (V15.3.0)

La correction IA utilise la fonction Edge `correct-writing` et l’API OpenAI (Responses API avec sortie structurée JSON). Supabase authentifie la session parent et relaie l’appel côté serveur ; la clé OpenAI ne doit jamais être exposée dans le navigateur. Aucune migration SQL n’est nécessaire.

1. Crée une clé API depuis la plateforme OpenAI : [API keys](https://platform.openai.com/api-keys). L’accès à l’API est facturé séparément d’un abonnement ChatGPT.
2. Dans Supabase → Edge Function Secrets, ajoute `OPENAI_API_KEY`. Ne place jamais cette clé dans `supabase-config.js`, dans le HTML ou dans le code du navigateur. En CLI :

```bash
supabase secrets set OPENAI_API_KEY="ta-cle-openai"
```

3. Déploie la fonction Edge mise à jour :

```bash
supabase functions deploy correct-writing
```

4. Le modèle par défaut est `gpt-6-luna`, le modèle retenu pour le projet. Tu peux le remplacer par un autre modèle compatible avec l’API Responses et les Structured Outputs en définissant `OPENAI_MODEL` :

```bash
supabase secrets set OPENAI_MODEL="gpt-6-luna"
```

5. Facultatif : définis le niveau de raisonnement GPT-6 (`low`, `medium`, `high`, `xhigh`, `max` ou `none`). Le défaut est `medium` :

```bash
supabase secrets set OPENAI_REASONING_EFFORT="medium"
```

6. Facultatif : limite les appels du navigateur à ton domaine en définissant `APP_ORIGIN` avec l’origine exacte de l’application :

```bash
supabase secrets set APP_ORIGIN="https://ton-domaine.example"
```

7. Connecte-toi avec un compte parent dans l’application, puis teste une production fictive en français, une en néerlandais et une réponse avec grille d’auto-correction. Pour GPT-6, la requête utilise `reasoning.effort` et n'envoie pas le paramètre `temperature`. Pour les autres modèles configurés, le réglage de température historique reste utilisé. La fonction vérifie la session Supabase et refuse les appels non authentifiés.

**Information de confidentialité :** selon la documentation OpenAI, les données envoyées à l’API ne sont pas utilisées par défaut pour entraîner ou améliorer les modèles. Des journaux de contrôle des abus peuvent néanmoins contenir certains contenus et sont conservés jusqu’à 30 jours dans le cadre standard, sauf exceptions légales ou de sécurité. Ces garanties peuvent dépendre des paramètres et accords du compte API. L’application demande une confirmation avant chaque envoi. N’indique aucun nom, établissement, adresse, identifiant ni autre donnée personnelle ou sensible. Pour des productions réelles d’élèves mineurs, l’utilisation doit être validée par le responsable légal et conforme aux règles de l’établissement. Consulte les [règles de traitement des données de l’API OpenAI](https://developers.openai.com/api/docs/guides/your-data).

Pour le néerlandais, le texte est évalué au niveau A2- et le retour est rédigé en français. Le score proposé est indicatif, peut comporter des erreurs et ne remplace pas l’évaluation humaine. L’application conserve la grille d’auto-évaluation si l’IA est indisponible.

L’ancien secret `GEMINI_API_KEY` n’est plus utilisé par cette version ; après avoir validé le fonctionnement d’OpenAI, tu peux le supprimer des secrets Supabase. Aucun changement de schéma Supabase, aucune migration SQL et aucune suppression de progression.


### Diagnostic des erreurs IA (V10.19.1)

Après mise à jour de l’application, redéploie la fonction pour activer les messages de diagnostic :

```bash
supabase functions deploy correct-writing
```

En cas d’échec, l’application affichera désormais le message serveur (par exemple secret `OPENAI_API_KEY` manquant, session invalide, limite d’utilisation OpenAI atteinte ou clé OpenAI refusée avec son statut HTTP). Les détails sont également visibles dans les journaux de la fonction Edge. Le texte de l’élève et la clé API ne sont pas écrits dans les journaux.


## V15.10.0 — Configuration actuelle de `correct-writing`

La fonction Edge n’applique plus de quota journalier applicatif. Elle ne requiert plus `SUPABASE_SERVICE_ROLE_KEY`, `CORRECT_WRITING_DAILY_LIMIT` ni la migration SQL de quota. L’authentification parent Supabase, le contrôle d’origine `APP_ORIGIN` et la clé `OPENAI_API_KEY` côté serveur restent obligatoires.

Secrets à vérifier : `APP_ORIGIN`, `OPENAI_API_KEY`, ainsi que les secrets Supabase standards `SUPABASE_URL` et `SUPABASE_ANON_KEY` (fournis automatiquement dans l’environnement Edge).

Redéploiement :
```bash
supabase functions deploy correct-writing
```

Les limites d’utilisation et la facturation sont désormais celles du compte OpenAI. La migration `supabase/migrations/20261206_correct_writing_quota.sql` est conservée dans le dépôt uniquement pour l’historique des versions antérieures ; elle n’est plus nécessaire. Si elle a déjà été exécutée, les objets SQL créés ne sont plus appelés.


## V15.11.0 — Générateur d’examen blanc de mathématiques

Cette version modifie uniquement la sélection et la présentation des questions de l’examen blanc long de mathématiques dans l’application. Aucun changement de schéma Supabase ni redéploiement de fonction Edge n’est requis pour cette évolution. Les changements IA de la V15.10.0 restent ceux à déployer séparément si cela n’a pas encore été fait.

## V15.72.0 — Origine autorisée de l'accès élève

La fonction `student-access` limite désormais les requêtes navigateur à l'origine de l'application. Définis explicitement le secret Supabase :

```bash
supabase secrets set APP_ORIGIN="https://noexicaise.github.io"
supabase functions deploy student-access --no-verify-jwt
```

Indique uniquement l'origine (schéma + hôte), sans `/CE1D/` ni barre oblique finale. La valeur par défaut du code correspond à l'origine GitHub Pages documentée. Le contrôle CORS n'est pas un substitut à l'authentification ou aux politiques RLS.

