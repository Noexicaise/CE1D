-- CAP CE1D 2027 – V6 multi-familles
-- À exécuter une seule fois dans Supabase > SQL Editor.
-- Conserve l'ancienne table ce1d_progress pour migration et retour arrière.

create extension if not exists pgcrypto;

create table if not exists public.families (
  id uuid primary key default gen_random_uuid(),
  owner_user_id uuid not null unique references auth.users(id) on delete cascade,
  created_at timestamptz not null default now()
);

create table if not exists public.students (
  id uuid primary key default gen_random_uuid(),
  family_id uuid not null references public.families(id) on delete cascade,
  display_name text not null check (char_length(trim(display_name)) >= 2),
  avatar_url text,
  created_at timestamptz not null default now()
);

create index if not exists students_family_id_idx on public.students(family_id);

create table if not exists public.student_progress (
  student_id uuid primary key references public.students(id) on delete cascade,
  progress jsonb not null default '{"attempts":[],"chapters":{}}'::jsonb,
  usage jsonb not null default '{"seconds":0,"sessions":[],"subjectSeconds":{}}'::jsonb,
  updated_at timestamptz not null default now()
);

-- Une famille est créée automatiquement à l'inscription du parent.
create or replace function public.create_family_for_new_parent()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  insert into public.families(owner_user_id)
  values (new.id)
  on conflict (owner_user_id) do nothing;
  return new;
end;
$$;

drop trigger if exists on_auth_user_created_create_family on auth.users;
create trigger on_auth_user_created_create_family
after insert on auth.users
for each row execute procedure public.create_family_for_new_parent();

-- Crée également une famille pour les comptes parent déjà existants.
insert into public.families(owner_user_id)
select id from auth.users
on conflict (owner_user_id) do nothing;

alter table public.families enable row level security;
alter table public.students enable row level security;
alter table public.student_progress enable row level security;

revoke all on public.families from anon;
revoke all on public.students from anon;
revoke all on public.student_progress from anon;
grant select on public.families to authenticated;
grant select, insert, update, delete on public.students to authenticated;
grant select, insert, update, delete on public.student_progress to authenticated;

drop policy if exists "Parents read their family" on public.families;
create policy "Parents read their family" on public.families
for select to authenticated using (owner_user_id = auth.uid());

drop policy if exists "Parents manage their children" on public.students;
create policy "Parents manage their children" on public.students
for all to authenticated
using (exists (
  select 1 from public.families f
  where f.id = students.family_id and f.owner_user_id = auth.uid()
))
with check (exists (
  select 1 from public.families f
  where f.id = students.family_id and f.owner_user_id = auth.uid()
));

drop policy if exists "Parents manage their children's progress" on public.student_progress;
create policy "Parents manage their children's progress" on public.student_progress
for all to authenticated
using (exists (
  select 1 from public.students s
  join public.families f on f.id = s.family_id
  where s.id = student_progress.student_id and f.owner_user_id = auth.uid()
))
with check (exists (
  select 1 from public.students s
  join public.families f on f.id = s.family_id
  where s.id = student_progress.student_id and f.owner_user_id = auth.uid()
));

-- Migration des anciennes données : une ligne legacy par parent devient un profil Maya.
-- Les données déjà présentes dans le profil "maya" sont prioritaires.
insert into public.students(family_id, display_name)
select f.id, 'Maya'
from public.families f
join public.ce1d_progress old on old.user_id = f.owner_user_id
where not exists (select 1 from public.students s where s.family_id = f.id);

insert into public.student_progress(student_id, progress, usage)
select
  s.id,
  case
    when old.progress #> '{profiles,maya,progress}' is not null
      then old.progress #> '{profiles,maya,progress}'
    else coalesce(old.progress - 'profiles', '{"attempts":[],"chapters":{}}'::jsonb)
  end,
  case
    when old.usage #> '{profiles,maya,usage}' is not null
      then old.usage #> '{profiles,maya,usage}'
    else coalesce(old.usage - 'profiles', '{"seconds":0,"sessions":[],"subjectSeconds":{}}'::jsonb)
  end
from public.students s
join public.families f on f.id = s.family_id
join public.ce1d_progress old on old.user_id = f.owner_user_id
where s.display_name = 'Maya'
  and not exists (select 1 from public.student_progress p where p.student_id = s.id)
on conflict (student_id) do nothing;

-- Important : ne supprimez pas ce1d_progress avant d'avoir vérifié la migration.


-- ===== V6.1 : ACCÈS ÉLÈVE =====

-- CAP CE1D 2027 – V6.1 accès élève individuel sécurisé
-- À exécuter APRÈS supabase-v6-migration.sql.
-- Le PIN n'est jamais stocké en clair : seul un hash + sel sont conservés.
-- L'accès élève utilise un utilisateur Auth distinct et des politiques RLS limitées à son profil.

alter table public.students
  add column if not exists auth_user_id uuid unique references auth.users(id) on delete set null,
  add column if not exists login_code text unique,
  add column if not exists pin_salt text,
  add column if not exists pin_hash text,
  add column if not exists student_login_enabled boolean not null default false;

create index if not exists students_auth_user_id_idx on public.students(auth_user_id);
create index if not exists students_login_code_idx on public.students(login_code);

create table if not exists public.student_login_attempts (
  login_code text primary key,
  failed_attempts integer not null default 0,
  window_started_at timestamptz not null default now(),
  locked_until timestamptz
);
alter table public.student_login_attempts enable row level security;
revoke all on public.student_login_attempts from anon, authenticated;

-- L'élève ne voit que son profil. Les parents conservent leurs politiques existantes.
drop policy if exists "Students read own student profile" on public.students;
create policy "Students read own student profile" on public.students
for select to authenticated
using (auth_user_id = auth.uid() and student_login_enabled = true);

-- Un élève ne lit et ne modifie que la progression liée à son propre profil.
drop policy if exists "Students read own progress" on public.student_progress;
create policy "Students read own progress" on public.student_progress
for select to authenticated
using (exists (
  select 1 from public.students s
  where s.id = student_progress.student_id
    and s.auth_user_id = auth.uid()
    and s.student_login_enabled = true
));

drop policy if exists "Students update own progress" on public.student_progress;
create policy "Students update own progress" on public.student_progress
for update to authenticated
using (exists (
  select 1 from public.students s
  where s.id = student_progress.student_id
    and s.auth_user_id = auth.uid()
    and s.student_login_enabled = true
))
with check (exists (
  select 1 from public.students s
  where s.id = student_progress.student_id
    and s.auth_user_id = auth.uid()
    and s.student_login_enabled = true
));

grant select on public.students to authenticated;
grant select, update on public.student_progress to authenticated;
