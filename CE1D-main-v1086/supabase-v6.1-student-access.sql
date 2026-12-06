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
