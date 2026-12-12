-- TradeFlow -> Telegram: posts chosen providers' signals into a VIP topic and records the results.
-- Run once in the SQL editor after deploying the tradeflow-forward function.
-- 1. tf_routes: which TradeFlow provider goes to which Telegram chat / topic, and which OTM room it counts in.
-- 2. tf_signals: what was posted for each TradeFlow signal (so every change is posted once, as a reply).
-- 3. tf_session: the signed-in session (only the function reads it).
-- 4. A schedule that runs the function every 30 seconds (each run checks TradeFlow every 5 seconds).
-- Only the function (service role) uses these tables.

create table if not exists public.tf_routes (
  id serial primary key,
  provider text not null,                     -- TradeFlow provider name as shown in the app, e.g. 'g_wolf'
  symbols text[] not null default '{XAUUSD}', -- which instruments to copy; empty = all
  tg_chat bigint not null,                    -- Telegram chat id, e.g. the VIP group -1003941112920
  tg_topic int,                               -- topic (thread) id in that group; null = the main chat
  room text check (room in ('swing', 'scalp', 'rr', 'hype')),   -- OTM results room it counts in; null = not counted
  enabled boolean not null default true,
  started_at timestamptz,                     -- set on the first run; signals older than this are not posted
  last_run_at timestamptz, last_sent_at timestamptz, last_error text
);

create table if not exists public.tf_signals (
  signal_id text primary key,                 -- TradeFlow's id for the signal
  route_id int not null references public.tf_routes (id) on delete cascade,
  code text,                                  -- e.g. SIG-05408
  message_id bigint,                          -- the signal's message in Telegram (replies go under it)
  skipped boolean not null default false,     -- seen but not posted (older than the route, or already over)
  state text, tps_hit int not null default 0, be boolean not null default false, ended boolean not null default false,
  created_at timestamptz not null default now(), updated_at timestamptz not null default now()
);

create table if not exists public.tf_session (
  id int primary key check (id = 1),
  cookie text, login_at timestamptz, login_error text, login_error_at timestamptz
);

alter table public.tf_routes enable row level security;
alter table public.tf_signals enable row level security;
alter table public.tf_session enable row level security;
revoke all on public.tf_routes, public.tf_signals, public.tf_session from anon, authenticated;

-- g_wolf's gold signals -> VIP group, topic Scalping (2572), counted in Scalping Pro's results
insert into public.tf_routes (provider, symbols, tg_chat, tg_topic, room)
select 'g_wolf', '{XAUUSD}', -1003941112920, 2572, 'scalp'
where not exists (select 1 from public.tf_routes where provider = 'g_wolf' and tg_chat = -1003941112920);

create extension if not exists pg_cron;
create extension if not exists pg_net;
select cron.unschedule('otm-tradeflow-forward') where exists (select 1 from cron.job where jobname = 'otm-tradeflow-forward');
select cron.schedule('otm-tradeflow-forward', '30 seconds', $$
  select net.http_post(
    url     := 'https://YOUR-PROJECT.supabase.co/functions/v1/tradeflow-forward',
    headers := jsonb_build_object(
                 'Content-Type', 'application/json',
                 'Authorization', 'Bearer YOUR-ANON-KEY',
                 'x-cron-secret', 'YOUR-CRON-SECRET'),
    body    := '{"action":"run"}'::jsonb,
    timeout_milliseconds := 45000);   -- one run keeps checking for 26 seconds
$$);

-- Check it:  select provider, started_at, last_run_at, last_sent_at, last_error from public.tf_routes;
--            select login_at, login_error, login_error_at from public.tf_session;
-- Pause it:  update public.tf_routes set enabled = false;
-- After changing the password in Supabase secrets, clear the wait:  update public.tf_session set login_error_at = null;

-- kingfkg's BTCUSD and fxedge's NAS100 -> VIP group, topic BTCUSD / NAS100 (360), counted in that room ('hype')
insert into public.tf_routes (provider, symbols, tg_chat, tg_topic, room)
select v.p, v.s::text[], -1003941112920, 360, 'hype'
from (values ('kingfkg', '{BTCUSD}'), ('fxedge', '{NAS100}')) v(p, s)
where not exists (select 1 from public.tf_routes r where r.provider = v.p and r.symbols = v.s::text[]);

-- Switch provider without leaving open trades hanging: accept_new = false stops new signals from that route,
-- while signals it already posted keep getting their TP / SL / closed replies until they end.
alter table public.tf_routes add column if not exists accept_new boolean not null default true;

-- 4 Dec 2026: gold in Scalping PRO switches from g_wolf to mr777 (chosen from TradeFlow-tracked results)
update public.tf_routes set accept_new = false where provider = 'g_wolf' and tg_topic = 2572;
insert into public.tf_routes (provider, symbols, tg_chat, tg_topic, room)
select 'mr777', '{XAUUSD}', -1003941112920, 2572, 'scalp'
where not exists (select 1 from public.tf_routes where provider = 'mr777' and tg_topic = 2572);

-- 4 Dec 2026: NAS100 in BTCUSD / NAS100 switches from fxedge (hardly sends NAS100) to g_wolf
update public.tf_routes set accept_new = false where provider = 'fxedge' and tg_topic = 360 and symbols = '{NAS100}';
insert into public.tf_routes (provider, symbols, tg_chat, tg_topic, room)
select 'g_wolf', '{NAS100}', -1003941112920, 360, 'hype'
where not exists (select 1 from public.tf_routes where provider = 'g_wolf' and tg_topic = 360);

-- 9 Dec 2026: stop forwarding into Scalping PRO (topic 2572). No open signals were left on these routes.
-- Turn it back on:  update public.tf_routes set enabled = true, accept_new = true where provider = 'mr777' and tg_topic = 2572;
update public.tf_routes set enabled = false, accept_new = false where tg_topic = 2572 and room = 'scalp';

-- 12 Dec 2026: the owner stopped forwarding BTCUSD and NAS100 into the BTCUSD / NAS100 topic (360).
update public.tf_routes set enabled = false, accept_new = false where tg_topic = 360 and room = 'hype';
