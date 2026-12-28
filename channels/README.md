[Overview](../README.md) · [Setup](../setup/README.md) · [Routing](../architecture/README.md)

### Channel directory

| Channel | Wake signal | Read and reply | Conversation key within the account |
|---|---|---|---|
| [WhatsApp](whatsapp/README.md) | WasenderAPI messages.received | WasenderAPI MCP | Original chat JID |
| [LinkedIn](linkedin/README.md) | ConnectSafely message.received | LinkedIn messaging MCP | Conversation URN |
| [Email](email/README.md) | Gmail push via Pub/Sub or a matching native mail trigger | Gmail connector or API | Gmail thread ID |

The webhook is the doorbell. A transceiver can receive and transmit. A transmitter sends a reply. An MCP server can expose both, or just one direction. Check what the authorized account actually exposes.

---

### Three ways to wake the same team

Each path has a different way to find the conversation. The receiver reduces the result to an account, thread and message reference. For WhatsApp and LinkedIn the example uses a separate Worker deployment per connected account.



WhatsApp, LinkedIn and Gmail supply different identifiers. One receiver verifies new events before routing them to the owning bot.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TB
    A["WhatsApp<br/>WasenderAPI"] --> B["Read chat ID<br/>and message ID"]
    C["LinkedIn<br/>ConnectSafely"] --> D["Read account<br/>and thread ID"]
    E["Gmail<br/>Mailbox watch"] --> F["List changes<br/>since last cursor"]
    B --> G["Worker · Verify and store"]
    D --> G
    F --> G
    G --> H["Route to the bot that owns the thread"]
    classDef wa fill:#203731,stroke:#7fcbb5,color:#edf1f5
    classDef ln fill:#223241,stroke:#80b8de,color:#edf1f5
    classDef mail fill:#3b3225,stroke:#d4b37b,color:#edf1f5
    class A,B wa
    class C,D ln
    class E,F mail
```

[Editable source](../diagrams/channel_intake_identifiers.mmd)

A bot can also wake through a native mailbox trigger. Keep only one active wake path for the same inbox. The [Gmail guide](email/README.md) shows how the native path differs from a mailbox watch.

---

### The same person writes twice

Imagine a buyer emails from a business address, then sends a WhatsApp message from a personal number. The bots can coordinate through an authorized customer record while preserving two separate threads and their audiences.


Match the order and identity before carrying permitted facts between email and WhatsApp. Each conversation retains its own writer.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
    A[Email about an order] --> B[Sales owns email A]
    C[WhatsApp about pickup] --> D[Shop owns chat B]
    B --> E{Verified same order?}
    D --> E
    E -->|Yes| F[Share permitted order facts]
    E -->|No| G[Keep histories separate]
    F --> H[Reply in the requesting thread]
    classDef sales fill:#223241,stroke:#80b8de,color:#edf1f5
    classDef shop fill:#203731,stroke:#7fcbb5,color:#edf1f5
    class A,B sales
    class C,D shop
```

[Editable source](../diagrams/same_person_two_channels.mmd)

A shared name alone cannot establish identity. If the order has already been booked through email, the WhatsApp bot checks the existing booking before it offers another slot. A shared business action needs its own order-level reservation in the host.

---

### Discover another inbox

1. List authorized connectors and available accounts. Ask the owner which accounts belong in this system. Check the provider’s documented inbound event, eligible plans, scopes and permitted use.
2. Pick an event that represents a new inbound message. Record how to distinguish an echo, edit, deletion, delivery notice, group mention and replay. If there is no push trigger, record the limitation. A manual read tool cannot start a bot.
3. Map the account ID, event ID, provider message ID, conversation ID, sender, direction and time. Use stable provider IDs. A display name can change or collide. Include a mailbox or workspace boundary when one connector covers several identities.
4. Map tool names for reading history, fetching attachments, replying in the same thread, verifying the outcome and pausing. Limit each role to the operations it needs. Confirm the selected sender with a read-only identity check.
5. Connect the provider to a dedicated authenticated receiver. Deliver only the minimum event reference to the [bot](../setup/README.md). Keep its account binding in a trusted local or hosted configuration. Store state using the [ownership rules](../architecture/README.md).
6. Document one fictional input and its expected action. Check duplicate delivery, missing context, a human reply and an uncertain send. Record the first real outcome privately. If a provider supplies only acceptance, report that accurately.

---

### Fill in one row per account

| Account alias | Inbound type | Thread field | Assigned bot | Read tool | Reply tool | Receipt source |
|---|---|---|---|---|---|---|
| shop-demo | message | thread_id | Shop | read_thread | reply | sent_history |

These names are illustrative. Discover and save the provider names in your private configuration. For another channel, copy this table to its own guide and add a link in the root README.
