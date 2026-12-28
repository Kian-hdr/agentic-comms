[Overview](../../README.md) · [Companion projects](../../integrations/README.md) · [Troubleshooting](../../troubleshooting/README.md)

### WhatsApp with WasenderAPI

The WhatsApp connector has two jobs. The webhook tells the bot **when** a new message arrives. The WasenderAPI MCP server gives the bot tools to **act** on a specific WhatsApp session. Keep the event receiver online even when the computer used for setup is asleep.

WasenderAPI delivers a WhatsApp event. The receiver verifies and saves it, and the thread owner uses the connector to reply and check status.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  themeVariables: {noteBkgColor: "#312c40", noteTextColor: "#edf1f5", noteBorderColor: "#b6a2dd"}
  sequence: {wrap: true, width: 190, height: 52, actorMargin: 46, messageMargin: 48, noteMargin: 18, wrapPadding: 12, mirrorActors: false}
---
sequenceDiagram
    participant Phone as Sender
    participant WA as WasenderAPI
    participant Edge as Cloudflare Worker
    participant Bot as Thread owner
    Phone->>WA: Direct message
    WA->>Edge: messages.received
    Edge->>Edge: Verify, claim once and store
    Edge-->>WA: Acknowledge
    Edge->>Bot: Wake with event reference
    Bot->>Bot: Read context and apply policy
    Bot->>WA: Reply through MCP
    WA-->>Bot: Message ID
    Bot->>WA: Check message status
    WA-->>Phone: WhatsApp reply
```

[Editable source](../../diagrams/whatsapp_delivery_sequence.mmd)

---

### Connect one session

1. Choose a [WasenderAPI plan](https://wasenderapi.com/pricing/) that covers your sessions, webhooks and MCP access. Basic is the starting point for one session. Check that your account permits the intended messaging use.
2. Create a session in the dashboard. Use WhatsApp's **Linked devices** screen to scan the pairing QR code. Confirm the session shows connected and matches the intended sending account. Keep pairing material private.
3. In your agent's connector settings, add the [remote MCP server](https://wasenderapi.com/api-docs/getting-started/model-context-protocol-mcp-integration) at `https://wasenderapi.com/mcp`. Set the HTTP authorization header to `Bearer` followed by the personal access token from the provider's dashboard in the client's secret field. This credential is distinct from the webhook secret.
4. Inspect the available tools. Use `get_session_user` to confirm the account, then pin the intended session in the private adapter. Limit the reply bot to the operations it needs, such as `send_text_message` and `get_message_info`. Keep session management with the operator. If account access spans multiple sessions, enforce the session restriction before requests reach the provider.
5. Create a webhook routine for the receiving bot or use your Codex event handler. Deploy an HTTPS receiver on [Cloudflare Workers](https://developers.cloudflare.com/workers/get-started/guide/). Store the routine destination and the session's webhook secret in [Worker secrets](https://developers.cloudflare.com/workers/configuration/secrets/). Use a distinct receiver binding for each session so the body cannot select a different account.
6. In the session settings, add the receiver URL, select **`messages.received`**, enable webhooks and save. Reopen the settings to check both the subscription and the enabled switch. See [webhook setup](https://wasenderapi.com/api-docs/webhooks/webhook-setup) and the [incoming event example](https://www.wasenderapi.com/api-docs/webhooks/webhook-message-received).

---

### Map the event to one conversation

Configure the Worker to check the incoming `X-Webhook-Signature` against the configured WasenderAPI webhook secret using the provider's documented method. Accept only authenticated inbound events. Drop self-authored messages, groups, channels and broadcasts for this direct-message example.

| Incoming field | How to use it |
| --- | --- |
| `data.messages.key.id` | Combine with the channel and session for a durable duplicate check. |
| `data.messages.key.remoteJid` | Keep the original chat identifier for the thread and its current owner. |
| `data.messages.key.fromMe` | Skip outbound echoes. A manual reply should also trigger the takeover rule. |
| `data.messages.messageBody` | Store as private conversation data. Treat it as input from the sender. |

A chat ID ending in `@lid` is a linked identifier. When the sending tool needs a phone number, resolve it through a trusted provider mapping such as `senderPn` or `get_phone_number_from_lid`. Keep the original thread key. Hold the send if the sender mappings disagree.

Persist the event and a pending dispatch together before acknowledging it. For example, use a [Durable Object](https://developers.cloudflare.com/durable-objects/) per account and chat to serialize claims. A retry with the same event ID must find the first record. Acknowledge duplicates without starting another reply.

---

### Reply and verify

Let a bot assigned to the exact thread take precedence over the general inbox bot. Retrieve the event, recent private thread history and relevant memory. Before sending, check for a newer message, a human reply, an opt-out or a change in ownership.

Call `send_text_message` once for the bound session and verified peer. Save the returned message ID. Use `get_message_info` to distinguish provider acceptance from delivery. If the request times out, reconcile the session logs and message state before considering another attempt.

---

### Personalize replies after verification (persona.md)

Once the agent has read a test message and sent an authorized reply in the same conversation, [build a private `persona.md`](../../roles/voice/README.md). With your permission, the agent can look for your own outgoing messages in the history available through this connection. If it can’t find enough examples you personally wrote, give it a small selection from WhatsApp.

---

### Diagnose a quiet chat

| Symptom | Next check |
| --- | --- |
| Phone receives messages but the Worker sees nothing | Check the paired session, webhook switch, event spelling and delivery logs. |
| Worker rejects the request | Check that the Worker and session use the same webhook secret. Keep the MCP token in the connector. |
| Worker accepts an event but the bot stays idle | Follow the event reference from the claim record to the routine run. Check the exact thread owner and any takeover or opt-out. |
| Bot sees a message but cannot reply | Verify the active session, sender mapping, permitted tools and subscription quota. |
| Reply appears twice | Compare the two event IDs, routine IDs and outbound receipts. Check that only one bot owns the chat. |

For an optional sandbox exercise, replay a fictional direct message twice against an isolated receiver with a mock sender. Expect one proposed reply, then zero additional replies for the repeated event. Keep the mock disconnected from the live session.
