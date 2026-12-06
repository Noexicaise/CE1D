-- CAP CE1D 2027 — V8.1 : communication encadrée et modération
-- À exécuter UNE SEULE FOIS après supabase-v8.0-social.sql.
-- Messagerie réservée aux membres actifs, texte uniquement, sans lien ni coordonnées personnelles.

alter table public.student_social_settings
  add column if not exists messaging_enabled boolean not null default true;

create table if not exists public.group_messages (
  id uuid primary key default gen_random_uuid(),
  group_id uuid not null references public.private_groups(id) on delete cascade,
  sender_student_id uuid not null references public.students(id) on delete cascade,
  body text not null check (char_length(trim(body)) between 1 and 500),
  created_at timestamptz not null default now(),
  deleted_at timestamptz,
  deleted_by_student_id uuid references public.students(id) on delete set null,
  deletion_reason text
);
create index if not exists group_messages_group_created_idx
  on public.group_messages(group_id, created_at desc);

create table if not exists public.group_message_reactions (
  message_id uuid not null references public.group_messages(id) on delete cascade,
  student_id uuid not null references public.students(id) on delete cascade,
  reaction text not null check (reaction in ('👍','👏','💪','⭐','😊')),
  created_at timestamptz not null default now(),
  primary key(message_id,student_id,reaction)
);
create index if not exists group_message_reactions_message_idx
  on public.group_message_reactions(message_id);

