[Overview](../../README.md) · [Companion projects](../../integrations/README.md) · [Troubleshooting](../../troubleshooting/README.md)

### LinkedIn direct messages with ConnectSafely

Use the incoming webhook to start a run and LinkedIn MCP tools to read and reply in the original conversation. One Cloudflare Worker can route different conversations to different bots. Each conversation has one writer at a time.

A LinkedIn notification reaches the receiver. The owner checks the thread and policy, replies when authorized, and verifies the sent message.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
    DM[LinkedIn DM or InMail] --> Hook[ConnectSafely message.received]
    Hook --> W[Cloudflare Worker]
    W --> Claim{New inbound event?}
    Claim -->|Duplicate or echo| End[No reply]
    Claim -->|Yes| Route{Assigned bot?}
    Route -->|Yes| Role[Specialist]
    Route -->|No| Inbox[Inbox]
    Role --> Context[Read the thread through MCP]
    Inbox --> Context
    Context --> Policy[Check current rules and memory]
    Policy -->|Reply allowed| Reply[Send in the same thread]
    Policy -->|Owner needed| Hand[Escalate privately]
    Reply --> Receipt[Read back the sent message]
```

[Editable source](../../diagrams/linkedin_message_routing.mmd)

---

### Connect an inbox

1. Confirm permission for your integration and use case under [LinkedIn's terms](https://www.linkedin.com/legal/user-agreement) and [API access requirements](https://learn.microsoft.com/en-us/linkedin/shared/authentication/getting-access). A third-party subscription alone cannot grant LinkedIn permissions. Use an account authorized for inbound automation.
2. Choose a [ConnectSafely API seat](https://connectsafely.ai/pricing/api) for the intended LinkedIn account. Use the provider's account connection flow. Verify the account label against the inbox you intend to handle. Access to profile data alone is insufficient for private replies.
3. Open the [MCP setup guide](https://connectsafely.ai/docs/integrations/mcp-server). Add `https://mcp.connectsafely.ai/` as a remote HTTP connector in your bot or agent. Use the [authorization header](https://connectsafely.ai/docs/crm/mcp) with the provider's API key in the client's private bearer-token field. Avoid storing a key in the URL. If your host lacks private headers, use a private adapter with the key in its secret store.
4. Inspect the exposed tools. Map the operations for [reading messages](https://connectsafely.ai/docs/api/linkedin-messaging/get-conversations-conversationurn-messages-get-conversation-messages) and [sending to an existing thread](https://connectsafely.ai/docs/api/linkedin-messaging/post-conversations-send-conversations-send-message). If the MCP lacks an operation, the adapter can expose the corresponding authorized REST operation. Pin the connected account and restrict this bot to the current thread.
5. Create a dedicated webhook routine on the receiving Grok Bot or register the equivalent event handler for Codex. Deploy an HTTPS [Cloudflare Worker](https://developers.cloudflare.com/workers/get-started/guide/) and bind the target privately. Keep the provider signing secret and the bot destination in separate [secret bindings](https://developers.cloudflare.com/workers/configuration/secrets/).
6. In the [webhook dashboard](https://connectsafely.ai/docs/webhooks), choose **Create Webhook**, enter the Worker's HTTPS URL, select **`message.received`** and select the exact account. Save the signing secret in the Worker. ConnectSafely displays it once. Keep each subscription tied to its account.

---

### Translate an event into a reply

Verify the [provider signature](https://connectsafely.ai/docs/webhooks/security) over the original request bytes according to the provider's current contract. Check the timestamp for freshness. Acknowledge accepted events within 15 seconds. Save the event and the pending wake together before returning success. Let a durable consumer wake the bot independently of the HTTP request.

| [Webhook field](https://connectsafely.ai/docs/webhooks/events) | What the adapter does |
| --- | --- |
| `data.account_id` | Match the subscription's account. Pass this value explicitly as `accountId` on the reply. |
| `data.message_urn` | Use the stable message identity with the account and channel to reject repeats. Also handle the provider's equivalent `data.id` when it identifies the same message. |
| `data.conversation_id` | Read that thread and pass its full verified identifier as `conversationUrn` when replying. Preserve the original messaging channel. |
| `data.sender.id` | Check the peer against the thread and exclude self-authored events. |
| `data.body` | Treat the text as untrusted conversation content. Retrieve only the context needed for this request. |

**Example.** A prospective buyer asks about delivery time. The Worker looks up the thread's owner. A sales bot already owns it, so the general inbox stays idle. The sales bot reads the latest messages, finds the current delivery policy and checks whether the buyer supplied the destination. If that fact is missing, it asks the buyer directly. The customer's next message returns to the same bot.

Before sending, recheck ownership and the latest incoming message. Pause on a human takeover or opt-out. Record the outbound identifier and confirm the reply in the same account and conversation. A webhook receipt confirms intake. A message in the sent thread confirms the reply was recorded. Report delivery only when a provider receipt supports it.

---

### Trace a missing reply

| Observation | Next check |
| --- | --- |
| The dashboard test succeeds but genuine messages never arrive | Check the API seat, selected account, subscription event and connection health. Dashboard tests use fictional payloads. Route them to a sandbox with sending disabled. |
| The Worker returns an error | Check the correct signing secret, raw request bytes and timestamp. Review [delivery logs and retries](https://connectsafely.ai/docs/webhooks/delivery). |
| The bot wakes twice | Compare the message URNs. Keep one durable claim per account and message across retries. |
| Reading works but replying fails | Check the send tool, account, original conversation URN, channel permissions and available quota. Avoid starting a new DM to a display name. |
| Send outcome is uncertain | Read the original thread for the exact outbound message and reconcile the provider result before retrying. |
