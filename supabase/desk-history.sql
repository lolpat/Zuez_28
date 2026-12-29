-- News Direction history, mirrored from NewsX (29 Dec 2026)
--   desk_signal_log  <- NewsX dailySignalHistory / swingSignalHistory (every closed daily and swing signal, TP/SL, pips)
--   econ_events.result / result_note  <- NewsX events reviewOutcome / reviewText (was the gold view right?)
-- newsx-pull fills both. A line the owner corrects on the page (by_owner / result_by = 'owner') is never overwritten.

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
alter table public.desk_signal_log add column if not exists pips numeric;
alter table public.desk_signal_log alter column entry drop not null;   -- NewsX history keeps date, side, result and pips only
alter table public.desk_signal_log add column if not exists nx_id text;
create unique index if not exists desk_signal_log_nx on public.desk_signal_log (nx_id);
create index if not exists desk_signal_log_open on public.desk_signal_log (kind, opened_at desc);
alter table public.desk_signal_log enable row level security;
drop policy if exists sig_log_read on public.desk_signal_log;
create policy sig_log_read on public.desk_signal_log for select
  using (exists (select 1 from public.profiles p where p.id = auth.uid() and p.status = 'approved'));
drop policy if exists sig_log_write on public.desk_signal_log;
create policy sig_log_write on public.desk_signal_log for all using (public.is_owner(auth.uid())) with check (public.is_owner(auth.uid()));
grant select, insert, update, delete on public.desk_signal_log to authenticated;
revoke all on public.desk_signal_log from anon;

alter table public.econ_events add column if not exists result text check (result in ('', 'win', 'loss'));
alter table public.econ_events add column if not exists result_note text;
alter table public.econ_events add column if not exists result_by text;
