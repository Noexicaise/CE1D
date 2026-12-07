-- Cap-CE1D 2027 — Diagnostic RLS en lecture seule
-- V15.73.0 — À exécuter dans Supabase SQL Editor.
-- Ce script ne crée, ne modifie et ne supprime aucun objet.

-- 1) Tables publiques : activation RLS et FORCE RLS
select
  n.nspname as schema_name,
  c.relname as table_name,
  c.relrowsecurity as rls_enabled,
  c.relforcerowsecurity as rls_forced,
  case
    when c.relrowsecurity then 'RLS activé'
    else 'ATTENTION : RLS désactivé'
  end as diagnostic
from pg_class c
join pg_namespace n on n.oid = c.relnamespace
where n.nspname = 'public'
  and c.relkind in ('r','p')
order by c.relname;

-- 2) Politiques RLS : commande, rôles, USING et WITH CHECK
select
  schemaname,
  tablename,
  policyname,
  permissive,
  roles,
  cmd,
  qual as using_expression,
  with_check as with_check_expression
from pg_policies
where schemaname = 'public'
order by tablename, policyname;

-- 3) Privilèges effectifs déclarés sur les tables publiques
select
  table_schema,
  table_name,
  grantee,
  privilege_type,
  is_grantable
from information_schema.role_table_grants
where table_schema = 'public'
  and grantee in ('anon','authenticated','service_role','public')
order by table_name, grantee, privilege_type;

-- 4) Fonctions SECURITY DEFINER : définition, propriétaire et search_path
select
  n.nspname as schema_name,
  p.proname as function_name,
  pg_get_function_identity_arguments(p.oid) as arguments,
  r.rolname as owner,
  p.prosecdef as security_definer,
  p.proconfig as function_settings,
  pg_get_functiondef(p.oid) as definition
from pg_proc p
join pg_namespace n on n.oid = p.pronamespace
join pg_roles r on r.oid = p.proowner
where n.nspname = 'public'
  and p.prosecdef
order by p.proname;

-- 5) Privilèges EXECUTE sur les fonctions publiques
select
  n.nspname as schema_name,
  p.proname as function_name,
  pg_get_function_identity_arguments(p.oid) as arguments,
  rp.grantee,
  rp.privilege_type,
  rp.is_grantable
from information_schema.routine_privileges rp
join pg_proc p
  on p.proname = rp.routine_name
join pg_namespace n
  on n.oid = p.pronamespace
 and n.nspname = rp.routine_schema
where rp.routine_schema = 'public'
order by p.proname, grantee;

-- 6) Triggers sur les tables publiques (contrôles indirects éventuels)
select
  event_object_table as table_name,
  trigger_name,
  event_manipulation,
  action_timing,
  action_statement
from information_schema.triggers
where trigger_schema = 'public'
order by event_object_table, trigger_name;

-- 7) Tables de données sensibles attendues par l'application
-- Résultat vide = table absente ou dans un autre schéma ; vérifier avant conclusion.
select
  expected.table_name,
  (c.oid is not null) as exists_in_public,
  coalesce(c.relrowsecurity, false) as rls_enabled,
  coalesce(c.relforcerowsecurity, false) as rls_forced
from (values
  ('families'),
  ('students'),
  ('student_progress'),
  ('student_login_attempts'),
  ('groups'),
  ('group_members'),
  ('challenges'),
  ('messages'),
  ('reactions'),
  ('blocks'),
  ('reports'),
  ('moderation_log')
) as expected(table_name)
left join pg_class c
  on c.relname = expected.table_name
left join pg_namespace n
  on n.oid = c.relnamespace
 and n.nspname = 'public'
where c.oid is null or n.oid is not null
order by expected.table_name;
