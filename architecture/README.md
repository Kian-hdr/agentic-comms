[Overview](../README.md) · [Relay example](../relay/README.md) · [Common failures](../troubleshooting/README.md)

### Follow one message through the system

A sales bot and a founder bot share a LinkedIn account. A buyer asks about a delivery date. Sales owns the thread. The founder bot can retrieve logistics information and return a fact to Sales. Only Sales sends the reply.

The receiver saves one event, the bot reads the current thread and permitted memory, then reserves a reply and records delivery evidence.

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
    participant P as Channel
    participant R as Receiver
    participant L as Event store
    participant B as Sales bot
    participant M as Private memory
    participant T as MCP tools
    P->>R: Push inbound event
    R->>L: Insert account plus message ID
    R-->>P: Acknowledge durable intake
    L->>B: Wake assigned role once
    B->>T: Read current conversation
    B->>M: Look up approved delivery terms
    M-->>B: Fact, scope and date
    B->>L: Reserve reply for latest message
    B->>T: Reply to the same thread
    T-->>B: Provider receipt
    B->>L: Save outcome
```

[Editable source](../diagrams/inbound_event_sequence.mmd)

---

### What each part owns

| Part | Job | Why keep it separate? |
|---|---|---|
| Provider subscription | Publishes changes on a specific account | Receiving an API token alone does not enable notifications |
| Receiver or transceiver | Checks the provider, recognizes inbound messages and maps IDs | Filters echoes, retries and unsupported events before spending credits |
| Cloudflare Worker | Runs the receiver near the provider, routes references to the right routine | The owner’s computer can sleep |
| Event store | Remembers arrivals, the current owner and prior effects | A restart cannot erase a previous send |
| Bot routine | Starts a turn on demand and applies role instructions | Many specialists can share one inbox |
| Policy skill | Chooses reply, clarification, transfer, silence or escalation | The same voice can operate under different authority |
| Memory engine | Locates relevant facts and source notes | A bot can check a fact without asking its owner |
| MCP server or API client | Exposes read and write operations to the bot | Swap transports while keeping policy and conversation state |
| Transmitter | Issues the actual reply and records its provider result | A draft, wake or HTTP acceptance alone cannot show delivery |

---

### Event contract

Example after provider validation. Keep real identifiers in private infrastructure.

```json
{
  "channel": "whatsapp",
  "account": "store-demo",
  "thread": "chat-demo",
  "message": "question-17"
}
```

The receiver knows which account its subscription belongs to. It constructs this envelope from verified fields. The bot resolves the message and any later activity through scoped tools. Native email triggers can perform this handoff internally. A single email notification may contain changes for several threads.

---

### Two bots claim the same thread

Sales and Support both see a message about a purchase. An atomic claim allows one writer to proceed. If Support wins, reverse the names in this example. The bot that gets an empty result stops.


Sales wins the thread claim. The shared store refuses Support’s competing claim and prevents a duplicate response reservation.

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
    participant S as Sales
    participant L as Shared store
    participant T as Support
    par Same thread A
      S->>L: Claim A
    and Same thread A
      T->>L: Claim A
    end
    L-->>S: Granted revision 1
    L-->>T: Already owned
    Note over L,T: Support stops
    S->>L: Reserve reply to ID 17
    L-->>S: Granted
    S->>L: Repeat reservation for 17
    L-->>S: Already reserved
```

[Editable source](../diagrams/concurrent_thread_claims.mmd)

A **claim** assigns a thread to a role. A **reservation** protects one outbound action. Two concurrent runs of the same role can both read the existing claim. Only one can reserve the same message. The sample tracks a role and revision. If two bots share a role, give them distinct writer identities in the host or serialize execution for that role.

#### When a thread changes hands

Sales transfers A to Support after learning the order needs repair. The revision is a number that changes with each handoff. A draft can survive in an old bot’s memory, but it no longer carries permission to send.


A pending reply must be resolved before transfer. A new ownership revision authorizes Support and prevents the previous Sales writer from sending.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TB
    A["A · Sales owns revision 1"] --> B{"Reply already reserved?"}
    B -->|Yes| C["Resolve pending send first"]
    B -->|No| D["Transfer ownership to Support"]
    D --> E["A · Support owns revision 2"]
    E --> F["Old Sales run<br/>Revision 1 refused"]
    E --> G["New Support run<br/>Revision 2 allowed"]
    classDef hold fill:#3b3225,color:#edf1f5,stroke:#d4b37b
    classDef ok fill:#203731,color:#edf1f5,stroke:#7fcbb5
    classDef revoked fill:#392b36,color:#edf1f5,stroke:#cf98b4
    class C hold
    class F revoked
    class G,E ok
```

[Editable source](../diagrams/transfer_writer_revision.mmd)

#### Run the ownership example

Try the included SQLite example from the repository root with `python3 -m unittest discover -s architecture`. The test makes two bots compete for one fictional thread, transfers ownership, then races two send reservations.

```python
from architecture.ledger import claim, reserve, record_receipt
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    db = Path(folder) / "sample.sqlite"
    thread = ("email", "shop", "demo-thread")
    revision, = claim(db, thread, "sales")
    if reserve(db, thread, "sales", revision, "incoming-1"):
        # A real adapter would send here and supply the provider ID.
        record_receipt(db, thread, "incoming-1", "fictional-receipt")
    assert not reserve(db, thread, "sales", revision, "incoming-1")
