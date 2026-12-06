-- Quota journalier atomique pour la fonction correct-writing.
create table if not exists public.correct_writing_usage (
  user_id uuid not null references auth.users(id) on delete cascade,
  usage_date date not null default (now() at time zone 'utc')::date,
  request_count integer not null default 0 check (request_count >= 0),
  updated_at timestamptz not null default now(),
  primary key (user_id, usage_date)
);

alter table public.correct_writing_usage enable row level security;
revoke all on public.correct_writing_usage from anon, authenticated;

create or replace function public.consume_correct_writing_quota(p_user_id uuid, p_limit integer default 10)
returns jsonb
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
  v_date date := (now() at time zone 'utc')::date;
  v_count integer;
  v_limit integer := greatest(1, least(coalesce(p_limit, 10), 50));
begin
  insert into public.correct_writing_usage(user_id, usage_date, request_count)
  values (p_user_id, v_date, 1)
  on conflict (user_id, usage_date)
  do update set request_count = public.correct_writing_usage.request_count + 1,
                updated_at = now()
  where public.correct_writing_usage.request_count < v_limit
  returning request_count into v_count;

  if v_count is null then
    select request_count into v_count from public.correct_writing_usage
    where user_id = p_user_id and usage_date = v_date;
    return jsonb_build_object('allowed', false, 'count', coalesce(v_count, v_limit), 'limit', v_limit);
  end if;
  return jsonb_build_object('allowed', true, 'count', v_count, 'limit', v_limit);
end;
$$;

revoke all on function public.consume_correct_writing_quota(uuid, integer) from public, anon, authenticated;
grant execute on function public.consume_correct_writing_quota(uuid, integer) to service_role;
