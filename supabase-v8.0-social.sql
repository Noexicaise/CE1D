-- CAP CE1D 2027 — V8.0 : badges, groupes privés et défis
-- À exécuter UNE SEULE FOIS dans Supabase > SQL Editor, après les migrations V6/V6.1.
-- Validation parentale facultative : require_parent_approval=false par défaut.
-- Les groupes restent privés. Les écritures sociales passent par des fonctions contrôlées.

create extension if not exists pgcrypto;

create table if not exists public.student_social_settings (
  student_id uuid primary key references public.students(id) on delete cascade,
  social_enabled boolean not null default true,
  require_parent_approval boolean not null default false,
  updated_at timestamptz not null default now()
);

create table if not exists public.private_groups (
  id uuid primary key default gen_random_uuid(),
  name text not null check (char_length(trim(name)) between 3 and 40),
  description text not null default '' check (char_length(description) <= 240),
  invite_code text not null unique,
  created_by_student_id uuid not null references public.students(id) on delete cascade,
  created_at timestamptz not null default now(),
  is_active boolean not null default true
);
create index if not exists private_groups_creator_idx on public.private_groups(created_by_student_id);

create table if not exists public.group_members (
  group_id uuid not null references public.private_groups(id) on delete cascade,
  student_id uuid not null references public.students(id) on delete cascade,
  role text not null default 'member' check (role in ('owner','member')),
  status text not null default 'active' check (status in ('pending','active')),
  joined_at timestamptz not null default now(),
  primary key (group_id, student_id)
);
create index if not exists group_members_student_idx on public.group_members(student_id);
create index if not exists group_members_group_idx on public.group_members(group_id);

create table if not exists public.group_challenges (
  id uuid primary key default gen_random_uuid(),
  group_id uuid not null references public.private_groups(id) on delete cascade,
  title text not null check (char_length(trim(title)) between 3 and 60),
  description text not null default '' check (char_length(description) <= 240),
  target_value integer not null check (target_value between 1 and 200),
  unit text not null default 'exercices' check (unit in ('exercices','minutes')),
  starts_at timestamptz not null default now(),
  ends_at timestamptz not null,
  created_by_student_id uuid not null references public.students(id) on delete cascade,
  created_at timestamptz not null default now(),
  check (ends_at > starts_at)
);
create index if not exists group_challenges_group_idx on public.group_challenges(group_id, ends_at);

create table if not exists public.challenge_participants (
  challenge_id uuid not null references public.group_challenges(id) on delete cascade,
  student_id uuid not null references public.students(id) on delete cascade,
  progress_value integer not null default 0 check (progress_value >= 0),
  updated_at timestamptz not null default now(),
  completed_at timestamptz,
  primary key (challenge_id, student_id)
);
create index if not exists challenge_participants_student_idx on public.challenge_participants(student_id);

-- Accès à un profil : parent propriétaire ou compte élève associé.
create or replace function public.ce1d_can_access_student(p_student_id uuid)
returns boolean language sql stable security definer
set search_path = public, pg_temp
as $$
  select exists (
    select 1
    from public.students s
    left join public.families f on f.id = s.family_id
    where s.id = p_student_id
      and (f.owner_user_id = auth.uid() or s.auth_user_id = auth.uid())
  );
$$;

create or replace function public.ce1d_is_parent_of_student(p_student_id uuid)
returns boolean language sql stable security definer
set search_path = public, pg_temp
as $$
  select exists (
    select 1 from public.students s
    join public.families f on f.id = s.family_id
    where s.id = p_student_id and f.owner_user_id = auth.uid()
  );
$$;


create or replace function public.ce1d_social_is_enabled(p_student_id uuid)
returns boolean language sql stable security definer
set search_path = public, pg_temp
as $$
  select coalesce((select social_enabled from public.student_social_settings where student_id=p_student_id), true);
$$;

create or replace function public.ce1d_group_access(p_group_id uuid)
returns boolean language sql stable security definer
set search_path = public, pg_temp
as $$
  select exists (
    select 1 from public.group_members gm
    where gm.group_id = p_group_id and gm.status = 'active'
      and public.ce1d_can_access_student(gm.student_id)
      and public.ce1d_social_is_enabled(gm.student_id)
  );
