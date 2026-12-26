import { test } from "node:test";
import assert from "node:assert/strict";
import { eventKey, normalize, notify } from "./events.mjs";

const key = { id: "one", remoteJid: "fiction@lid", fromMe: false };
const wa = value => normalize({
  event: "messages.received", data: { messages: { key: value, messageBody: "hidden" } }
}, "whatsapp", "demo");
const li = { event: "message.received", data: {
  account_id: "demo", sender: { id: "friend" }, id: "m", conversation_id: "t"
} };

test("WhatsApp direct inbound only, no body", () => {
  assert.deepEqual(wa(key), { account:"demo", thread:"fiction@lid", message:"one", channel:"whatsapp" });
  for (const change of [{ fromMe:true }, { remoteJid:"group@g.us" }, { id:"" }, { participant:"p" }]) {
    assert.equal(wa({ ...key, ...change }), null);
  }
});

test("LinkedIn account and message identity", () => {
  assert.equal(normalize(li, "linkedin", "another"), null);
  const entry = normalize(li, "linkedin", "demo");
  assert.equal(entry.message, "m");
  assert.equal(normalize({ ...li, data: { ...li.data, sender: {} } }, "linkedin", "demo"), null);
  assert.notEqual(eventKey(entry), eventKey({ ...entry, account:"another" }));
});

test("email needs a normalized message reference", () => {
  assert.equal(normalize({ historyId: "x" }, "email", "demo"), null);
  const data = { account:"demo", thread:"t", message:"m" };
  assert.equal(normalize({ event:"mail.inbound", data }, "email", "demo").thread, "t");
});

test("a wake is a reference, and failed responses stay unresolved", async () => {
  const env = { ROUTINE_URL:"https://bot.example.invalid/", ROUTINE_KEY:"fiction" };
  const sent = await notify(wa(key), env, async (url, req) => {
    assert.equal(req.redirect, "manual");
    assert.deepEqual(JSON.parse(req.body), wa(key));
    assert.equal(req.headers.Authorization, "Bearer fiction");
    return new Response(null, { status: 200 });
  });
  assert.equal(sent, true);
  assert.equal(await notify(wa(key), env, async () => new Response(null, {status: 500})), false);
  await assert.rejects(notify(wa(key), {...env, ROUTINE_URL:"http://localhost"}));
});