create table if not exists public.group_member_blocks (
  group_id uuid not null references public.private_groups(id) on delete cascade,
  blocker_student_id uuid not null references public.students(id) on delete cascade,
  blocked_student_id uuid not null references public.students(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key(group_id,blocker_student_id,blocked_student_id),
  check(blocker_student_id <> blocked_student_id)
);

create table if not exists public.group_message_reports (
  id uuid primary key default gen_random_uuid(),
  group_id uuid not null references public.private_groups(id) on delete cascade,
  message_id uuid references public.group_messages(id) on delete set null,
  reporter_student_id uuid not null references public.students(id) on delete cascade,
  reported_student_id uuid not null references public.students(id) on delete cascade,
  reason text not null check(reason in ('inappropriate','personal_info','bullying','spam','other')),
  details text not null default '' check(char_length(details)<=300),
  status text not null default 'open' check(status in ('open','reviewed','actioned','dismissed')),
  created_at timestamptz not null default now(),
  reviewed_at timestamptz,
  reviewed_by_student_id uuid references public.students(id) on delete set null
);
create index if not exists group_message_reports_group_status_idx
  on public.group_message_reports(group_id,status,created_at desc);

create table if not exists public.group_moderation_log (
  id uuid primary key default gen_random_uuid(),
  group_id uuid not null references public.private_groups(id) on delete cascade,
  moderator_student_id uuid not null references public.students(id) on delete cascade,
  target_student_id uuid references public.students(id) on delete set null,
  message_id uuid references public.group_messages(id) on delete set null,
  action text not null check(action in ('message_removed','member_removed','report_reviewed','report_actioned','report_dismissed')),
  note text not null default '' check(char_length(note)<=300),
  created_at timestamptz not null default now()
);

create or replace function public.ce1d_can_moderate_group(p_group_id uuid)
returns boolean language sql stable security definer
set search_path=public,pg_temp
as $$
 select exists(
  select 1 from public.group_members gm
  where gm.group_id=p_group_id and gm.role='owner' and gm.status='active'
    and public.ce1d_can_access_student(gm.student_id)
    and public.ce1d_social_is_enabled(gm.student_id)
 );
$$;

create or replace function public.ce1d_messaging_is_enabled(p_student_id uuid)
returns boolean language sql stable security definer
set search_path=public,pg_temp
as $$
 select coalesce((select messaging_enabled from public.student_social_settings where student_id=p_student_id),true);
$$;

-- Nouveau réglage parent, tout en conservant l'ancienne fonction à 3 paramètres.
create or replace function public.ce1d_set_social_preferences(
 p_student_id uuid,p_enabled boolean,p_require_parent_approval boolean,p_messaging_enabled boolean
) returns void language plpgsql security definer set search_path=public,pg_temp
as $$
begin
 if not public.ce1d_is_parent_of_student(p_student_id) then
  raise exception 'Seul le parent peut modifier ces réglages.';
 end if;
 insert into public.student_social_settings(student_id,social_enabled,require_parent_approval,messaging_enabled,updated_at)
 values(p_student_id,p_enabled,p_require_parent_approval,p_messaging_enabled,now())
 on conflict(student_id) do update set social_enabled=excluded.social_enabled,
  require_parent_approval=excluded.require_parent_approval,
  messaging_enabled=excluded.messaging_enabled,updated_at=now();
end;
$$;

create or replace function public.ce1d_send_group_message(p_student_id uuid,p_group_id uuid,p_body text)
returns uuid language plpgsql security definer set search_path=public,pg_temp
as $$
declare v_body text; v_id uuid;
begin
 if not public.ce1d_can_access_student(p_student_id) or not public.ce1d_social_is_enabled(p_student_id)
   or not public.ce1d_messaging_is_enabled(p_student_id) then
  raise exception 'La messagerie est désactivée ou ce profil n’est pas autorisé.';
 end if;
 if not exists(select 1 from public.group_members where group_id=p_group_id and student_id=p_student_id and status='active') then
  raise exception 'Tu dois être membre actif du groupe.';
 end if;
 v_body=trim(coalesce(p_body,''));
 if char_length(v_body) not between 1 and 500 then raise exception 'Le message doit contenir 1 à 500 caractères.'; end if;
 if v_body ~* '(https?://|www\.|[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,})'
   or v_body ~* '(\+?[0-9][0-9 .()/-]{7,}[0-9])' then
  raise exception 'Pour protéger les élèves, les liens, adresses e-mail et numéros de téléphone ne sont pas autorisés.';
 end if;
 insert into public.group_messages(group_id,sender_student_id,body) values(p_group_id,p_student_id,v_body) returning id into v_id;
 return v_id;
end;
$$;

create or replace function public.ce1d_toggle_message_reaction(
 p_student_id uuid,p_message_id uuid,p_reaction text
) returns boolean language plpgsql security definer set search_path=public,pg_temp
as $$
declare v_group uuid; v_exists boolean;
begin
 if not public.ce1d_can_access_student(p_student_id) or not public.ce1d_social_is_enabled(p_student_id)
   or not public.ce1d_messaging_is_enabled(p_student_id) then raise exception 'Messagerie indisponible.'; end if;
 if p_reaction not in ('👍','👏','💪','⭐','😊') then raise exception 'Réaction non autorisée.'; end if;
 select group_id into v_group from public.group_messages where id=p_message_id and deleted_at is null;
 if not found or not exists(select 1 from public.group_members where group_id=v_group and student_id=p_student_id and status='active') then
  raise exception 'Message introuvable ou accès refusé.';
 end if;
 select exists(select 1 from public.group_message_reactions where message_id=p_message_id and student_id=p_student_id and reaction=p_reaction) into v_exists;
 if v_exists then
  delete from public.group_message_reactions where message_id=p_message_id and student_id=p_student_id and reaction=p_reaction;
  return false;
 end if;
 insert into public.group_message_reactions(message_id,student_id,reaction) values(p_message_id,p_student_id,p_reaction) on conflict do nothing;
 return true;
end;
$$;

create or replace function public.ce1d_report_group_message(
 p_student_id uuid,p_message_id uuid,p_reason text,p_details text default ''
) returns uuid language plpgsql security definer set search_path=public,pg_temp
as $$
declare v_group uuid; v_sender uuid; v_id uuid;
begin
 if not public.ce1d_can_access_student(p_student_id) or not public.ce1d_social_is_enabled(p_student_id) then raise exception 'Profil non autorisé.'; end if;
 if p_reason not in ('inappropriate','personal_info','bullying','spam','other') then raise exception 'Motif de signalement invalide.'; end if;
 select group_id,sender_student_id into v_group,v_sender from public.group_messages where id=p_message_id and deleted_at is null;
 if not found or v_sender=p_student_id or not exists(select 1 from public.group_members where group_id=v_group and student_id=p_student_id and status='active') then
  raise exception 'Message non signalable.';
 end if;
 if exists(select 1 from public.group_message_reports where message_id=p_message_id and reporter_student_id=p_student_id and status='open') then
  raise exception 'Ce message a déjà été signalé.';
 end if;
 insert into public.group_message_reports(group_id,message_id,reporter_student_id,reported_student_id,reason,details)
 values(v_group,p_message_id,p_student_id,v_sender,p_reason,left(coalesce(p_details,''),300)) returning id into v_id;
 return v_id;
end;
$$;

create or replace function public.ce1d_block_group_member(p_student_id uuid,p_group_id uuid,p_blocked_student_id uuid)
returns void language plpgsql security definer set search_path=public,pg_temp
as $$
begin
 if not public.ce1d_can_access_student(p_student_id) or not public.ce1d_social_is_enabled(p_student_id) then raise exception 'Profil non autorisé.'; end if;
 if p_student_id=p_blocked_student_id then raise exception 'Action impossible.'; end if;
 if not exists(select 1 from public.group_members where group_id=p_group_id and student_id=p_student_id and status='active')
  or not exists(select 1 from public.group_members where group_id=p_group_id and student_id=p_blocked_student_id and status='active') then
  raise exception 'Les deux membres doivent appartenir au groupe.';
 end if;
 insert into public.group_member_blocks(group_id,blocker_student_id,blocked_student_id)
 values(p_group_id,p_student_id,p_blocked_student_id) on conflict do nothing;
end;
$$;

create or replace function public.ce1d_remove_group_message(p_moderator_student_id uuid,p_message_id uuid,p_note text default '')
returns void language plpgsql security definer set search_path=public,pg_temp
as $$
declare v_group uuid;
begin
 select group_id into v_group from public.group_messages where id=p_message_id and deleted_at is null;
 if not found or not public.ce1d_can_access_student(p_moderator_student_id) or not exists(
  select 1 from public.group_members where group_id=v_group and student_id=p_moderator_student_id and role='owner' and status='active'
 ) then raise exception 'Action réservée au responsable du groupe.'; end if;
 update public.group_messages set deleted_at=now(),deleted_by_student_id=p_moderator_student_id,
  deletion_reason=left(coalesce(p_note,'Retiré par le responsable'),300) where id=p_message_id;
 insert into public.group_moderation_log(group_id,moderator_student_id,message_id,action,note)
 values(v_group,p_moderator_student_id,p_message_id,'message_removed',left(coalesce(p_note,''),300));
end;
$$;

create or replace function public.ce1d_remove_group_member(p_moderator_student_id uuid,p_group_id uuid,p_target_student_id uuid,p_note text default '')
returns void language plpgsql security definer set search_path=public,pg_temp
as $$
begin
 if not public.ce1d_can_access_student(p_moderator_student_id) or not exists(
  select 1 from public.group_members where group_id=p_group_id and student_id=p_moderator_student_id and role='owner' and status='active'
 ) then raise exception 'Action réservée au responsable du groupe.'; end if;
 if p_target_student_id=p_moderator_student_id then raise exception 'Le responsable ne peut pas se retirer ainsi.'; end if;
 delete from public.group_members where group_id=p_group_id and student_id=p_target_student_id;
 insert into public.group_moderation_log(group_id,moderator_student_id,target_student_id,action,note)
 values(p_group_id,p_moderator_student_id,p_target_student_id,'member_removed',left(coalesce(p_note,''),300));
end;
$$;

create or replace function public.ce1d_review_message_report(p_moderator_student_id uuid,p_report_id uuid,p_status text,p_note text default '')
returns void language plpgsql security definer set search_path=public,pg_temp
as $$
declare v_group uuid;
begin
 if p_status not in ('reviewed','actioned','dismissed') then raise exception 'Statut de modération invalide.'; end if;
 select group_id into v_group from public.group_message_reports where id=p_report_id;
 if not found or not public.ce1d_can_access_student(p_moderator_student_id) or not exists(
  select 1 from public.group_members where group_id=v_group and student_id=p_moderator_student_id and role='owner' and status='active'
 ) then raise exception 'Signalement introuvable ou accès refusé.'; end if;
 update public.group_message_reports set status=p_status,reviewed_at=now(),reviewed_by_student_id=p_moderator_student_id where id=p_report_id;
 insert into public.group_moderation_log(group_id,moderator_student_id,action,note)
 values(v_group,p_moderator_student_id,case when p_status='actioned' then 'report_actioned' when p_status='dismissed' then 'report_dismissed' else 'report_reviewed' end,left(coalesce(p_note,''),300));
end;
$$;

alter table public.group_messages enable row level security;
alter table public.group_message_reactions enable row level security;
alter table public.group_member_blocks enable row level security;
alter table public.group_message_reports enable row level security;
alter table public.group_moderation_log enable row level security;

revoke all on public.group_messages,public.group_message_reactions,public.group_member_blocks,
 public.group_message_reports,public.group_moderation_log from anon;
revoke all on public.group_messages,public.group_message_reactions,public.group_member_blocks,
 public.group_message_reports,public.group_moderation_log from authenticated;
grant select on public.group_messages,public.group_message_reactions,public.group_member_blocks,
 public.group_message_reports,public.group_moderation_log to authenticated;

drop policy if exists "Group members read visible messages" on public.group_messages;
create policy "Group members read visible messages" on public.group_messages for select to authenticated using (
 deleted_at is null and exists(select 1 from public.group_members gm
  where gm.group_id=group_messages.group_id and gm.status='active' and public.ce1d_can_access_student(gm.student_id)
    and public.ce1d_social_is_enabled(gm.student_id) and public.ce1d_messaging_is_enabled(gm.student_id))
 and not exists(select 1 from public.group_member_blocks b
  join public.group_members viewer on viewer.group_id=b.group_id and viewer.status='active'
  where b.group_id=group_messages.group_id and b.blocker_student_id=viewer.student_id
    and b.blocked_student_id=group_messages.sender_student_id and public.ce1d_can_access_student(viewer.student_id))
);

drop policy if exists "Members read reactions in their groups" on public.group_message_reactions;
create policy "Members read reactions in their groups" on public.group_message_reactions for select to authenticated using (
 exists(select 1 from public.group_messages m join public.group_members gm on gm.group_id=m.group_id
  where m.id=message_id and gm.status='active' and public.ce1d_can_access_student(gm.student_id))
);

drop policy if exists "Members read own block list" on public.group_member_blocks;
create policy "Members read own block list" on public.group_member_blocks for select to authenticated using (
 public.ce1d_can_access_student(blocker_student_id)
);

drop policy if exists "Reporter or group owner reads reports" on public.group_message_reports;
drop policy if exists "Members visible to own profile and group creator parent" on public.group_members;
create policy "Members visible to own profile and group creator parent" on public.group_members
for select to authenticated using (
 public.ce1d_can_access_student(student_id) or public.ce1d_can_moderate_group(group_id)
);

create policy "Reporter or group owner reads reports" on public.group_message_reports for select to authenticated using (
 public.ce1d_can_access_student(reporter_student_id) or public.ce1d_can_moderate_group(group_id)
);

drop policy if exists "Group owner reads moderation log" on public.group_moderation_log;
create policy "Group owner reads moderation log" on public.group_moderation_log for select to authenticated using (
 public.ce1d_can_moderate_group(group_id)
);

revoke all on function public.ce1d_can_moderate_group(uuid) from public;
revoke all on function public.ce1d_messaging_is_enabled(uuid) from public;
grant execute on function public.ce1d_can_moderate_group(uuid) to authenticated;
grant execute on function public.ce1d_messaging_is_enabled(uuid) to authenticated;

revoke all on function public.ce1d_set_social_preferences(uuid,boolean,boolean,boolean) from public,anon;
revoke all on function public.ce1d_send_group_message(uuid,uuid,text) from public,anon;
revoke all on function public.ce1d_toggle_message_reaction(uuid,uuid,text) from public,anon;
revoke all on function public.ce1d_report_group_message(uuid,uuid,text,text) from public,anon;
revoke all on function public.ce1d_block_group_member(uuid,uuid,uuid) from public,anon;
revoke all on function public.ce1d_remove_group_message(uuid,uuid,text) from public,anon;
revoke all on function public.ce1d_remove_group_member(uuid,uuid,uuid,text) from public,anon;
revoke all on function public.ce1d_review_message_report(uuid,uuid,text,text) from public,anon;

grant execute on function public.ce1d_set_social_preferences(uuid,boolean,boolean,boolean) to authenticated;
grant execute on function public.ce1d_send_group_message(uuid,uuid,text) to authenticated;
grant execute on function public.ce1d_toggle_message_reaction(uuid,uuid,text) to authenticated;
grant execute on function public.ce1d_report_group_message(uuid,uuid,text,text) to authenticated;
grant execute on function public.ce1d_block_group_member(uuid,uuid,uuid) to authenticated;
grant execute on function public.ce1d_remove_group_message(uuid,uuid,text) to authenticated;
grant execute on function public.ce1d_remove_group_member(uuid,uuid,uuid,text) to authenticated;
grant execute on function public.ce1d_review_message_report(uuid,uuid,text,text) to authenticated;

-- Fin V8.1

-- Correctif de politique de lecture : préférence du profil connecté.

create or replace function public.ce1d_can_read_group_messages(p_group_id uuid)
returns boolean language sql stable security definer
set search_path=public,pg_temp
as $$
 select exists(
  select 1 from public.group_members gm
  where gm.group_id=p_group_id and gm.status='active'
   and public.ce1d_can_access_student(gm.student_id)
   and public.ce1d_social_is_enabled(gm.student_id)
   and public.ce1d_messaging_is_enabled(gm.student_id)
 );
$$;
revoke all on function public.ce1d_can_read_group_messages(uuid) from public;
grant execute on function public.ce1d_can_read_group_messages(uuid) to authenticated;
drop policy if exists "Group members read visible messages" on public.group_messages;
create policy "Group members read visible messages" on public.group_messages for select to authenticated using (
 deleted_at is null and public.ce1d_can_read_group_messages(group_id)
 and not exists(
  select 1 from public.group_member_blocks b
  join public.group_members viewer on viewer.group_id=b.group_id and viewer.status='active'
  where b.group_id=group_messages.group_id and b.blocker_student_id=viewer.student_id
   and b.blocked_student_id=group_messages.sender_student_id
   and public.ce1d_can_access_student(viewer.student_id)
 )
);


-- Expose uniquement les prénoms/noms d'affichage des membres actifs du même groupe privé.
-- Les politiques RLS de students restent inchangées.
create or replace function public.ce1d_group_member_names(p_student_id uuid,p_group_id uuid)
returns table(student_id uuid,display_name text,role text)
language plpgsql stable security definer set search_path=public,pg_temp
as $$
begin
 if not public.ce1d_can_access_student(p_student_id)
  or not exists(select 1 from public.group_members
   where group_id=p_group_id and student_id=p_student_id and status='active') then
  raise exception 'Accès au groupe refusé.';
 end if;
 return query
  select s.id,s.display_name,gm.role
  from public.group_members gm join public.students s on s.id=gm.student_id
  where gm.group_id=p_group_id and gm.status='active'
  order by gm.joined_at;
end;
$$;
revoke all on function public.ce1d_group_member_names(uuid,uuid) from public,anon;
grant execute on function public.ce1d_group_member_names(uuid,uuid) to authenticated;
