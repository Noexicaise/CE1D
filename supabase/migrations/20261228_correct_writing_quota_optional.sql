-- Cap CE1D 2027 — limitation IA facultative par compte parent (V17.133.0)
create table if not exists public.correct_writing_settings (
  user_id uuid primary key references auth.users(id) on delete cascade,
  quota_enabled boolean not null default false,
  daily_limit integer not null default 20 check (daily_limit between 1 and 100),
  updated_at timestamptz not null default now()
);
alter table public.correct_writing_settings enable row level security;
revoke all on public.correct_writing_settings from anon;
grant select, insert, update on public.correct_writing_settings to authenticated;
grant all on public.correct_writing_settings to service_role;
drop policy if exists "Parents manage their own AI quota settings" on public.correct_writing_settings;
create policy "Parents manage their own AI quota settings" on public.correct_writing_settings
  for all to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
-- Le quota technique est conservé, mais il n’est consommé que si quota_enabled = true.
