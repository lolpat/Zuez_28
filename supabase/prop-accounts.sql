-- Prop firm challenge tracker (portal page "Prop Firm"): each member's prop accounts with the firm's rules,
-- today's starting balance, current balance, losses today, and a small daily log. Members see and edit only their own.
-- Run once in the SQL editor. Safe to run again.
create table if not exists public.prop_accounts (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null default auth.uid() references auth.users(id) on delete cascade,
  firm        text not null,                       -- "FundedNext", "FTMO", ...
  program     text not null default '',            -- "Stellar 2-Step"
  label       text not null default '',            -- the member's own name for it (login number etc.)
  size        numeric(14, 2) not null check (size > 0),
  phase       text not null default 'p1' check (phase in ('p1', 'p2', 'funded')),
  target1_pct numeric(5, 2) not null default 8,    -- phase 1 target
  target2_pct numeric(5, 2) not null default 5,    -- phase 2 target
  daily_pct   numeric(5, 2) not null default 5,    -- daily loss limit, % of the starting size
  max_pct     numeric(5, 2) not null default 10,   -- max loss, static, % of the starting size
  min_days    int not null default 0,              -- minimum trading days per phase
  risk_cap_pct numeric(5, 2) not null default 3,   -- funded "max risk at any time"
  phase_start numeric(14, 2),                      -- balance when this phase started (defaults to size)
  balance     numeric(14, 2) not null,             -- current balance / equity the member last entered
  day         date,                                -- the prop firm's trading day of day_start
  day_start   numeric(14, 2),                      -- balance at the start of that day
  losses_today int not null default 0,
  trades_today int not null default 0,
  log         jsonb not null default '[]'::jsonb,  -- [{ "d": "2026-12-03", "bal": 25120.5, "trades": 2, "losses": 1 }]
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);
create index if not exists prop_accounts_user on public.prop_accounts (user_id);
alter table public.prop_accounts enable row level security;
drop policy if exists prop_own on public.prop_accounts;
create policy prop_own on public.prop_accounts for all using (user_id = auth.uid()) with check (user_id = auth.uid());
grant select, insert, update, delete on public.prop_accounts to authenticated;
revoke all on public.prop_accounts from anon;

-- 8 Dec 2026: one-step futures programs (AlphaFunded Futures One-Step Flex and similar)
--   dd_mode 'eod_lock': max loss trails the best end-of-day balance and locks at the starting balance
--   consistency_pct: evaluation rule, best day's profit at most this % of the phase's total profit (0 = none)
--   market 'futures': next size in micro gold contracts; max_micro = the firm's contract limit (0 = none)
--   a one-step program has target2_pct = 0 and goes from phase 1 straight to funded
alter table public.prop_accounts add column if not exists dd_mode text not null default 'static' check (dd_mode in ('static', 'eod_lock'));
alter table public.prop_accounts add column if not exists consistency_pct numeric(5, 2) not null default 0;
alter table public.prop_accounts add column if not exists market text not null default 'cfd' check (market in ('cfd', 'futures'));
alter table public.prop_accounts add column if not exists max_micro int not null default 0;
