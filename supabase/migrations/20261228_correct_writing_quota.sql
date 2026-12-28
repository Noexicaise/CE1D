-- Cap CE1D 2027 — quota serveur des corrections IA (V17.132.0)
-- Compteur journalier UTC par compte parent. Le contrôle est atomique et fail-closed côté Edge Function.
create table if not exists public.correct_writing_usage (
  user_id uuid not null references auth.users(id) on delete cascade,
  quota_date date not null default (timezone('utc', now())::date),
  used integer not null default 0 check (used >= 0),
  updated_at timestamptz not null default now(),
  primary key (user_id, quota_date)
);

alter table public.correct_writing_usage enable row level security;
revoke all on public.correct_writing_usage from anon, authenticated;
grant all on public.correct_writing_usage to service_role;

create or replace function public.consume_correct_writing_quota(
  p_user_id uuid,
  p_daily_limit integer default 20
)
returns table(allowed boolean, used integer, daily_limit integer)
language plpgsql
security definer
set search_path = public
as $$
declare
  v_used integer;
  v_limit integer := greatest(1, least(coalesce(p_daily_limit, 20), 100));
  v_today date := timezone('utc', now())::date;
begin
  insert into public.correct_writing_usage as usage(user_id, quota_date, used, updated_at)
  values (p_user_id, v_today, 1, now())
  on conflict (user_id, quota_date) do update
    set used = usage.used + 1,
        updated_at = now()
    where usage.used < v_limit
  returning usage.used into v_used;

  if v_used is not null then
    return query select true, v_used, v_limit;
  else
    select u.used into v_used
    from public.correct_writing_usage u
    where u.user_id = p_user_id and u.quota_date = v_today;
    return query select false, coalesce(v_used, v_limit), v_limit;
  end if;
end;
$$;

revoke all on function public.consume_correct_writing_quota(uuid, integer) from public, anon, authenticated;
grant execute on function public.consume_correct_writing_quota(uuid, integer) to service_role;
