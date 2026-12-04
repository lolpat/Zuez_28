-- TradeFlow stats for every provider, recorded by tradeflow-forward (not from Telegram chat history).
-- 1. tf_all: every TradeFlow signal from every provider, with the result worked out from TradeFlow's CONFIRMED events
--    (a target TradeFlow later revokes does not count). Updated when a signal changes.
-- 2. tf_provider_daily: TradeFlow's own provider stats (90 days, this week, this month), the latest of each day.
-- 3. tf_ranking: each provider per instrument, from tf_all.
--    r      = result in R at the furthest confirmed target (how TradeFlow counts)
--    r_tp1  = result in R if the trade is closed at TP1 (what most members actually take)
-- Only the function (service role) and the owner (SQL editor) read these.

create table if not exists public.tf_all (
  id text primary key, code text, provider text, symbol text, side text,
  entry numeric, sl numeric, tps numeric[],
  state text, tps_hit int not null default 0,
  status text,            -- open, win, loss, be, cancel
  pips numeric,           -- OTM pips (gold 0.10, BTCUSD / NAS100 / US30 10 points)
  r numeric, r_tp1 numeric,
  tf_result_pips numeric, tf_result_r numeric, outcome_label text,
  created_at timestamptz, closed_at timestamptz, events jsonb,
  updated_at timestamptz not null default now()
);
create index if not exists tf_all_provider on public.tf_all (provider, symbol, created_at);

create table if not exists public.tf_provider_daily (
  day date not null, period text not null check (period in ('90d', 'week', 'month')), provider text not null,
  markets text, label text, stats jsonb, updated_at timestamptz not null default now(),
  primary key (day, period, provider)
);

alter table public.tf_all enable row level security;
alter table public.tf_provider_daily enable row level security;
revoke all on public.tf_all, public.tf_provider_daily from anon, authenticated;

create or replace view public.tf_ranking with (security_invoker = true) as
select provider, symbol,
  count(*) filter (where status in ('win', 'loss', 'be'))                      as closed,
  count(*) filter (where status = 'open')                                      as open,
  count(*) filter (where status = 'cancel')                                    as cancelled,
  count(*) filter (where status = 'win')                                       as wins,
  count(*) filter (where status = 'loss')                                      as losses,
  count(*) filter (where status = 'be')                                        as breakevens,
  round(100.0 * count(*) filter (where status = 'win') / nullif(count(*) filter (where status in ('win', 'loss', 'be')), 0)) as win_pct,
  round(sum(r) filter (where status in ('win', 'loss', 'be')), 2)              as net_r,
  round(sum(r_tp1) filter (where status in ('win', 'loss', 'be')), 2)          as net_r_tp1,
  round(avg(r) filter (where status in ('win', 'loss', 'be')), 2)              as avg_r,
  round(sum(pips) filter (where status in ('win', 'loss', 'be')), 1)           as net_pips,
  min(created_at) as since, max(created_at) as last_signal
from public.tf_all where provider is not null
group by provider, symbol;
revoke all on public.tf_ranking from anon, authenticated;

-- See it:  select * from public.tf_ranking where closed >= 10 order by net_r_tp1 desc;
--          select provider, stats->>'net_r_90d', stats->>'win_pct' from public.tf_provider_daily where day = current_date and period = '90d';

-- tf_compare: for each instrument a room copies, every provider over the last 30 days next to the one in use.
-- max_dd_r = the deepest fall from a peak in running R (furthest-target results), oldest trade first.
-- better = has 40+ closed trades and beats the current provider on net R, on net R at TP1 and on max drawdown.
create or replace view public.tf_compare with (security_invoker = true) as
with cur as (
  select distinct unnest(symbols) as symbol, provider as current_provider
  from public.tf_routes where enabled and accept_new
),
t as (
  select a.provider, a.symbol, a.r, a.r_tp1, a.created_at,
         sum(a.r) over (partition by a.provider, a.symbol order by a.created_at rows unbounded preceding) as run
  from public.tf_all a
  where a.status in ('win', 'loss', 'be') and a.created_at > now() - interval '30 days' and a.provider is not null
),
d as (
  select provider, symbol, r, r_tp1, run - greatest(0, max(run) over (partition by provider, symbol order by created_at rows unbounded preceding)) as dd
  from t
),
s as (
  select provider, symbol, count(*) as closed, round(sum(r), 2) as net_r, round(sum(r_tp1), 2) as net_r_tp1,
         round(100.0 * avg((r > 0)::int)) as win_pct, round(least(0, min(dd)), 2) as max_dd_r
  from d group by provider, symbol
)
select s.symbol, c.current_provider, s.provider, s.provider = c.current_provider as in_use,
       s.closed, s.win_pct, s.net_r, s.net_r_tp1, s.max_dd_r,
       (s.provider <> c.current_provider and s.closed >= 40
        and s.net_r > coalesce(k.net_r, -1e9) and s.net_r_tp1 > coalesce(k.net_r_tp1, -1e9) and s.max_dd_r > coalesce(k.max_dd_r, -1e9)) as better
from s join cur c on c.symbol = s.symbol
left join s k on k.provider = c.current_provider and k.symbol = s.symbol;
revoke all on public.tf_compare from anon, authenticated;
-- See it:  select * from public.tf_compare order by symbol, net_r desc;