$$;

-- Création atomique d'un groupe privé et inscription de son créateur.
create or replace function public.ce1d_create_private_group(p_student_id uuid, p_name text, p_description text default '')
returns table(group_id uuid, invite_code text)
language plpgsql security definer set search_path = public, pg_temp
as $$
declare v_group_id uuid; v_code text; v_name text;
begin
  if not public.ce1d_can_access_student(p_student_id) then raise exception 'Profil non autorisé.'; end if;
  if not public.ce1d_social_is_enabled(p_student_id) then raise exception 'Les fonctions sociales sont désactivées pour ce profil.'; end if;
  v_name := trim(coalesce(p_name,''));
  if char_length(v_name) < 3 or char_length(v_name) > 40 then raise exception 'Le nom du groupe doit contenir 3 à 40 caractères.'; end if;
  if char_length(coalesce(p_description,'')) > 240 then raise exception 'Description trop longue.'; end if;
  loop
    v_code := upper(substr(encode(gen_random_bytes(8),'hex'),1,8));
    exit when not exists(select 1 from public.private_groups where private_groups.invite_code=v_code);
  end loop;
  insert into public.private_groups(name,description,invite_code,created_by_student_id)
  values(v_name,coalesce(p_description,''),v_code,p_student_id) returning id into v_group_id;
  insert into public.group_members(group_id,student_id,role,status)
  values(v_group_id,p_student_id,'owner','active');
  return query select v_group_id,v_code;
end;
$$;

-- Rejoindre avec un code. L'approbation n'est demandée que si le parent l'a activée.
create or replace function public.ce1d_join_private_group(p_student_id uuid, p_invite_code text)
returns text language plpgsql security definer set search_path = public, pg_temp
as $$
declare v_group public.private_groups%rowtype; v_status text; v_is_student boolean;
begin
  if not public.ce1d_can_access_student(p_student_id) then raise exception 'Profil non autorisé.'; end if;
  if not public.ce1d_social_is_enabled(p_student_id) then raise exception 'Les fonctions sociales sont désactivées pour ce profil.'; end if;
  select * into v_group from public.private_groups
  where invite_code=upper(trim(coalesce(p_invite_code,''))) and is_active=true;
  if not found then raise exception 'Code de groupe invalide.'; end if;
  select (auth_user_id = auth.uid()) into v_is_student from public.students where id=p_student_id;
  v_status := case
    when coalesce((select require_parent_approval from public.student_social_settings where student_id=p_student_id),false)
      and coalesce(v_is_student,false) then 'pending'
    else 'active'
  end;
  insert into public.group_members(group_id,student_id,role,status)
  values(v_group.id,p_student_id,'member',v_status)
  on conflict (group_id,student_id) do update set status=excluded.status;
  return v_status;
end;
$$;

-- Réglages modifiables uniquement par le parent du profil.
create or replace function public.ce1d_set_social_preferences(p_student_id uuid, p_enabled boolean, p_require_parent_approval boolean)
returns void language plpgsql security definer set search_path = public, pg_temp
as $$
begin
  if not public.ce1d_is_parent_of_student(p_student_id) then raise exception 'Seul le parent peut modifier ces réglages.'; end if;
  insert into public.student_social_settings(student_id,social_enabled,require_parent_approval,updated_at)
  values(p_student_id,p_enabled,p_require_parent_approval,now())
  on conflict(student_id) do update set social_enabled=excluded.social_enabled,
    require_parent_approval=excluded.require_parent_approval,updated_at=now();
end;
$$;

-- Validation/refus d'une demande par le parent du profil concerné.
create or replace function public.ce1d_review_group_request(p_group_id uuid, p_student_id uuid, p_approve boolean)
returns void language plpgsql security definer set search_path = public, pg_temp
as $$
begin
  if not public.ce1d_is_parent_of_student(p_student_id) then raise exception 'Validation parentale requise pour ce profil.'; end if;
  if p_approve then
    update public.group_members set status='active'
    where group_id=p_group_id and student_id=p_student_id and status='pending';
    if not found then raise exception 'Demande introuvable.'; end if;
  else
    delete from public.group_members where group_id=p_group_id and student_id=p_student_id and status='pending';
  end if;
