// Local Workers runtime integration. The only outbound service is an in-process stub.
const { Miniflare } = require("miniflare");
const { test } = require("node:test");
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { createHmac } = require("node:crypto");

const config = JSON.parse(readFileSync(__dirname + "/wrangler.jsonc", "utf8"));
const sample = {
  whatsapp: { event: "messages.received", data: { messages: {
    key: { fromMe: false, remoteJid: "fiction@lid", id: "demo-id" }
  } } },
  linkedin: { event: "message.received", data: {
    sender: { id: "visitor" }, account_id: "demo", conversation_id: "demo-thread", id: "demo-id"
  } }
};

for (const channel of Object.keys(sample)) {
  test(channel + " accepts two identical requests and wakes once", async t => {
    const wakes = [];
    const runtime = new Miniflare({
      workers: [{
        name: "example",
        modules: true,
        modulesRoot: __dirname,
        scriptPath: __dirname + "/worker.mjs",
        modulesRules: [{ type: "ESModule", include: ["**/*.mjs"] }],
        compatibilityDate: config.compatibility_date,
        durableObjects: { EVENTS: { className: config.durable_objects.bindings[0].class_name, useSQLite: true } },
        bindings: {
          ...config.vars, CHANNEL: channel, ACCOUNT: "demo", ACTIVE: "true",
          PROVIDER_SECRET: "fictional", ROUTINE_URL: "https://routine.example.invalid/",
          ROUTINE_KEY: "fictional"
        },
        outboundService: async request => {
          wakes.push(await request.json());
          return new Response(null, { status: 200 });
        }
      }]
    });
    t.after(() => runtime.dispose());
    const body = JSON.stringify(sample[channel]);
    const signature = channel === "linkedin"
      ? "sha256=" + createHmac("sha256", "fictional").update(body).digest("hex")
      : "fictional";
    async function post(value) {
      const response = await runtime.dispatchFetch("https://demo.example.invalid/", {
        method: "POST",
        headers: {
          "X-Webhook-Signature": value,
          "X-Webhook-Timestamp": String(Math.floor(Date.now() / 1000))
        }, body
      });
      return response.status;
    }
    assert.equal(await post("incorrect"), 401);
    assert.deepEqual(await Promise.all([post(signature), post(signature)]), [200, 200]);
    for (let i = 0; i < 40 && wakes.length === 0; i++) {
      await new Promise(resolve => setTimeout(resolve, 100));
    }
    await new Promise(resolve => setTimeout(resolve, 300));
    assert.equal(wakes.length, 1);
    assert.equal(wakes[0].message, "demo-id");
  });
}
