-- News Direction (portal page "News Direction"): today's XAUUSD direction, the intraday and swing signal the team posts,
-- and the high-impact USD economic calendar with the team's view on each event.
-- Approved members read; only the owner writes. The calendar fills itself every hour from the public
-- Forex Factory weekly export (USD, high impact); the owner can add later events by hand.
-- Run once in the SQL editor. Safe to run again.

-- ---------------------------------------------------------------- 1. the three posts: direction, intraday, swing
create table if not exists public.desk_posts (
  kind       text primary key check (kind in ('direction', 'intraday', 'swing')),
  side       text not null default '' check (side in ('', 'buy', 'sell', 'neutral')),
  status     text not null default 'none' check (status in ('none', 'waiting', 'active', 'tp', 'sl', 'closed')),
  entry      numeric, tp numeric, sl numeric,
  title      text not null default '' check (length(title) <= 80),     -- direction: "M15 – H1 trend up"
  note       text not null default '' check (length(note) <= 600),     -- the reason
  updated_at timestamptz not null default now(),
  updated_by uuid default auth.uid() references auth.users(id) on delete set null
);
alter table public.desk_posts enable row level security;
drop policy if exists desk_read on public.desk_posts;
create policy desk_read on public.desk_posts for select
  using (exists (select 1 from public.profiles p where p.id = auth.uid() and p.status = 'approved'));
drop policy if exists desk_write on public.desk_posts;
create policy desk_write on public.desk_posts for all using (public.is_owner(auth.uid())) with check (public.is_owner(auth.uid()));
grant select, insert, update, delete on public.desk_posts to authenticated;
revoke all on public.desk_posts from anon;
insert into public.desk_posts (kind) values ('direction'), ('intraday'), ('swing') on conflict do nothing;

-- ---------------------------------------------------------------- 2. economic calendar
create table if not exists public.econ_events (
  id         uuid primary key default gen_random_uuid(),
  at         timestamptz not null,
  title      text not null check (length(title) between 1 and 120),
  currency   text not null default 'USD',
  impact     text not null default 'High',
  forecast   text not null default '',
  previous   text not null default '',
  source     text not null default 'manual' check (source in ('ff', 'manual')),
  usd_bias   text not null default '' check (usd_bias in ('', 'bull', 'bear')),
  gold_bias  text not null default '' check (gold_bias in ('', 'buy', 'sell')),
  note       text not null default '' check (length(note) <= 400),
  updated_at timestamptz not null default now(),
  unique (title, at)
);
create index if not exists econ_events_at on public.econ_events (at);
alter table public.econ_events enable row level security;
drop policy if exists econ_read on public.econ_events;
create policy econ_read on public.econ_events for select
  using (exists (select 1 from public.profiles p where p.id = auth.uid() and p.status = 'approved'));
drop policy if exists econ_write on public.econ_events;
create policy econ_write on public.econ_events for all using (public.is_owner(auth.uid())) with check (public.is_owner(auth.uid()));
grant select, insert, update, delete on public.econ_events to authenticated;
revoke all on public.econ_events from anon;

-- ---------------------------------------------------------------- 3. hourly pull of the weekly calendar
-- pg_net is asynchronous: each run reads the answer to the previous run's request, then sends a new one.
create extension if not exists pg_net;
create extension if not exists pg_cron;
create table if not exists public.econ_pull_state (id int primary key default 1 check (id = 1), req bigint, pulled_at timestamptz);
alter table public.econ_pull_state enable row level security;
revoke all on public.econ_pull_state from anon, authenticated;

create or replace function public.econ_pull() returns void
language plpgsql security definer set search_path = public, extensions as $$
declare
  prev bigint; body jsonb;
begin
  select req into prev from econ_pull_state where id = 1;
  if prev is not null then
    select content::jsonb into body from net._http_response where id = prev and status_code = 200;
    if body is not null and jsonb_typeof(body) = 'array' then
      with feed as (
        select (e->>'date')::timestamptz as at, e->>'title' as title, coalesce(e->>'forecast', '') as forecast, coalesce(e->>'previous', '') as previous
        from jsonb_array_elements(body) e
        where e->>'country' = 'USD' and e->>'impact' = 'High'
      ), up as (
        insert into econ_events (at, title, currency, impact, forecast, previous, source)
        select at, title, 'USD', 'High', forecast, previous, 'ff' from feed
        on conflict (title, at) do update set forecast = excluded.forecast, previous = excluded.previous, updated_at = now()
        returning 1
      )
      -- an event the feed moved to another time: drop the old copy unless the team already gave it a view
      delete from econ_events x
      where x.source = 'ff' and x.usd_bias = '' and x.gold_bias = '' and x.note = ''
        and x.at between (select min(at) from feed) and (select max(at) from feed)
        and not exists (select 1 from feed f where f.title = x.title and f.at = x.at)
        and (select count(*) from up) >= 0;
    end if;
  end if;
  insert into econ_pull_state (id, req, pulled_at)
  values (1, net.http_get('https://nfs.faireconomy.media/ff_calendar_thisweek.json', timeout_milliseconds := 20000), now())
  on conflict (id) do update set req = excluded.req, pulled_at = excluded.pulled_at;
