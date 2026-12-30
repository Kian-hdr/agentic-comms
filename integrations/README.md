### Connect your agent to the right tools

For live replies, follow the channel guides for [WasenderAPI](../channels/whatsapp/README.md), [ConnectSafely](../channels/linkedin/README.md) or [email](../channels/email/README.md). Each guide covers the incoming event, account permissions and reply path.

The optional tools below let you try memory, read a linked device or prepare drafts independently. Start with a fictional question in the [sandbox](../sandbox/README.md). Ask the bot to show which source supports its answer.

[Start setup](../SETUP-PROMPT.md) · [How messages travel](../architecture/README.md) · [Memory guide](../memory/README.md)

---

### Pick a connection

| I want to… | Start here | First check |
| --- | --- | --- |
| Ask a Grok Bot from Codex | [Connection tutorial](grokbot/README.md) · [Bridge repository](https://github.com/Kian-hdr/codex-grok-bridge) | Verify an automatic reply in the original chat and exactly one routine run. |
| Answer from approved notes | [Isolinear Memory](https://github.com/Kian-hdr/isolinear-memory) | Find a fact and reopen its exact source in a fresh session. |
| Review and link Markdown notes | [Obsidian](https://help.obsidian.md/vault) and [Star View](https://github.com/Kian-hdr/star-view) | Follow a link from a role to the policy it uses. |
| Preview Markdown in Finder on Mac | [Glancemark](https://github.com/Kian-hdr/glancemark) | Select a note and press Space to review it locally. |
| Receive Gmail changes | [Gmail push notifications](https://developers.google.com/workspace/gmail/api/guides/push) | Resolve a test notification to the correct message and thread. |
| Look up scanned postal mail | [Postscan MCP](https://github.com/Kian-hdr/postscan-mcp) | Optional for eligible POSTSCAN users. Check a test letter against the original PDF before relying on the text. |

These projects have separate installers and permissions. Choose only the capabilities your bot needs. A successful connection proves the agent can reach a tool. Test each provider operation separately.

---

### What connects to what?

A provider event travels through the receiver and queue. The assigned bot uses its connector and approved memory, then checks policy before sending.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
    P[Provider] -->|Webhook or push| R[Receiver]
    R --> Q[Event queue]
    Q --> B[Assigned bot]
    B -->|Read thread| C[Channel connector]
    C -->|API| P
    B -->|Look up facts| M[Approved memory]
    B --> D[Draft and policy check]
    D -->|Review needed| H[Human]
    D -->|Allowed and verified| S[Sender]
    S -->|API| P
```

[Editable source](../diagrams/provider_queue_and_connector.mmd)

A webhook tells the receiver that something happened. A connector lets a bot read the details or request an action. Model Context Protocol (MCP) gives agents a common way to discover and call those tools. Installing an MCP server alone leaves event delivery and permission to send as separate setup steps.

---

### Connect the agent

1. **Choose where the agent runs.** A local agent can launch a process over standard input and output (stdio) or reach a local HTTP service. A hosted agent needs a supported connection it can reach from its own runtime.
2. **Choose a client.** [Codex](https://developers.openai.com/codex/mcp/) and [Claude Code](https://code.claude.com/docs/en/mcp) document both local options. For Grok Bot, check the bot’s available connectors and action permissions. The [xAI remote MCP API](https://docs.x.ai/developers/tools/remote-mcp) documents a separate developer route. Verify the actual bot’s tool list before depending on it.
3. **Limit access.** Keep credentials in private client settings or a secret manager. Bind one test account and the smallest approved memory folder. A hosted bot cannot reach your laptop through its own `127.0.0.1`. Keep local services private. If remote access is unavailable, give the bot a reviewed, dated set of permitted facts and test how it handles expired facts.
4. **Check the result.** Reconnect, inspect available tools and resources, and verify the expected account. Confirm the bot can read its test fixture and has no permission to send. Repeat from the runtime that will handle events.

---

### Set up the channel you use

- **WhatsApp.** Use [WasenderAPI](../channels/whatsapp/README.md) for the webhook and reply tools. After confirming it reads messages and replies in the same chat, [build a writing profile](../roles/voice/README.md) from your own outgoing examples the connection can read.
- **LinkedIn.** Use [ConnectSafely](../channels/linkedin/README.md) for message notifications and same-thread replies.
- **Email.** Use the [Gmail connector or push guide](../channels/email/README.md) and check the intended mailbox and sender.

---

### How to set up webhooks

1. Choose [WhatsApp](../channels/whatsapp/README.md), [LinkedIn](../channels/linkedin/README.md) or [email](../channels/email/README.md). Connect one inbox and confirm the bot can read and reply in a test thread.
2. Deploy the [receiver](../relay/README.md). Register its HTTPS callback in the provider dashboard or configure the channel’s event subscription. Store verification credentials privately.
3. Subscribe to incoming messages. Verify the provider event, save its unique reference and wake the thread owner. Filter outbound echoes before dispatch.
4. Send one test message and replay the same notification. Verify one outbound receipt. If the event never arrives, [check recovery](../architecture/README.md#recover-a-missing-event).

---

### Check the whole path

In the sandbox, replay the same fictional event twice. Expect one owner, one proposed action, a source reference and zero deliveries. Then disconnect the memory source and ask a question that requires it. Confirm the bot reports the missing evidence and holds the answer. [Diagnose a failed check](../troubleshooting/README.md)
