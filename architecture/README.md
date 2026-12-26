[Overview](../README.md) · [Relay example](../relay/README.md) · [Common failures](../troubleshooting/README.md)

# Follow one message through the system

A sales bot and a founder bot share a LinkedIn account. A buyer asks about a delivery date. Sales owns the thread. The founder bot can retrieve logistics information and return a fact to Sales. Only Sales sends the reply.

```mermaid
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

## What each part owns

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

## Event contract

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

## Prevent two bots answering the same person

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

```mermaid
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

If a second message arrives during drafting, reread the thread. Combine related requests and mark covered IDs in the same transaction. If an earlier writer may already have sent, reconcile before transferring. Never let an expired lease alone authorize another send. When a group conversation is enabled, bind it to the group and its visibility rules, even if the same person has a direct chat.

## Why use both push and recovery?

A recurring model prompt loads instructions even when an inbox is empty. A webhook can discard unrelated events before the model starts. A delayed callback or revoked subscription can still leave a gap. Use a lightweight cursor check, provider replay or a delivery retry to recover missing references. Wake a model only for eligible work. A timed reminder can handle a promised follow-up without repeatedly reading the inbox.

For an optional digest, read resolved outcomes since the last successful digest. Group decisions, unresolved cases and unusual events. Save the last included event ID after delivery. A digest job never claims or answers the underlying thread.

## How to recognize success

Track arrival, durable acceptance, wake, first tool read, dispatch and provider receipt separately. Compare the same time zone and use percentiles for a busy inbox. Count repeat events, repeated replies, uncertain sends and unanswered threads separately. Compare idle model runs and cost before and after switching sources.

The owner reports repeated live use on all three channels with Grok Bot and Codex. The portable examples illustrate the contracts without copying account-specific deployments. A fresh installation has its own provider permissions and limits. [Practice the decision](../sandbox/README.md) or [inspect a failure](../troubleshooting/README.md).
