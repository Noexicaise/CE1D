# Audit des accès parent/élève et de la sécurité — V15.72.0

## Éléments vérifiés dans le dépôt
- Authentification parent par Supabase Auth ; le profil familial est recherché via `families.owner_user_id = auth.uid()`.
- Authentification élève par code et PIN via Edge Function `student-access`, puis session Supabase dédiée liée à `students.auth_user_id`.
- Les actions parentales `set_pin` et `disable` vérifient le JWT avec `auth.getUser()` puis confirment l'appartenance du profil à la famille du parent avant d'utiliser la clé service_role.
- Les accès de lecture/écriture des profils et progressions passent par le client Supabase avec la clé publishable et dépendent donc des politiques RLS.
- Le code navigateur ne contient pas la clé service_role. Elle est lue uniquement dans l'environnement de la fonction Edge.
- Le guide rappelle que l'accès élève par code/PIN est destiné à un contexte familial/scolaire et n'est pas une authentification à assurance élevée.

## Corrections V15.72.0
- Origine CORS de `student-access` limitée à `APP_ORIGIN` ; valeur par défaut alignée sur l'origine GitHub Pages documentée (`https://noexicaise.github.io`). Une origine étrangère est rejetée.
- En-têtes `Vary: Origin` et `Cache-Control: no-store`.
- Les erreurs de lecture du compteur de tentatives, d'écriture du verrouillage, de suppression du compteur et de lecture du profil élève font maintenant échouer la connexion de manière fermée (`503`) au lieu de poursuivre comme si la lecture avait réussi.
- Les erreurs internes restent génériques côté client ; les détails opérationnels sont consignés côté fonction sans exposer de secrets.

## Points non vérifiables avec les fichiers disponibles
Les migrations SQL initiales V6/V6.1 et les scripts SQL sociaux V8.0/V8.1 cités dans `SUPABASE_SETUP.md` ne sont pas présents dans le dossier de travail. Il est donc impossible de confirmer ici :
- l'activation effective de RLS sur toutes les tables ;
- les politiques exactes SELECT/INSERT/UPDATE/DELETE ;
- les fonctions `SECURITY DEFINER`, leurs `search_path` et leurs contrôles d'appartenance ;
- les privilèges accordés à `anon`, `authenticated` et `service_role` ;
- la structure et les contraintes uniques de `student_login_attempts`.

Aucune conclusion « RLS conforme » ne peut être tirée sans ces scripts ou un accès au projet Supabase.

## Risques résiduels à traiter avant diffusion large
1. Le verrouillage des PIN est enregistré par `login_code`, mais la séquence lecture/incrémentation/upsert n'est pas atomique. Des tentatives concurrentes peuvent se télescoper. Un RPC SQL transactionnel ou une limitation au niveau d'une passerelle est recommandé.
2. La limite est par code élève, pas par adresse IP ou empreinte de client ; une défense complémentaire anti-abus au niveau edge/gateway reste recommandée.
3. Le PIN minimum de quatre chiffres est faible pris isolément ; le code aléatoire, PBKDF2-SHA-256 (310 000 itérations), la limitation des tentatives et la session Supabase compensent partiellement, sans constituer une authentification forte.
4. Le parent est authentifié par mot de passe ; le guide historique recommande de désactiver la confirmation d'e-mail pour simplifier l'inscription. Cela signifie que l'adresse saisie n'est pas vérifiée. Pour une diffusion plus large, réactiver la confirmation et prévoir une récupération de compte fiable.
5. Le CORS restreint les navigateurs ordinaires mais ne remplace jamais l'authentification ni les contrôles RLS : un client non navigateur peut appeler l'endpoint.
6. Les profils et historiques contiennent des données de mineurs. Le principe de minimisation, la durée de conservation, l'information des responsables légaux et les modalités d'effacement doivent être validés avant un usage institutionnel.

## Configuration
Définir le secret Supabase `APP_ORIGIN` sur l'origine exacte du site (sans chemin) :
`https://noexicaise.github.io`
Puis redéployer :
`supabase functions deploy student-access --no-verify-jwt`

Le secret est facultatif techniquement car la fonction a cette origine par défaut, mais le définir explicitement évite toute ambiguïté d'environnement.

## Tests et limites
- Audit statique et tests synthétiques du code ; aucune tentative d'authentification réelle.
- Aucun test de politique RLS, aucune connexion à Supabase, aucune requête SQL exécutée.
- Aucune clé secrète ou donnée d'élève consultée.
- Aucun appel OpenAI ou Supabase effectué ; aucun crédit API consommé.

## Conclusion
Le contrôle d'appartenance parent dans l'Edge Function est explicite et les opérations sensibles ne se reposent pas uniquement sur l'interface. La gestion des erreurs de verrouillage est durcie et l'origine navigateur est restreinte. Toutefois, l'état réel des politiques RLS demeure inconnu tant que les migrations SQL et le projet Supabase ne sont pas audités.
