-- Journal section (portal pages Trades, Playbook, Diary): each member's own setups (their playbook),
-- which setup a trade was, a screenshot link per trade, and one diary entry per day (note + pre-trade checklist).
-- Members see and edit only their own rows. Run once in the SQL editor. Safe to run again.
create table if not exists public.journal_setups (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null default auth.uid() references auth.users(id) on delete cascade,
  name        text not null check (length(name) between 1 and 60),
  color       text not null default 'gold',
  market      text not null default '',             -- "XAUUSD", "Forex", ...
  timeframe   text not null default '',             -- "M15 / H1"
  description text not null default '',
  rules       text[] not null default '{}',          -- the entry checklist
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);
create index if not exists journal_setups_user on public.journal_setups (user_id);
alter table public.journal_setups enable row level security;
drop policy if exists setups_own on public.journal_setups;
create policy setups_own on public.journal_setups for all using (user_id = auth.uid()) with check (user_id = auth.uid());
grant select, insert, update, delete on public.journal_setups to authenticated;
revoke all on public.journal_setups from anon;

alter table public.trades add column if not exists setup_id uuid references public.journal_setups(id) on delete set null;
alter table public.trades add column if not exists shot text not null default '';

create table if not exists public.journal_days (
  user_id    uuid not null default auth.uid() references auth.users(id) on delete cascade,
  day        date not null,
  note       text not null default '' check (length(note) <= 4000),
  checks     text[] not null default '{}',
  mood       text not null default '',
  updated_at timestamptz not null default now(),
  primary key (user_id, day)
);
alter table public.journal_days enable row level security;
drop policy if exists days_own on public.journal_days;
create policy days_own on public.journal_days for all using (user_id = auth.uid()) with check (user_id = auth.uid());
grant select, insert, update, delete on public.journal_days to authenticated;
revoke all on public.journal_days from anon;
