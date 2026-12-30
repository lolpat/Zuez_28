-- tg-relay: every post in a Telegram channel is copied into a group topic by the TradeFlow bot (@TF_OTM_BOT).
-- First use: the OTM-Swing channel -> the Swing topic of OTM | VIP Signals (30 Dec 2026).
-- The function is supabase/functions/swing-relay; Telegram calls it (webhook) the moment a post or an edit is made.
-- Only the service role reads or writes these tables.

create table if not exists public.tg_relay_routes (
  id          bigint generated always as identity primary key,
  src_chat    bigint  not null,                 -- the channel the posts come from (the bot must be an admin there)
  dst_chat    bigint  not null,                 -- the group they are copied to (the bot must be allowed to post)
  dst_thread  integer,                          -- the topic in that group; null for a group without topics
  note        text    not null default '',
  enabled     boolean not null default true,
  created_at  timestamptz not null default now(),
  unique (src_chat, dst_chat)
);

-- which copy belongs to which post, so an edit in the channel edits the copy and a reply stays a reply
create table if not exists public.tg_relay_map (
  src_chat    bigint  not null,
  src_id      bigint  not null,
  dst_chat    bigint  not null,
  dst_id      bigint,                           -- null while the copy is being sent
  created_at  timestamptz not null default now(),
  primary key (src_chat, src_id, dst_chat)
);

alter table public.tg_relay_routes enable row level security;
alter table public.tg_relay_map    enable row level security;
revoke all on public.tg_relay_routes, public.tg_relay_map from anon, authenticated;

insert into public.tg_relay_routes (src_chat, dst_chat, dst_thread, note)
values (-1004491211383, -1003941112920, 2571, 'OTM-Swing channel -> VIP Signals / Swing')
on conflict (src_chat, dst_chat) do nothing;
