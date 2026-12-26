# Connect your agent to the right tools

For live replies, follow the channel guides for [WasenderAPI](../channels/whatsapp/README.md), [ConnectSafely](../channels/linkedin/README.md) or [email](../channels/email/README.md). Each guide covers the incoming event, account permissions and reply path.

The optional tools below let you try memory, read a linked device or prepare drafts independently. Start with a fictional question in the [sandbox](../sandbox/README.md). Ask the bot to show which source supports its answer.

[Start setup](../SETUP-PROMPT.md) · [How messages travel](../architecture/README.md) · [Memory guide](../memory/README.md)

## Pick a connection

| I want to… | Start here | First check |
| --- | --- | --- |
| Answer from approved notes | [Isolinear Memory](https://github.com/Kian-hdr/isolinear-memory) | Find a fact and reopen its exact source in a fresh session. |
| Review and link Markdown notes | [Obsidian](https://help.obsidian.md/vault) and [Star View](https://github.com/Kian-hdr/star-view) | Follow a link from a role to the policy it uses. |
| Preview Markdown in Finder on Mac | [Glancemark](https://github.com/Kian-hdr/glancemark) | Select a note and press Space to review it locally. |
| Read a linked WhatsApp account | [WhatsApp MCP](https://github.com/Kian-hdr/whatsapp-mcp) | Check pairing with writes disabled. |
| Track LinkedIn relationships and drafts | [LinkedIn Copilot MCP Community Edition](https://github.com/Kian-hdr/linkedin-copilot-mcp-community) | Inspect the local server before connecting an account. |
| Receive Gmail changes | [Gmail push notifications](https://developers.google.com/workspace/gmail/api/guides/push) | Resolve a test notification to the correct message and thread. |
| Look up scanned postal mail | [Postscan MCP](https://github.com/Kian-hdr/postscan-mcp) | Optional for eligible POSTSCAN users. Check a test letter against the original PDF before relying on the text. |

These projects have separate installers and permissions. Choose only the capabilities your bot needs. A successful connection proves the agent can reach a tool. Test each provider operation separately.

## What connects to what?

```mermaid
flowchart LR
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

A webhook tells the receiver that something happened. A connector lets a bot read the details or request an action. Model Context Protocol (MCP) gives agents a common way to discover and call those tools. Installing an MCP server alone leaves event delivery and permission to send as separate setup steps.

## Connect the agent

1. **Choose where the agent runs.** A local agent can launch a process over standard input and output (stdio) or reach a local HTTP service. A hosted agent needs a supported connection it can reach from its own runtime.
2. **Choose a client.** [Codex](https://developers.openai.com/codex/mcp/) and [Claude Code](https://code.claude.com/docs/en/mcp) document both local options. For Grok Bot, check the bot’s available connectors and action permissions. The [xAI remote MCP API](https://docs.x.ai/developers/tools/remote-mcp) documents a separate developer route. Verify the actual bot’s tool list before depending on it.
3. **Limit access.** Keep credentials in private client settings or a secret manager. Bind one test account and the smallest approved memory folder. A hosted bot cannot reach your laptop through its own `127.0.0.1`. Keep local services private. If remote access is unavailable, give the bot a reviewed, dated set of permitted facts and test how it handles expired facts.
4. **Check the result.** Reconnect, inspect available tools and resources, and verify the expected account. Confirm the bot can read its test fixture and has no permission to send. Repeat from the runtime that will handle events.

## Try an alternative connection

### WhatsApp

[Generate PERSONA.md from your own outgoing messages](../roles/voice/README.md) and give the cloud bot your approved style rules. The live [WhatsApp connector](../channels/whatsapp/README.md) handles notifications and replies.

Follow the [local setup guide](https://github.com/Kian-hdr/whatsapp-mcp/blob/main/docs/Setup.md) on macOS or Linux. Build the server, start it with `-read-only`, pair your phone under **Linked devices**, then add the Streamable HTTP endpoint to your local client. Call `connection_status` and read one test chat you control. The local archive can have gaps. This unofficial linked device depends on the running host.

For a custom voice, follow the [persona guide](https://github.com/Kian-hdr/whatsapp-mcp/blob/main/docs/Personas.md). Save a private `PERSONA.md` outside the checkout. Grant the intended client a separate profile connection and check `whatsapp-persona://authorized/selected`. The profile connection exposes no messaging tools. [WhatsApp setup](../channels/whatsapp/README.md)

### LinkedIn

Follow the [community quick start](https://github.com/Kian-hdr/linkedin-copilot-mcp-community#quick-start). Use Node.js 24.13 or newer, run the synthetic tests, and register the local stdio server. Call `copilot_get_status` and `linkedin_get_connection_status`. Expect `not_configured` before account setup.

[Account access](https://github.com/Kian-hdr/linkedin-copilot-mcp-community/blob/main/docs/Account_Setup.md) depends on approval, eligibility and consent. Verify coverage before using imported messages. Keep replies in the draft outbox for human review. The community release lacks automatic DM delivery and a webhook subscription. [LinkedIn setup](../channels/linkedin/README.md)

### Email

For Gmail, select an authorized mailbox and follow the [push guide](https://developers.google.com/workspace/gmail/api/guides/push). Create a Pub/Sub topic, give Gmail publish access and connect a subscription to your receiver. Save the initial watch history ID and expiration. On a notification, read changes since the last stored ID, queue each new message once and advance the checkpoint after durable storage. Renew the watch before expiry.

Test with a mailbox you control. Confirm one event yields one local proposal. [Creating a Gmail draft](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.drafts/create) writes to the mailbox and requires separate permission. [Email setup](../channels/email/README.md)

## Check the whole path

In the sandbox, replay the same fictional event twice. Expect one owner, one proposed action, a source reference and zero deliveries. Then disconnect the memory source and ask a question that requires it. Confirm the bot reports the missing evidence and holds the answer. [Diagnose a failed check](../troubleshooting/README.md)
