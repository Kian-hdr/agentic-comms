import { DurableObject, WorkerEntrypoint } from "cloudflare:workers";
import { eventKey, normalize, notify } from "./events.mjs";

const bytes = new TextEncoder();
const status = code => new Response(null, { status: code });
const retention = 7 * 86400000;

async function verify(request, raw, env) {
  const signature = request.headers.get("X-Webhook-Signature");
  if (!signature || !env.PROVIDER_SECRET) return false;
  if (env.CHANNEL === "whatsapp") {
    const digest = value => crypto.subtle.digest("SHA-256", bytes.encode(value));
    return crypto.subtle.timingSafeEqual(await digest(signature), await digest(env.PROVIDER_SECRET));
  }
  if (env.CHANNEL !== "linkedin" || !/^sha256=[0-9a-f]{64}$/i.test(signature)) return false;
  const time = Number(request.headers.get("X-Webhook-Timestamp"));
  if (!Number.isSafeInteger(time) || Math.abs(Date.now() - time * 1000) > 300000) return false;
  const key = await crypto.subtle.importKey("raw", bytes.encode(env.PROVIDER_SECRET),
    { name: "HMAC", hash: "SHA-256" }, false, ["verify"]);
  const expected = Uint8Array.from(signature.slice(7).match(/../g), pair => parseInt(pair, 16));
  return crypto.subtle.verify("HMAC", key, expected, raw);
}

async function accept(env, payload) {
  const event = normalize(payload, env.CHANNEL, env.ACCOUNT);
  if (!event) return "ignored";
  const inbox = env.EVENTS.getByName(eventKey(event));
  return inbox.enqueue(event);
}

export default class Receiver extends WorkerEntrypoint {
  async fetch(request) {
    if (this.env.ACTIVE !== "true" || this.env.CHANNEL === "email") return status(404);
    if (request.method !== "POST") return status(405);
    if (!request.body) return status(400);
    const buffer = new Uint8Array(262144);
    let size = 0;
    for await (const chunk of request.body) {
      if (size + chunk.length > buffer.length) return status(413);
      buffer.set(chunk, size);
      size += chunk.length;
    }
    const raw = buffer.subarray(0, size);
    if (!await verify(request, raw, this.env)) return status(401);
    let payload;
    try {
      payload = JSON.parse(new TextDecoder().decode(raw));
    } catch {
      return status(400);
    }
    await accept(this.env, payload);
    return status(200);
  }

  // Cloudflare service binding only. The caller handles Gmail identity and history.
  async inboundMail(data) {
    if (this.env.CHANNEL !== "email" || this.env.ACTIVE !== "true") {
      throw new Error("Mail ingestion unavailable");
    }
    return accept(this.env, { event: "mail.inbound", data });
  }
}

export class EventInbox extends DurableObject {
  async enqueue(event) {
    // Storage calls inside this transaction run before another event can claim it.
    return this.ctx.storage.transaction(async txn => {
      if (await txn.get("entry")) return "duplicate";
      await txn.put("entry", { event, attempts: 0 });
      await txn.setAlarm(Date.now() + 1);
      return "queued";
    });
  }

  async alarm() {
    const storage = this.ctx.storage;
    const entry = await storage.get("entry");
    if (!entry) return;
    if (entry.done) {
      await storage.deleteAll();
      return;
    }
    if (this.env.ACTIVE !== "true" || entry.attempts >= 4 ||
        entry.event.account !== this.env.ACCOUNT || entry.event.channel !== this.env.CHANNEL) {
      console.error("Wake held. Reconcile provider history.", this.ctx.id.toString());
      await storage.put("entry", { done: "held" });
      await storage.setAlarm(Date.now() + retention);
      return;
    }
    entry.attempts++;
    await storage.put("entry", entry);
    await storage.setAlarm(Date.now() + 30000 * 2 ** (entry.attempts - 1));
    try {
      if (await notify(entry.event, this.env)) {
        await storage.put("entry", { done: "accepted" });
        await storage.setAlarm(Date.now() + retention);
      }
    } catch {
      // A lost response may still have started a run. Retry the same reference.
      console.warn("Check bot acceptance before replay.", this.ctx.id.toString());
    }
  }
}
