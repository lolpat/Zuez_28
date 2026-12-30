-- Sign-up with the broker UID only. Run once in the SQL editor, after schema.sql and ib-reports.sql
-- (safe to run again).
--
-- A new member picks their broker and types their client UID at that broker. If that UID is in an IB report
-- someone in the network has uploaded (ib_accounts or ib_rclient), the UID is verified at once, the member is
-- approved, placed under the IB whose report lists them (if they gave no referral code), and every trading account the report lists under that UID is added to their profile. A UID that is
-- not in any report yet stays pending; the next report upload that contains it does the same steps then.
-- Accounts opened later under a verified UID are added whenever a report lists them.
-- Nothing here deletes or edits existing data; it only adds links and accounts and approves pending members.

-- ------------------------------------------------------------------ is this UID in an uploaded IB report?
create or replace function public.uid_in_reports(p_broker text, p_uid text)
returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from ib_accounts where broker = p_broker and user_id = p_uid)
      or exists (select 1 from ib_rclient  where broker = p_broker and user_id = p_uid);
$$;
revoke execute on function public.uid_in_reports(text, text) from public, anon, authenticated;

-- ------------------------------------------------------------------ verify one member's UIDs from the reports
create or replace function public.link_from_reports(p_user uuid)
returns int language plpgsql security definer set search_path = public as $$
declare l record; a record; added int := 0;
begin
  for l in select * from broker_links where user_id = p_user and status in ('pending', 'verified') loop
    if l.status = 'pending' then
      if not public.uid_in_reports(l.broker, l.client_id) then continue; end if;
      update broker_links set status = 'verified', verified_at = now() where id = l.id;
      update profiles set status = 'approved' where id = p_user and status = 'pending';
      -- no referral code at sign-up: they belong under the IB whose report lists them
      update profiles set upline_id = (
          select r.ib_id from (select ib_id from ib_accounts where broker = l.broker and user_id = l.client_id
                               union all select ib_id from ib_rclient where broker = l.broker and user_id = l.client_id) r
          join profiles x on x.id = r.ib_id and x.role in ('ib', 'owner') and x.status = 'approved' limit 1)
       where id = p_user and upline_id is null;
    end if;
    -- every account the reports list under this UID (copy-trading accounts are left out)
    for a in select distinct on (account) account, account_type from ib_accounts
             where broker = l.broker and user_id = l.client_id and coalesce(account_type, '') not ilike '%copy%' loop
      begin
        insert into broker_accounts (user_id, broker, account_number, platform, account_type)
        values (p_user, l.broker, a.account, case when a.account_type ilike '%MT4%' then 'MT4' else 'MT5' end,
                case when a.account_type ilike '%demo%' then 'demo' else 'live' end)
        on conflict (broker, account_number) do nothing;
        if found then added := added + 1; end if;
      exception when others then null;   -- e.g. the 10-account limit: keep the rest
      end;
    end loop;
  end loop;
  return added;
end $$;
revoke execute on function public.link_from_reports(uuid) from public, anon, authenticated;

-- ------------------------------------------------------------------ sign-up: broker + UID
create or replace function public.handle_new_user()
returns trigger language plpgsql security definer set search_path = public as $$
declare
  meta jsonb := coalesce(new.raw_user_meta_data, '{}'::jsonb);
  up uuid;
  bid text := coalesce(meta ->> 'broker', '');
  cid text := upper(trim(coalesce(meta ->> 'client_id', '')));
begin
  select id into up from profiles
   where referral_code = upper(trim(coalesce(meta ->> 'referral_code', '')))
     and role in ('ib', 'owner') and status = 'approved';
  insert into profiles (id, email, full_name, telegram, upline_id, language)
  values (new.id, new.email, coalesce(meta ->> 'full_name', ''),
          coalesce(meta ->> 'telegram', ''), up,
          case when meta ->> 'language' = 'en' then 'en' else 'th' end);
  -- older sign-up form: a trading account number
  if bid in ('vantage', 'puprime', 'vtmarkets') and coalesce(meta ->> 'account_number', '') <> '' then
    insert into broker_accounts (user_id, broker, account_number, platform)
    values (new.id, bid, meta ->> 'account_number',
            case when meta ->> 'platform' = 'MT4' then 'MT4' else 'MT5' end)
    on conflict do nothing;
  end if;
  -- current sign-up form: the client UID at the broker
  if bid in ('vantage', 'puprime', 'vtmarkets') and char_length(cid) between 3 and 40 then
    begin
      insert into broker_links (user_id, broker, client_id) values (new.id, bid, cid);   -- its trigger checks the reports
    exception when unique_violation then null;   -- UID already claimed: the team sorts it out
    end;
  end if;
  return new;
end $$;

-- ------------------------------------------------------------------ a report upload verifies waiting UIDs
create or replace function public.links_after_report()
returns trigger language plpgsql security definer set search_path = public as $$
declare u uuid;
begin
  for u in select distinct l.user_id from broker_links l join new_rows r on r.broker = l.broker and r.user_id = l.client_id
           where l.status in ('pending', 'verified') loop
    perform public.link_from_reports(u);
  end loop;
  return null;
end $$;
revoke execute on function public.links_after_report() from public, anon, authenticated;

drop trigger if exists ib_accounts_links on public.ib_accounts;
create trigger ib_accounts_links after insert on public.ib_accounts
  referencing new table as new_rows for each statement execute function public.links_after_report();
drop trigger if exists ib_rclient_links on public.ib_rclient;
create trigger ib_rclient_links after insert on public.ib_rclient
  referencing new table as new_rows for each statement execute function public.links_after_report();

-- ------------------------------------------------------------------ a member adding a UID later (profile page)
create or replace function public.links_after_insert()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  perform public.link_from_reports(new.user_id);
  return null;
end $$;
revoke execute on function public.links_after_insert() from public, anon, authenticated;
drop trigger if exists broker_links_auto on public.broker_links;
create trigger broker_links_auto after insert on public.broker_links
  for each row execute function public.links_after_insert();
