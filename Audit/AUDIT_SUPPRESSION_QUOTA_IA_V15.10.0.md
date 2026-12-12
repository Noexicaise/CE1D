# V15.10.0 — Suppression du quota applicatif des analyses IA

## Décision
Le plafond de 10 analyses par jour et par compte est supprimé à la demande de l’utilisateur. Les appels IA ne sont plus limités par une règle quotidienne propre à Cap-CE1D.

## Modifications
- Suppression de l’appel RPC `consume_correct_writing_quota` dans `supabase/functions/correct-writing/index.ts`.
- Suppression de la dépendance à `SUPABASE_SERVICE_ROLE_KEY` et à `CORRECT_WRITING_DAILY_LIMIT`.
- Conservation de la validation de la session parent par Supabase Auth.
- Conservation du contrôle CORS via `APP_ORIGIN`.
- Conservation de la clé `OPENAI_API_KEY` exclusivement côté serveur.
- Mise à jour du contrôle qualité, du README, du guide Supabase, du CHANGELOG et des métadonnées de version.

## Effets opérationnels
La migration SQL `20261206_correct_writing_quota.sql` n’est plus nécessaire au fonctionnement de la fonction. Si elle a déjà été exécutée dans le projet Supabase, ses objets restent inactifs ; aucune suppression SQL n’est nécessaire. Le quota n’est plus contrôlé par l’application, mais les limites et coûts du compte OpenAI continuent de s’appliquer.

## Déploiement
Après mise à jour des fichiers, redéployer la fonction Edge :

```bash
supabase functions deploy correct-writing
```

Aucun changement n’est apporté aux banques d’exercices ou aux données de progression.
