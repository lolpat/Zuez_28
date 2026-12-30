import assert from "node:assert/strict";
import { hookSecret, isService, editCall, resultsUpdate } from "./logic.js";

const s = await hookSecret("abc");
assert.match(s, /^[0-9a-f]{48}$/);
assert.equal(s, await hookSecret("abc"));
assert.notEqual(s, await hookSecret("abd"));

assert.equal(isService({ message_id: 1, pinned_message: {} }), true);
assert.equal(isService({ message_id: 1, text: "XAUUSD BUY" }), false);

assert.deepEqual(editCall({ text: "hi", entities: [{ type: "bold", offset: 0, length: 2 }] }, -100, 7),
  ["editMessageText", { chat_id: -100, message_id: 7, text: "hi", entities: [{ type: "bold", offset: 0, length: 2 }], link_preview_options: { is_disabled: true } }]);
assert.deepEqual(editCall({ caption: "TP1 hit", photo: [] }, -100, 7),
  ["editMessageCaption", { chat_id: -100, message_id: 7, caption: "TP1 hit", caption_entities: [] }]);
assert.equal(editCall({ sticker: {} }, -100, 7), null);

const route = { dst_chat: -1003941112920, dst_thread: 2571 };
const post = { message_id: 5, date: 1798600000, chat: { id: -1004491211383, title: "OTM-Swing" }, caption: "XAUUSD SELL 3928 SL 3970" };
assert.deepEqual(resultsUpdate(post, false, route, 900, null, "OTM-Swing"), { message: {
  message_id: 900, date: 1798600000, chat: { id: -1003941112920, type: "supergroup" }, sender_chat: { title: "OTM-Swing" },
  text: "XAUUSD SELL 3928 SL 3970", message_thread_id: 2571, is_topic_message: true } });
const up = resultsUpdate({ ...post, text: "TP1 HIT", caption: undefined, edit_date: 1798600100 }, true, route, 901, 900, "OTM-Swing");
assert.equal(up.edited_message.reply_to_message.message_id, 900);
assert.equal(up.edited_message.edit_date, 1798600100);
assert.equal(up.edited_message.text, "TP1 HIT");
assert.equal(resultsUpdate(post, false, route, 900, null, "OTM-Swing", "VIP").message.chat.title, "VIP");
assert.equal(resultsUpdate(post, false, { dst_chat: -1, dst_thread: null }, 1, null).message.is_topic_message, undefined);

console.log("swing-relay logic: all tests pass");
