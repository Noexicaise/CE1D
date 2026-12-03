-- Cap CE1D 2027 : stockage privé de la progression Maya
-- À exécuter dans Supabase > SQL Editor.
create table if not exists public.ce1d_progress (
  user_id uuid primary key references auth.users(id) on delete cascade,
  progress jsonb not null default '{"attempts":[],"chapters":{}}'::jsonb,
  usage jsonb not null default '{"seconds":0,"sessions":[],"subjectSeconds":{}}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.ce1d_progress enable row level security;
revoke all on public.ce1d_progress from anon;
grant select, insert, update on public.ce1d_progress to authenticated;
drop policy if exists "parent reads own CE1D progress" on public.ce1d_progress;
create policy "parent reads own CE1D progress"
  on public.ce1d_progress for select to authenticated
  using (auth.uid() = user_id);
drop policy if exists "parent inserts own CE1D progress" on public.ce1d_progress;
create policy "parent inserts own CE1D progress"
  on public.ce1d_progress for insert to authenticated
  with check (auth.uid() = user_id);
drop policy if exists "parent updates own CE1D progress" on public.ce1d_progress;
create policy "parent updates own CE1D progress"
  on public.ce1d_progress for update to authenticated
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);
