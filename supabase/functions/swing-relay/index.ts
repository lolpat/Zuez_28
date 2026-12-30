// swing-relay: every post in a Telegram channel is copied into a group topic, the moment it is posted.
// Which channel goes where is in public.tg_relay_routes (first: OTM-Swing -> VIP Signals / Swing).
//
//   - a new post is copied with copyMessage: text, photos, videos, files, with their formatting, without a
//     "forwarded from" line; a reply in the channel is a reply to the matching copy in the group
//   - an edit of a post edits its copy (the text or the caption; a swapped photo is not swapped)
//   - each copy is also handed to tg-signals, so a swing signal and its TP/SL replies count on the results page
//     (Telegram never shows one bot's messages to another bot)
//   - a post deleted in the channel stays in the group: Telegram doesn't tell bots about deletions
//   - an album arrives as separate posts and is copied as separate messages
//
// Telegram calls this function (webhook of the TradeFlow bot, @TF_OTM_BOT, an admin of both chats).
// POST { action: "setup" } with header x-cron-secret: points the bot's webhook here (run once, and after changing
// CRON_SECRET). POST { action: "info" } with the same header: the webhook's state. Neither posts anything.
//
// Secrets (already set for the other functions): TF_BOT_TOKEN (falls back to TG_BOT_TOKEN), CRON_SECRET,
// TG_WEBHOOK_SECRET (to hand copies to tg-signals). SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are provided by Supabase.
import { createClient } from "jsr:@supabase/supabase-js@2";
import { hookSecret, isService, editCall, resultsUpdate } from "./logic.js";

const TG = Deno.env.get("TF_BOT_TOKEN") || Deno.env.get("TG_BOT_TOKEN") || "";
const CRON_SECRET = Deno.env.get("CRON_SECRET") ?? "";
const RESULTS_SECRET = Deno.env.get("TG_WEBHOOK_SECRET") ?? "";
const URL_BASE = Deno.env.get("SUPABASE_URL")!;
const KEY = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const db = createClient(URL_BASE, KEY, { auth: { persistSession: false } });
const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });

async function tg(method: string, body: Record<string, unknown>) {
  const r = await fetch(`https://api.telegram.org/bot${TG}/${method}`, {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  });
  return r.json();
}

async function toResults(update: unknown) {
  if (!RESULTS_SECRET) return;
  try {
    await fetch(`${URL_BASE}/functions/v1/tg-signals`, {
      method: "POST",
      headers: { "Content-Type": "application/json", "X-Telegram-Bot-Api-Secret-Token": RESULTS_SECRET, Authorization: `Bearer ${KEY}` },
      body: JSON.stringify(update),
    });
  } catch (e) { console.error("swing-relay results", e); }
}

async function copyOf(srcChat: number, srcId: number, dstChat: number): Promise<number | null> {
  const { data } = await db.from("tg_relay_map").select("dst_id").eq("src_chat", srcChat).eq("src_id", srcId).eq("dst_chat", dstChat).maybeSingle();
  return data?.dst_id ?? null;
}

async function relay(post: any, edited: boolean) {
  const { data: routes } = await db.from("tg_relay_routes").select("*").eq("src_chat", post.chat.id).eq("enabled", true);
  for (const r of routes ?? []) {
    const { data: g } = await db.from("tg_chats").select("title").eq("chat_id", r.dst_chat).maybeSingle();
    const dstTitle = g?.title ?? null;
    if (!edited) {
      if (isService(post)) continue;
      // claim the post first, so a webhook retry can't copy it twice
      const { error: claim } = await db.from("tg_relay_map").insert({ src_chat: post.chat.id, src_id: post.message_id, dst_chat: r.dst_chat });
      if (claim) continue;
      const replyDst = post.reply_to_message ? await copyOf(post.chat.id, post.reply_to_message.message_id, r.dst_chat) : null;
      const res = await tg("copyMessage", {
        chat_id: r.dst_chat, from_chat_id: post.chat.id, message_id: post.message_id,
        ...(r.dst_thread ? { message_thread_id: r.dst_thread } : {}),
        ...(replyDst ? { reply_parameters: { message_id: replyDst, allow_sending_without_reply: true } } : {}),
      });
      if (!res.ok) {
        console.error("swing-relay copy", post.message_id, res.description);
        await db.from("tg_relay_map").delete().eq("src_chat", post.chat.id).eq("src_id", post.message_id).eq("dst_chat", r.dst_chat);
        continue;
      }
      const dstId = res.result.message_id;
      await db.from("tg_relay_map").update({ dst_id: dstId }).eq("src_chat", post.chat.id).eq("src_id", post.message_id).eq("dst_chat", r.dst_chat);
      await toResults(resultsUpdate(post, false, r, dstId, replyDst, post.chat.title, dstTitle));
    } else {
      const dstId = await copyOf(post.chat.id, post.message_id, r.dst_chat);
      if (!dstId) continue;                                       // posted before the relay started: no copy to edit
      const call = editCall(post, r.dst_chat, dstId);
      if (call) {
        const res = await tg(call[0], call[1]);
        if (!res.ok && !/not modified/i.test(res.description ?? "")) console.error("swing-relay edit", post.message_id, res.description);
      }
      const replyDst = post.reply_to_message ? await copyOf(post.chat.id, post.reply_to_message.message_id, r.dst_chat) : null;
      await toResults(resultsUpdate(post, true, r, dstId, replyDst, post.chat.title, dstTitle));
    }
  }
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return new Response("swing-relay is running");
  if (!TG || !CRON_SECRET) return json({ error: "not-configured" }, 503);

  // the owner's setup calls
  if (req.headers.get("x-cron-secret")) {
    if (req.headers.get("x-cron-secret") !== CRON_SECRET) return json({ error: "forbidden" }, 403);
    const body = await req.json().catch(() => ({}));
    if (body.action === "setup") {
      const r = await tg("setWebhook", {
        url: `${URL_BASE}/functions/v1/swing-relay`, secret_token: await hookSecret(CRON_SECRET),
        allowed_updates: ["channel_post", "edited_channel_post"], drop_pending_updates: true,
      });
      return json({ tag: "relay-setup", ok: r.ok, description: r.description });
    }
    const w = await tg("getWebhookInfo", {});
    return json({ tag: "relay-info", ok: w.ok, here: w.result?.url?.endsWith("/swing-relay") ?? false, pending: w.result?.pending_update_count,
      last_error: w.result?.last_error_message ?? null, last_error_at: w.result?.last_error_date ?? null, allowed: w.result?.allowed_updates });
  }

  // Telegram
  if (req.headers.get("x-telegram-bot-api-secret-token") !== await hookSecret(CRON_SECRET)) return new Response("forbidden", { status: 401 });
  const update = await req.json().catch(() => ({}));
  const post = update.channel_post ?? update.edited_channel_post;
  if (post?.chat?.id) {
    try { await relay(post, !!update.edited_channel_post); } catch (e) { console.error("swing-relay", e); }
  }
  return new Response("ok");                                      // always 200, so Telegram doesn't resend forever
});