```

The source file architecture/ledger.py handles local ownership and reply reservations. It is designed for processes sharing one local database. Put the operations behind a private service for cloud bots, derive the role from the authenticated caller and check the account scope. The event inbox still needs to track waiting work. A lost response after reservation requires reconciliation before new dispatch.

Use a shared transactional database when several runtimes can touch the same thread. A file in separate agent workspaces cannot arbitrate simultaneous claims. Bind the following operations in a private MCP or service. These operation names describe a contract for your host.

| Operation | Atomic condition and result |
|---|---|
| accept | Insert a unique channel + account + message key. A retry returns the existing record. |
| claim | In a transaction, acquire the channel + account + thread if unassigned or already owned by this role and idle. Issue a run ID and increasing ownership version. |
| transfer | Compare the current version and owner. Assign the new owner, increment the version and revoke the prior run. Pass the reason and next action. |
| prepare | Recheck the version, latest unanswered ID, opt-outs and human activity. Reserve a unique effect for this message and action. |
| finish | Save the provider ID and outcome against that effect. If the result is unclear, mark it uncertain and inspect sent history. |
| release | End active work. Keep the assigned role for follow-ups. Notify the next waiting message in order. |

A thread moves through claim, reservation and delivery. A timeout requires reconciliation, while takeover requires an authorized return.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  state: {padding: 16}
---
stateDiagram-v2
  [*] --> Waiting
  Waiting --> Owned: Claim
  Owned --> Waiting: Transfer before send
  Owned --> Held: Human takeover
  Owned --> Reserved: Reserve reply
  Reserved --> Sent: Provider ID
  Reserved --> Uncertain: Timeout
  Uncertain --> Sent: Matching sent item
  Uncertain --> Held: Cannot establish outcome
  Sent --> [*]
  Held --> Waiting: Authorized resume
```

[Editable source](../diagrams/thread_state_transitions.mmd)

If a second message arrives during drafting, reread the thread. Combine related requests and mark covered IDs in the same transaction. If an earlier writer may already have sent, reconcile before transferring. Never let an expired lease alone authorize another send. When a group conversation is enabled, bind it to the group and its visibility rules, even if the same person has a direct chat.

---

### Recover a missing event

A webhook gives the fast path. A separate program compares the provider's history against saved message IDs. If a webhook was lost while the receiver was unavailable, the program can recover the same reference without asking a model to reread every conversation.


Provider history can recover a missed event. Already-sent replies are skipped, and an ambiguous send is reconciled or held.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
    A[Push notification] --> C{Message recorded?}
    B[Compare provider history] --> C
    C -->|No| D[Store event once]
    C -->|Yes| E{Reply state?}
    D --> F[Wake thread owner]
    E -->|Sent| G[Skip]
    E -->|Wake missed| F
    E -->|Send unclear| H[Read sent history]
    H -->|Match| I[Save receipt]
    H -->|Unresolved| J[Hold this send]
    classDef safe fill:#203731,stroke:#7fcbb5,color:#edf1f5
    classDef gap fill:#3b3225,stroke:#d4b37b,color:#edf1f5
    class G,I safe
    class H,J gap
```

[Editable source](../diagrams/missing_event_recovery.mmd)

**Example:** Gmail reports a history change while the webhook endpoint is down. On recovery, [the adapter](../channels/email/README.md) lists changes after the last stored cursor. It finds four message IDs. Three already have receipts. Only the fourth needs a new model run, provided no human has answered.

---

### Why use both push and recovery?

A recurring model prompt loads instructions even when an inbox is empty. A webhook can discard unrelated events before the model starts. A delayed callback or revoked subscription can still leave a gap. Use a lightweight cursor check, provider replay or a delivery retry to recover missing references. Wake a model only for eligible work. A timed reminder can handle a promised follow-up without repeatedly reading the inbox.

For an optional digest, read resolved outcomes since the last successful digest. Group decisions, unresolved cases and unusual events. Save the last included event ID after delivery. A digest job never claims or answers the underlying thread.

---

### Choose the right trigger for each job

The same bot might answer a question now, remember to follow up tomorrow and prepare a Friday summary. These jobs need different triggers.


New messages wake their owner. Agreed reminders recheck timing and permission, while requested digests summarize completed outcomes.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
    A{What starts the work?} -->|Inbound| B[Webhook]
    A -->|A promised date| C[One-time reminder]
    A -->|Digest requested| D[Scheduled summary]
    B --> E[Resume thread owner]
    C --> F{Still waiting on sender?}
    F -->|No| G[Cancel reminder]
    F -->|Yes| H[Recheck permission and timing]
    H -->|Allowed| E
    H -->|Suppressed| G
    D --> I[Read completed outcomes]
    I --> J[Send private digest]
    classDef push fill:#203731,stroke:#7fcbb5,color:#edf1f5
    classDef clock fill:#3b3225,stroke:#d4b37b,color:#edf1f5
    classDef digest fill:#312c40,stroke:#b6a2dd,color:#edf1f5
    class B,E push
    class C,F,H clock
    class D,I,J digest
```

[Editable source](../diagrams/webhook_reminder_or_digest.mmd)

For example, the buyer asks to be contacted on Friday and then places the order on Wednesday. Cancel the Friday sales reminder as soon as the order is confirmed. A digest, if enabled, can still include the successful order.

---

### How to recognize success

Track arrival, durable acceptance, wake, first tool read, dispatch and provider receipt separately. Compare the same time zone and use percentiles for a busy inbox. Count repeat events, repeated replies, uncertain sends and unanswered threads separately. Compare idle model runs and cost before and after switching sources.

The owner reports repeated live use on all three channels with Grok Bot and Codex. The portable examples illustrate the contracts without copying account-specific deployments. A fresh installation has its own provider permissions and limits. [Practice the decision](../sandbox/README.md) or [inspect a failure](../troubleshooting/README.md).
