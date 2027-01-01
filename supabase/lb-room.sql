-- Leaderboard: each member picks the signal room they trade with (Swing, Scalping Pro or High RR),
-- shown next to their name. Run once in the SQL editor (safe to run again).

alter table public.profiles add column if not exists lb_room text;
alter table public.profiles drop constraint if exists profiles_lb_room_check;
alter table public.profiles add constraint profiles_lb_room_check check (lb_room is null or lb_room in ('swing', 'scalping', 'highrr'));
-- members edit profiles through a column list: let them set their own room
grant update (lb_room) on public.profiles to authenticated;

drop function if exists public.leaderboard(text, text, boolean);
create function public.leaderboard(p_period text, p_type text default 'live', p_verified boolean default false)
returns table (rank integer, display_name text, trades integer, wins integer, losses integer, net numeric, gross_win numeric,
               gross_loss numeric, streak integer, return_pct numeric, is_me boolean, field_size integer, in_profit integer,
               verified boolean, country text, room text)
language sql stable security definer set search_path = public as $$
  with b as (
    select case p_period
      when 'day'   then date_trunc('day',   now() at time zone 'Asia/Bangkok') at time zone 'Asia/Bangkok'
      when 'week'  then date_trunc('week',  now() at time zone 'Asia/Bangkok') at time zone 'Asia/Bangkok'
      when 'month' then date_trunc('month', now() at time zone 'Asia/Bangkok') at time zone 'Asia/Bangkok'
      else '-infinity'::timestamptz end as t0
  ), t as (
    select tr.user_id, tr.close_time, (tr.profit + tr.commission + tr.swap) as n, tr.source = 'sync' as v
      from trades tr
      join broker_accounts a on a.id = tr.account_id
      join profiles p on p.id = tr.user_id
     where p.status = 'approved' and p.leaderboard_opt_in
       and a.account_type = p_type
       and tr.close_time >= (select t0 from b)
       and (not p_verified or tr.source = 'sync')
  ), agg as (
    select user_id, count(*)::int as trades,
           (count(*) filter (where n > 0))::int as wins, (count(*) filter (where n < 0))::int as losses,
           sum(n) as net, coalesce(sum(n) filter (where n > 0), 0) as gross_win,
           coalesce(-sum(n) filter (where n < 0), 0) as gross_loss,
           bool_and(v) as verified,
           count(*) over () as field_size
      from t group by user_id
  ), ord as (
    select user_id, n, row_number() over (partition by user_id order by close_time desc) as rn from t
  ), stk as (
    select user_id, coalesce(min(rn) filter (where n <= 0), max(rn) + 1) - 1 as streak from ord group by user_id
  ), bal as (
    select user_id, sum(start_balance) as start_balance from broker_accounts
     where account_type = p_type and (not p_verified or metaapi_id is not null) group by user_id
  ), ranked as (
    select (row_number() over (order by agg.net desc, agg.trades))::int as rank,
           coalesce(nullif(trim(p.leaderboard_name), ''), split_part(p.full_name, ' ', 1)) as display_name,
           agg.trades, agg.wins, agg.losses, round(agg.net, 2) as net, round(agg.gross_win, 2) as gross_win,
           round(agg.gross_loss, 2) as gross_loss, stk.streak::int as streak,
           case when coalesce(bal.start_balance, 0) > 0 then round(agg.net / bal.start_balance * 100, 2) end as return_pct,
           agg.user_id = auth.uid() as is_me, agg.field_size::int as field_size,
           (count(*) over ())::int as in_profit, agg.verified, p.country, p.lb_room as room
      from agg
      join profiles p on p.id = agg.user_id
      join stk on stk.user_id = agg.user_id
      left join bal on bal.user_id = agg.user_id
     where agg.net > 0
  )
  select * from ranked where rank <= 20 or is_me order by rank;
$$;
revoke execute on function public.leaderboard(text, text, boolean) from public, anon;
grant execute on function public.leaderboard(text, text, boolean) to authenticated;
