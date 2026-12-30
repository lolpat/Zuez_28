// Pure helpers for swing-relay (no network, no database).

// Telegram's webhook secret_token allows only A-Z a-z 0-9 _ -, so it is derived from CRON_SECRET as hex:
// no new secret to keep, and it changes if CRON_SECRET does (then run { action: "setup" } again).
export async function hookSecret(cronSecret) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode("swing-relay:" + cronSecret));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("").slice(0, 48);
}

// service messages (a pin, a new title or photo, a deleted photo, a video chat) are not posts: nothing to copy
const SERVICE = ["pinned_message", "new_chat_title", "new_chat_photo", "delete_chat_photo", "video_chat_started",
  "video_chat_ended", "video_chat_scheduled", "message_auto_delete_timer_changed", "channel_chat_created"];
export const isService = (post) => SERVICE.some((k) => k in post);

// the edit call that brings a copy in line with the edited post (null: nothing a bot can change, e.g. a sticker)
export function editCall(post, dstChat, dstId) {
  if (typeof post.text === "string") {
    return ["editMessageText", { chat_id: dstChat, message_id: dstId, text: post.text, entities: post.entities ?? [], link_preview_options: { is_disabled: true } }];
  }
  if (typeof post.caption === "string") {
    return ["editMessageCaption", { chat_id: dstChat, message_id: dstId, caption: post.caption, caption_entities: post.caption_entities ?? [] }];
  }
  return null;
}

// The results bot (tg-signals) reads the VIP topics, but Telegram never shows a bot's messages to another bot, so the
// copy is handed to tg-signals as the update it would have received had a person posted it in the topic.
// dstTitle keeps the group's name in tg_chats (tg-signals saves the title it is given)
export function resultsUpdate(post, edited, route, dstId, replyDst, srcTitle, dstTitle = null) {
  const msg = {
    message_id: dstId, date: post.date,
    chat: { id: route.dst_chat, type: "supergroup", ...(dstTitle ? { title: dstTitle } : {}) },
    sender_chat: { title: srcTitle ?? post.chat?.title ?? null },
    text: post.text ?? post.caption ?? "",
  };
  if (route.dst_thread) { msg.message_thread_id = route.dst_thread; msg.is_topic_message = true; }
  if (replyDst) msg.reply_to_message = { message_id: replyDst };
  if (edited && post.edit_date) msg.edit_date = post.edit_date;
  return edited ? { edited_message: msg } : { message: msg };
}