end;
$$;

-- Créer un défi et inscrire automatiquement les membres actifs du groupe.
create or replace function public.ce1d_create_group_challenge(
  p_student_id uuid, p_group_id uuid, p_title text, p_description text,
  p_target_value integer, p_unit text, p_days integer
) returns uuid language plpgsql security definer set search_path = public, pg_temp
as $$
declare v_id uuid;
begin
  if not public.ce1d_can_access_student(p_student_id) or not public.ce1d_social_is_enabled(p_student_id) then
    raise exception 'Profil non autorisé ou fonctions sociales désactivées.';
  end if;
  if not exists(select 1 from public.group_members where group_id=p_group_id and student_id=p_student_id and status='active') then
    raise exception 'Tu dois être membre actif du groupe.';
  end if;
  if char_length(trim(coalesce(p_title,''))) not between 3 and 60 then raise exception 'Titre invalide.'; end if;
  if p_target_value not between 1 and 200 then raise exception 'Objectif invalide.'; end if;
  if p_unit not in ('exercices','minutes') then raise exception 'Unité invalide.'; end if;
  if p_days not between 1 and 30 then raise exception 'Durée invalide (1 à 30 jours).'; end if;
  insert into public.group_challenges(group_id,title,description,target_value,unit,ends_at,created_by_student_id)
  values(p_group_id,trim(p_title),left(coalesce(p_description,''),240),p_target_value,p_unit,now()+make_interval(days=>p_days),p_student_id)
  returning id into v_id;
  insert into public.challenge_participants(challenge_id,student_id)
  select v_id,gm.student_id from public.group_members gm
  where gm.group_id=p_group_id and gm.status='active';
  return v_id;
end;
$$;

create or replace function public.ce1d_update_challenge_progress(p_student_id uuid, p_challenge_id uuid, p_increment integer default 1)
returns integer language plpgsql security definer set search_path = public, pg_temp
as $$
declare v_value integer; v_target integer; v_end timestamptz;
begin
  if not public.ce1d_can_access_student(p_student_id) or not public.ce1d_social_is_enabled(p_student_id) then
    raise exception 'Profil non autorisé ou fonctions sociales désactivées.';
  end if;
  if p_increment not between 1 and 60 then raise exception 'Progression invalide.'; end if;
  select c.target_value,c.ends_at into v_target,v_end
  from public.group_challenges c
  join public.group_members gm on gm.group_id=c.group_id and gm.student_id=p_student_id and gm.status='active'
  where c.id=p_challenge_id;
  if not found then raise exception 'Défi introuvable ou accès refusé.'; end if;
  if now()>v_end then raise exception 'Ce défi est terminé.'; end if;
  insert into public.challenge_participants(challenge_id,student_id,progress_value)
  values(p_challenge_id,p_student_id,least(p_increment,v_target))
  on conflict(challenge_id,student_id) do update
    set progress_value=least(public.challenge_participants.progress_value+p_increment,v_target),
        updated_at=now(),
        completed_at=case when least(public.challenge_participants.progress_value+p_increment,v_target)>=v_target
          then coalesce(public.challenge_participants.completed_at,now()) else null end
  returning progress_value into v_value;
  return v_value;
end;
$$;

alter table public.student_social_settings enable row level security;
alter table public.private_groups enable row level security;
alter table public.group_members enable row level security;
alter table public.group_challenges enable row level security;
alter table public.challenge_participants enable row level security;

revoke all on public.student_social_settings, public.private_groups, public.group_members,
  public.group_challenges, public.challenge_participants from anon;
