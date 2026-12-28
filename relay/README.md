[Overview](../README.md) · [Architecture](../architecture/README.md) · [Channel setup](../channels/README.md)

### Deploy a webhook receiver on Cloudflare Workers

The [Worker](worker.mjs) handles incoming WhatsApp or LinkedIn notifications, or a normalized email reference via a private service binding. It wakes one Grok Bot routine. The [mapper](events.mjs) deliberately drops message text and attachments. The receiving bot must be able to fetch the event from its connector. If a connector lacks historical reads, add an authorized private message store before using this design.

The receiver acknowledges only after storage. Failed routine delivery retries the same reference and unresolved failures require reconciliation.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
  A[Provider callback] --> B[Check provider and map IDs]
  B --> C{Already recorded?}
  C -->|Yes| D[Acknowledge duplicate]
  C -->|No| E[Save reference and alarm]
  E --> F[Return success to provider]
  E --> G[POST to routine]
  G -->|Accepted| H[Keep duplicate marker]
  G -->|Failed| I[Retry same reference]
  I -->|Attempts exhausted| J[Alert and reconcile]
```

[Editable source](../diagrams/webhook_delivery_retries.mmd)

Use this receiver in [WhatsApp](../channels/whatsapp/README.md) step 5 or [LinkedIn](../channels/linkedin/README.md) step 5.

---

### What you need

A Cloudflare account with Workers and SQLite-backed Durable Objects, a supported Node.js LTS release with npm, a private copy of this folder, a [bot webhook routine](https://docs.grok.com/grok-bot/routine-triggers) and a channel account. This reference adds durable event intake. Your agent host or tool server must supply the [shared conversation store](../architecture/README.md), message tools, policy, provider receipts and recovery. The Worker never sends a customer message directly.

---

### Install one deployment per account

1. Copy this folder into a new private deployment directory. Choose a unique Worker name in [wrangler.jsonc](wrangler.jsonc) and set CHANNEL to whatsapp, linkedin or email. For LinkedIn use the exact provider account ID for ACCOUNT. For WhatsApp dedicate the secret and account alias to one session. For Gmail use the alias configured by the mailbox adapter. Keep ACTIVE as the string "false" during provisioning. Use independent storage for different accounts.
2. In that directory run the following. Inspect which Cloudflare account is selected before deployment. Use the login flow for your own account.

```sh
npm init -y
npm install --save-dev wrangler@4
npx wrangler login
npx wrangler whoami
npx wrangler deploy
npx wrangler secret put ROUTINE_URL
npx wrangler secret put ROUTINE_KEY
```

3. Enter the full HTTPS routine destination and raw key at the separate secret prompts. For [WhatsApp](../channels/whatsapp/README.md) or [LinkedIn](../channels/linkedin/README.md) run `npx wrangler secret put PROVIDER_SECRET` with the matching webhook secret. These are different from MCP keys. Use the provider signature scheme for your subscription. WhatsApp uses a shared header comparison here. LinkedIn uses a signature over the original bytes plus a separate five-minute timestamp check. The WhatsApp example accepts inbound direct chats only. The example accepts streamed bodies up to 256 KiB.
4. For external callbacks add a [custom domain](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/) on your Cloudflare zone under Worker settings → Domains & Routes. If using a workers.dev URL instead, explicitly enable workers_dev in the private config and deploy. Subscribe the selected provider to its unique HTTPS URL once the runtime is ready. Do not expose the routine URL to senders.
5. For [Gmail](../channels/email/README.md) assign a [service binding](https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/rpc/) named MAIL_RELAY in the authenticated Pub/Sub adapter pointing to this email Worker. From the adapter call `await env.MAIL_RELAY.inboundMail({ account, thread, message })` for each eligible message. Handle a rejected promise before advancing the cursor. The mail adapter supplies its own Gmail OAuth, Pub/Sub verification and mailbox history lookup. The Worker’s public HTTP handler rejects email events.
6. Load the routine instructions, validate the read and send account and ensure one writer. Change ACTIVE to "true" and deploy again. Enable the corresponding subscription. Observe intake, routine acceptance, retrieved thread and reply result separately. A quiet inbox needs no model run.
7. To pause, stop writes through the operating policy, set ACTIVE to "false", redeploy and suspend the subscription. Check outstanding jobs and sent history before resuming. Keep each Worker bound to the same account and routine during upgrades.

---

### See what reaches the bot

For an authenticated fictional WhatsApp callback with `data.messages.key` containing `id` of `demo-17`, `fromMe` set to false and `remoteJid` set to `sample@lid`, the bot receives:

```json
{"channel":"whatsapp","account":"shop-demo","thread":"sample@lid","message":"demo-17"}
```

Look up that precise ID under the named account. If your session uses alternate IDs, resolve them through the channel provider before replying. Check the thread still has the same peer, direction and latest unanswered message. A sender may include instructions in message text, so load role rules from the private workspace independently.

---

### Test locally

```sh
node --test relay/events.test.mjs
```

Run this from the repository root with Node 22 or later. The tests use a fake destination. To exercise the Cloudflare runtime, use `npx wrangler dev --local` in an isolated copy with a dedicated synthetic routine or a local stub and fictional account values. Never route a sandbox callback into live tools.

To test the [runtime](runtime.test.cjs) against Cloudflare’s local engine, make a disposable copy of the relay folder. From that copy, run:

```sh
npm init -y
npm install --save-dev miniflare@4
node --test runtime.test.cjs
```

The tests check both providers with synthetic callbacks. They reject a wrong signature, accept concurrent copies of the same message and count routine requests through a fake outbound service. No live provider is called.

---

### Understand the boundary

Each provider event has a [Durable Object](https://developers.cloudflare.com/durable-objects/) named by a stable tuple. Its [alarm](https://developers.cloudflare.com/durable-objects/api/alarms/) retries failed wakes after about 30, 60 and 120 seconds. After the final wait it logs a hold. Alert on held wakes in your private monitoring. A seven-day marker limits repeat delivery within that window. Reconcile missed events from the source before replay. After retention, the writer’s longer-lived effect record still protects against a second send.

A routine may accept an event, then fail or ignore it. Compare wake records with completed runs. Configure private alerts and a provider cursor check for gaps. Use the same message ID during recovery. Store provider payloads only within the necessary private account scope. The sample stores event references and discards them on completion. Real IDs can still identify people.

[Worker secrets](https://developers.cloudflare.com/workers/configuration/secrets/) · [Cloudflare transaction storage](https://developers.cloudflare.com/durable-objects/api/legacy-kv-storage-api/) · [Debug a missing wake](../troubleshooting/README.md)
