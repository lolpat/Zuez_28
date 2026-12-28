-- Security hardening after the Dec 2026 audit. Applied live as migrations
-- lock_signal_views_read_only, close_definer_functions_to_anon, group_members_view.

-- 1) Public signal views are read-only. Supabase default privileges had granted
--    anon/authenticated INSERT/UPDATE/DELETE/TRUNCATE through these postgres-owned views.
revoke insert, update, delete, truncate, references, trigger
  on public.signal_results, public.signal_open_counts
  from anon, authenticated, public;
grant select on public.signal_results, public.signal_open_counts to anon, authenticated;

-- 2) SECURITY DEFINER helpers: closed to anonymous callers.
--    can_view / is_owner / is_uploader keep their grants: RLS policies call them as the querying role.
revoke execute on function public.handle_new_user(), public.limit_accounts(), public.rls_auto_enable()
  from public, anon, authenticated;
revoke execute on function public.clear_account_trades(uuid), public.my_upline(),
  public.set_member_role(uuid, text), public.set_member_status(uuid, text), public.is_ancestor(uuid, uuid)
  from public, anon;
grant execute on function public.clear_account_trades(uuid), public.my_upline(),
  public.set_member_role(uuid, text), public.set_member_status(uuid, text), public.is_ancestor(uuid, uuid)
  to authenticated;
alter default privileges in schema public revoke execute on functions from public, anon;

do $$
declare f record;
begin
  for f in select p.oid::regprocedure sig from pg_proc p join pg_namespace n on n.oid=p.pronamespace
           where n.nspname='public' and p.proname in ('broker_links_reset','guard_synced_trades','guard_synced_trades_allowed')
  loop execute format('alter function %s set search_path = public', f.sig); end loop;
end $$;

-- 3) group_members (defined in signals.sql) was never applied live; read-only.
alter table public.tg_chats add column if not exists members int, add column if not exists members_at timestamptz;
create or replace view public.group_members as
  select chat_id, members, members_at from public.tg_chats where members is not null;
revoke all on public.group_members from public, anon, authenticated;
grant select on public.group_members to anon, authenticated;