revoke all on function public.ce1d_can_access_student(uuid) from public;
revoke all on function public.ce1d_is_parent_of_student(uuid) from public;
revoke all on function public.ce1d_group_access(uuid) from public;
revoke all on function public.ce1d_social_is_enabled(uuid) from public;
grant execute on function public.ce1d_can_access_student(uuid) to authenticated;
grant execute on function public.ce1d_is_parent_of_student(uuid) to authenticated;
grant execute on function public.ce1d_group_access(uuid) to authenticated;
grant execute on function public.ce1d_social_is_enabled(uuid) to authenticated;

grant select on public.student_social_settings, public.private_groups, public.group_members,
  public.group_challenges, public.challenge_participants to authenticated;

drop policy if exists "Social settings read own profile" on public.student_social_settings;
create policy "Social settings read own profile" on public.student_social_settings
for select to authenticated using (public.ce1d_can_access_student(student_id));

drop policy if exists "Private groups visible to active members" on public.private_groups;
create policy "Private groups visible to active members" on public.private_groups
for select to authenticated using (public.ce1d_group_access(id));

drop policy if exists "Members visible to own profile and group creator parent" on public.group_members;
create policy "Members visible to own profile and group creator parent" on public.group_members
for select to authenticated using (public.ce1d_can_access_student(student_id));

drop policy if exists "Challenges visible to active group members" on public.group_challenges;
create policy "Challenges visible to active group members" on public.group_challenges
for select to authenticated using (public.ce1d_group_access(group_id));

drop policy if exists "Challenge progress visible to group members" on public.challenge_participants;
create policy "Challenge progress visible to group members" on public.challenge_participants
for select to authenticated using (
  public.ce1d_can_access_student(student_id)
  or exists(select 1 from public.group_challenges c where c.id=challenge_id and public.ce1d_group_access(c.group_id))
);


create or replace function public.ce1d_join_group_challenge(p_student_id uuid, p_challenge_id uuid)
returns void language plpgsql security definer set search_path = public, pg_temp
as $$
declare v_group_id uuid; v_end timestamptz;
begin
  if not public.ce1d_can_access_student(p_student_id) or not public.ce1d_social_is_enabled(p_student_id) then
    raise exception 'Profil non autorisé ou fonctions sociales désactivées.';
  end if;
  select c.group_id,c.ends_at into v_group_id,v_end
  from public.group_challenges c where c.id=p_challenge_id;
  if not found or now()>v_end then raise exception 'Défi introuvable ou terminé.'; end if;
  if not exists(select 1 from public.group_members where group_id=v_group_id and student_id=p_student_id and status='active') then
    raise exception 'Tu dois être membre actif du groupe.';
  end if;
  insert into public.challenge_participants(challenge_id,student_id)
  values(p_challenge_id,p_student_id) on conflict do nothing;
end;
$$;


revoke all on function public.ce1d_create_private_group(uuid,text,text) from public, anon;
revoke all on function public.ce1d_join_private_group(uuid,text) from public, anon;
revoke all on function public.ce1d_set_social_preferences(uuid,boolean,boolean) from public, anon;
revoke all on function public.ce1d_review_group_request(uuid,uuid,boolean) from public, anon;
revoke all on function public.ce1d_create_group_challenge(uuid,uuid,text,text,integer,text,integer) from public, anon;
revoke all on function public.ce1d_update_challenge_progress(uuid,uuid,integer) from public, anon;
revoke all on function public.ce1d_join_group_challenge(uuid,uuid) from public, anon;
grant execute on function public.ce1d_join_group_challenge(uuid,uuid) to authenticated;
grant execute on function public.ce1d_create_private_group(uuid,text,text) to authenticated;
grant execute on function public.ce1d_join_private_group(uuid,text) to authenticated;
grant execute on function public.ce1d_set_social_preferences(uuid,boolean,boolean) to authenticated;
grant execute on function public.ce1d_review_group_request(uuid,uuid,boolean) to authenticated;
grant execute on function public.ce1d_create_group_challenge(uuid,uuid,text,text,integer,text,integer) to authenticated;
grant execute on function public.ce1d_update_challenge_progress(uuid,uuid,integer) to authenticated;

-- Fin de la migration V8.0
