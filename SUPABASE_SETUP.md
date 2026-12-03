# Cap CE1D 2027 – Version 3 : statistiques et synchronisation sécurisée

## Nouveautés
- Statistiques visibles pour Maya par matière : moyenne, dernier score, meilleur score, chapitres travaillés et temps estimé.
- Tableau parent enrichi : tentatives, moyenne, temps global, jours actifs, résultats par matière, temps par matière, historique.
- Synchronisation multi-appareils via Supabase Auth + PostgreSQL.
- Connexion parent par e-mail/mot de passe et nouvelle vérification lors de l'ouverture de l'espace parent.
- RLS (Row Level Security) : un compte ne peut lire/écrire que sa propre ligne.
- Mode local conservé si Supabase n'est pas encore configuré.
- Conservation des clés de stockage locales de la V2 pour ne pas repartir de zéro.

## A. Créer le backend Supabase
1. Crée un projet sur https://supabase.com/ avec un compte parent.
2. Dans Authentication > Users, crée un utilisateur parent avec une adresse e-mail et un mot de passe fort. Désactive l'inscription publique si tu n'en as pas besoin.
3. Dans SQL Editor, exécute tout le contenu de `supabase-setup.sql`.
4. Dans Project Settings > API, copie la Project URL et la clé `anon` / `publishable`.
5. Ouvre `supabase-config.js` et remplace :
   - `VOTRE_SUPABASE_PROJECT_URL`
   - `VOTRE_SUPABASE_ANON_OU_PUBLISHABLE_KEY`
6. Ne mets JAMAIS la clé `service_role` dans l'application, GitHub ou le navigateur.

## B. Publier sur GitHub Pages
Remplace les fichiers du dépôt existant par ceux de cette archive :
- `index.html`
- `manifest.webmanifest`
- `service-worker.js`
- `maya-avatar.jpg`
- `supabase-config.js`
Tu peux aussi ajouter `supabase-setup.sql` et `README.md` pour documentation. Commit les changements.

Le fichier `supabase-config.js` est une configuration cliente : la clé anon/publishable est conçue pour être utilisée côté navigateur. La sécurité réelle dépend des politiques RLS du SQL. Ne partage jamais la clé service_role.

## C. Première connexion et synchronisation
1. Sur l'iPad de Maya, ouvre l'application publiée.
2. Clique sur « Espace parent ».
3. Saisis l'e-mail et le mot de passe du compte parent, puis clique « Se connecter et synchroniser ».
4. Les données locales et celles du cloud sont fusionnées. La session Supabase reste enregistrée dans ce navigateur pour synchroniser les prochaines activités.
5. Sur ton ordinateur, ouvre la même application et connecte-toi avec le même compte parent.
6. Les progrès sont fusionnés à la connexion et les nouvelles activités sont envoyées automatiquement.

Pour ouvrir le tableau parent, renseigne l'e-mail et le mot de passe dans le formulaire et clique sur « Se connecter et synchroniser ». Il faut refaire cette vérification à chaque ouverture de l'espace parent. Sur l'iPad, la session reste connectée pour que les activités de Maya puissent être synchronisées.

## D. Statistiques et temps
Le temps est une estimation de la durée pendant laquelle l'application est ouverte au premier plan. Le temps par matière est attribué à la matière sélectionnée pendant la session. Ce n'est pas une mesure de l'attention réelle.

## E. Confidentialité et limites
- Utilise un mot de passe parent unique et fort.
- Ne publie pas l'avatar identifiable de Maya dans un dépôt public. Mets le dépôt GitHub en privé ou remplace l'image.
- Les données sont stockées dans le projet Supabase. Protège l'accès au compte parent et active la MFA si disponible.
- La synchronisation est une fusion de snapshots JSON. Pour un usage familial normal, connecte les appareils régulièrement. En cas d'utilisation simultanée intensive sur plusieurs appareils, une architecture avec une ligne par tentative et par séance serait plus robuste.
- Le code source reste accessible dans GitHub Pages ; la sécurité des données repose sur l'authentification et les politiques RLS, pas sur le fait de cacher le code.

## F. Conservation de l'ancienne progression
Les clés locales V1/V2 sont conservées :
- `cap-ce1d-2027-progress-v1`
- `cap-ce1d-2027-usage-v1`
Les progrès enregistrés sur le même navigateur et la même origine sont repris. Fais quand même un export JSON depuis la V2 avant la mise à jour par précaution.


## Version 5.0.0 – évolutions
- Objectif hebdomadaire de 90 minutes et badges de motivation.
- Entraînement adaptatif qui priorise les chapitres fragiles ou non encore travaillés.
- Export PDF des fiches de théorie par chapitre, par matière ou pour l'ensemble du programme (via Imprimer > Enregistrer au format PDF).
- Rapport parent complet ou hebdomadaire exportable en PDF.
- Profils multiples d'élèves rattachés au même compte parent Supabase. Les profils et leurs données sont conservés dans le JSONB `progress` de la ligne `ce1d_progress`; aucune migration SQL supplémentaire n'est nécessaire.
- Les profils sont des espaces de travail séparés sous un même compte parent, et non des comptes élèves avec authentification indépendante. Le sélecteur n'est pas une barrière de confidentialité. Pour un établissement ou une vraie plateforme multi-tenant, prévoir ultérieurement une table `students`, une table de liaison parent/élève et des comptes Auth distincts avec RLS dédiée.

### Mise à jour
Remplacer les fichiers de l'archive dans le dépôt GitHub existant, puis Commit et Push. Conserver `supabase-config.js`. Le service worker a une nouvelle version pour forcer le renouvellement du cache.
