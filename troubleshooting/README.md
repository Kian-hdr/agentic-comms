[Overview](../README.md) · [Channels](../channels/README.md) · [Relay](../relay/README.md)

### Troubleshooting a conversation

Start with the last stage you can prove. Use a single provider message ID in a private trace. Keep raw events and customer names out of support tickets. A second live send can make diagnosis harder.

```mermaid
flowchart TD
    A{Provider shows inbound?} -->|No| B[Check account and subscription]
    A -->|Yes| C{Receiver accepted it?}
    C -->|No| D[Inspect callback and status]
    C -->|Yes| E{Routine ran?}
    E -->|No| F[Inspect alarm, limits and filters]
    E -->|Yes| G{Reply recorded?}
    G -->|No| H[Check tools, owner and policy]
    G -->|Yes| I[Compare thread and receipt]
```

---

### Trace a quiet inbox

| Symptom | Check first | Recovery and proof |
|---|---|---|
| Works only with the laptop awake | Which process receives callbacks, runs the agent and serves memory? | Move each required local dependency to an authorized online host. Check the next inbound with the desktop offline. |
| Webhook test works, inbox stays quiet | Actual subscribed account, inbound event and session | Correct the subscription. Match a real incoming provider event to the receiver log. |
| 404 or 405 at the receiver | Deployment, active switch, URL and HTTP method | Select the right account deployment and POST endpoint. A private email binding has no public mail endpoint. |
| 401 or 403 at intake | Provider signing configuration, raw body and clock | Use the provider secret for that subscription. Check the original bytes and timestamp units. Verify a genuine callback succeeds. |
| 413 from the example Worker | Oversize callback | Check size and transfer encoding. Use a bounded streaming adapter for larger payloads. Fetch attachments through the channel tool. |
| 200 but no response | Compare duplicate marker, ignored event type, bot limits and trigger filters | Look up the actual run. Retry only the unresolved wake with its original stable reference. |
| Routine runs without tools | Connector attached to another bot, missing permissions or expired session | Inspect the tools from the routine itself. Reconnect the right account and reread its identity. |
| Reply blocked after successful read | Role authority, suppression, entitlement and send operation | Respect holds. Fix the missing capability and inspect sent history before dispatch. |
| Two bots answer | Competing scheduled responders or a second subscription | Stop the extra writer. Keep the existing thread owner. Deliver the same fictional event twice and inspect the unique effect. |
| Same message repeats after a timeout | Provider accepted before the network failed | Check sent history or a provider receipt. Mark the original action fulfilled if present. Hold ambiguity. |
| Bot replies to itself | Echo, auto-reply or delivery event classified as inbound | Compare sender IDs, outbound IDs and auto-generated headers. Exclude these events at intake. |
| Follow-up starts a fresh conversation | A display name was used as a thread key | Preserve account, original thread and message IDs. Reopen the matching provider thread. |
| Frequent unnecessary escalations | Missing scope, stale policy, weak retrieval or vague thresholds | Replay the case with a fictional fact. Look up the source through the role’s actual tools. Add an example and a counterexample. |
| Bot answers correctly in the wrong voice | Persona attached to the wrong role or channel | Read the active role and persona version in the runtime. Try the same question in two profiles. |
| Bot quotes an old price | Old source outranks the current note | Open the cited passage, check its effective date and recipient, update the index and repeat the query. |
| Expensive quiet periods | Scheduled model checks, echo events, multiple bots or broad routines | Compare wake counts with unique eligible inbound messages. Keep watch renewal and cursor checks in code. |
| Digest contains repeated items | Cursor advanced on generation or failed to persist | Reconcile the digest receipt and store the last included outcome after confirmed acceptance. |

---

### Channel checks

- [WhatsApp](../channels/whatsapp/README.md): check paired session, inbound event selection, same-chat addressing, session key and provider message status. An MCP read and a webhook subscription are separate checks.
- [LinkedIn](../channels/linkedin/README.md): check the API seat, actual connected identity, webhook scope, latest thread and reply permission. Distinguish a test notification from an incoming DM.
- [Gmail](../channels/email/README.md): check watch expiration, Pub/Sub permissions and the saved mailbox cursor. A notification may cover multiple messages. A separate bot mailbox will have different history.

---

### Three receipts answer three questions

A buyer says they never heard back. Trace the same message ID from intake to the channel before the bot decides to retry.


```mermaid
flowchart TD
    A["Provider saw HTTP 200"] --> B{"Stored a new event?"}
    B -->|No| C[Check filters and duplicates]
    B -->|Yes| D["Routine accepted the wake"]
    D --> E{"Did the bot run?"}
    E -->|No| F[Check trigger and limits]
    E -->|Yes| G{"Provider returned a send ID?"}
    G -->|Yes| H[Inspect delivery status]
    G -->|Unknown| I[Compare sent history]
    I -->|Found| J[Save ID and stop]
    I -->|Ambiguous| K[Hold the affected reply]
    classDef check fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef hold fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef ok fill:#ccfbf1,stroke:#0d9488,color:#134e4a
    class A,D check
    class C,F,K hold
    class H,J ok
```

In the example receiver, a 200 can mean an ignored event or duplicate. A successful wake shows the routine accepted the reference. The outbound provider ID is the evidence that the sender submitted a reply. Delivery and read status depend on the channel.

---

### Recover without double sending

Pause only the affected writer. Compare the last accepted inbound ID, the run, the dispatch reservation, the sent folder and the latest human activity. Recover the original event when there is evidence the action never ran. If the provider has already accepted a reply, record that result. Escalate once when an ambiguous delivery cannot be reconciled.

**Private incident note**: time range, account alias, stage, opaque event reference, last confirmed fact, affected version, proposed fix, verification and resume condition. Use synthetic examples when reporting a problem publicly.
