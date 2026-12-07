-- NewsX AI -> OTM News Direction: state for the newsx-pull function and its schedule (every 15 minutes).
-- Run once after deploying the newsx-pull function and adding NEWSX_EMAIL / NEWSX_PASSWORD in Supabase secrets.
-- Only the function (service role) uses this table.

create table if not exists public.newsx_sync (
  id int primary key default 1 check (id = 1),
  sync_direction boolean not null default true,    -- today's XAUUSD direction
  sync_events    boolean not null default true,    -- USD / gold view on each high-impact release
  sync_intraday  boolean not null default false,   -- NewsX daily signal -> OTM intraday
  sync_swing     boolean not null default false,   -- NewsX swing signal -> OTM swing
  seen jsonb not null default '{}'::jsonb,         -- what NewsX said last time (a value is written only when it changes)
  pulled_at timestamptz, last_change_at timestamptz, last_error text,
  login_error text, login_error_at timestamptz
);
alter table public.newsx_sync enable row level security;
revoke all on public.newsx_sync from anon, authenticated;
insert into public.newsx_sync (id) values (1) on conflict do nothing;

-- the schedule uses the same project URL, key and cron secret as the TradeFlow schedule
create extension if not exists pg_cron;
create extension if not exists pg_net;
select cron.unschedule('otm-newsx-pull') where exists (select 1 from cron.job where jobname = 'otm-newsx-pull');
select cron.schedule('otm-newsx-pull', '*/15 * * * *', $$
  select net.http_post(
    url     := 'https://YOUR-PROJECT.supabase.co/functions/v1/newsx-pull',
    headers := jsonb_build_object(
                 'Content-Type', 'application/json',
                 'Authorization', 'Bearer YOUR-ANON-KEY',
                 'x-cron-secret', 'YOUR-CRON-SECRET'),
    body    := '{"action":"run"}'::jsonb,
    timeout_milliseconds := 30000);
$$);

-- Check it:      select pulled_at, last_change_at, last_error, login_error from public.newsx_sync;
-- Signals too:   update public.newsx_sync set sync_intraday = true, sync_swing = true;
-- Pause it:      update public.newsx_sync set sync_direction = false, sync_events = false, sync_intraday = false, sync_swing = false;
-- After changing the password in Supabase secrets, clear the wait:  update public.newsx_sync set login_error_at = null;

-- the owner sees the sync's health on the News Direction page (members never see it)
create or replace function public.newsx_status()
returns table (pulled_at timestamptz, last_change_at timestamptz, last_error text, login_error text)
language sql stable security definer set search_path = public as $$
  select s.pulled_at, s.last_change_at, s.last_error, s.login_error from public.newsx_sync s
  where s.id = 1 and public.is_owner(auth.uid());
$$;
revoke all on function public.newsx_status() from public, anon;
grant execute on function public.newsx_status() to authenticated;