end $$;
revoke all on function public.econ_pull() from public, anon, authenticated;

select cron.unschedule('otm-econ-pull') where exists (select 1 from cron.job where jobname = 'otm-econ-pull');
select cron.schedule('otm-econ-pull', '17 * * * *', $$ select public.econ_pull(); $$);

-- ---------------------------------------------------------------- 5. signal record: every intraday / swing signal and how it ended
-- A trigger on desk_posts writes one line per signal (same side + entry = same signal; TP/SL moves update it).
-- It works the same whether NewsX posted the signal or the owner typed it. When a new signal replaces one that
-- never filled, the old one becomes 'void'; one that ran without TP/SL news becomes 'closed'.
-- The owner can correct a result on the page; a corrected line is never touched by the trigger again.
create table if not exists public.desk_signal_log (
  id         uuid primary key default gen_random_uuid(),
  kind       text not null check (kind in ('intraday', 'swing')),
  side       text not null check (side in ('buy', 'sell')),
  entry      numeric not null, tp numeric, sl numeric,
  status     text not null default 'active' check (status in ('waiting', 'active', 'tp', 'sl', 'closed', 'void')),
  opened_at  timestamptz not null default now(),
  closed_at  timestamptz,
  by_owner   boolean not null default false
);
create index if not exists desk_signal_log_open on public.desk_signal_log (kind, opened_at desc);
alter table public.desk_signal_log enable row level security;
drop policy if exists sig_log_read on public.desk_signal_log;
create policy sig_log_read on public.desk_signal_log for select
  using (exists (select 1 from public.profiles p where p.id = auth.uid() and p.status = 'approved'));
drop policy if exists sig_log_write on public.desk_signal_log;
create policy sig_log_write on public.desk_signal_log for all using (public.is_owner(auth.uid())) with check (public.is_owner(auth.uid()));
grant select, insert, update, delete on public.desk_signal_log to authenticated;
revoke all on public.desk_signal_log from anon;

create or replace function public.desk_signal_log_sync() returns trigger
language plpgsql security definer set search_path = public as $$
declare r public.desk_signal_log; fin boolean := new.status in ('tp', 'sl', 'closed');
begin
  if new.kind not in ('intraday', 'swing') then return new; end if;
  if new.side in ('buy', 'sell') and new.entry is not null and new.status <> 'none' then
    select * into r from public.desk_signal_log l
      where l.kind = new.kind and l.side = new.side and l.entry = new.entry
        and (l.status in ('waiting', 'active') or l.closed_at > now() - interval '24 hours')
      order by l.opened_at desc limit 1;
  end if;
  -- a different signal (or none) is up now: close what was still open
  update public.desk_signal_log l set status = case when l.status = 'waiting' then 'void' else 'closed' end, closed_at = now()
    where l.kind = new.kind and l.status in ('waiting', 'active') and not l.by_owner and (r.id is null or l.id <> r.id);
  if new.side not in ('buy', 'sell') or new.entry is null or new.status = 'none' then return new; end if;
  if r.id is null then
    insert into public.desk_signal_log (kind, side, entry, tp, sl, status, closed_at)
      values (new.kind, new.side, new.entry, new.tp, new.sl, new.status, case when fin then now() end);
  elsif not r.by_owner then
    update public.desk_signal_log set tp = new.tp, sl = new.sl, status = new.status,
      closed_at = case when fin then coalesce(r.closed_at, now()) end where id = r.id;
  end if;
  return new;
end $$;
drop trigger if exists desk_signal_log_sync on public.desk_posts;
create trigger desk_signal_log_sync after insert or update on public.desk_posts
  for each row execute function public.desk_signal_log_sync();

-- turn on the NewsX daily and swing signals (they fill desk_posts, the trigger above logs them)
update public.newsx_sync set sync_intraday = true, sync_swing = true where id = 1;
