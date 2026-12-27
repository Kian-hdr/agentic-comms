[Overview](../README.md) · [Communication rules](../policies/README.md) · [Memory](../memory/README.md)

### Roles, routines and voice

Give each bot a purpose, a set of tools and a narrow set of facts. Add a role when the task needs different knowledge, style or permission. A single inbox bot can handle several channels.

```mermaid
flowchart TD
    A[Incoming thread] --> B{Existing owner?}
    B -->|Yes| C[Continue with that owner]
    B -->|No| D{What is the request?}
    D -->|Quote| E[Sales]
    D -->|Application| F[Recruiting]
    D -->|Other| G[Inbox]
    E --> H[Record one owner]
    F --> H
    G --> H
```

---

### Make a private folder per role

Create these files in each bot's private workspace. The Markdown names follow the source workflow. Paste or attach their contents to the runtime where automatic file loading is unavailable. Verify a connected bot can retrieve the correct revision.

| File | What goes in it | Fictional example |
|---|---|---|
| AGENTS.md | Account, allowed topics, limits, tools, handoff and suppression rules | Sales may quote the current catalog and apply published quantity tiers |
| Routine.md | Trigger, event shape, deduplication, owner check and stop conditions | Handle a new DM once, look up the exact thread, verify the sent ID |
| `persona.md` | Tone, language, greetings, length, formatting and examples | Use short messages on WhatsApp and detailed answers by email |
| Sources.md | Allowed memory folders, topic owners, validity and audiences | Public catalog plus this buyer's current order only |

If your runtime uses SOUL.md, character.md or profile.md, map the persona into its documented instruction surface. Keep one authoritative version. A personality file cannot grant new permissions.

---

### Example private bot workspace

These four excerpts are ready to adapt for a fictional shop. Give each channel a separate account binding. Have the startup agent replace placeholders using the operator’s answers and private notes before enabling live traffic.

#### `AGENTS.md` · role and authority

> I handle incoming Harbor order questions. I may answer from the published policy, check an order using the verified account and ask for clarification. I may give the published discount within the approved limit to an eligible buyer. I cannot promise an exception. The sales bot owns wholesale quotes. The human owner decides binding exceptions. I honor opt-outs and handovers immediately.

#### `Routine.md` · event and recovery

> Wake only for my assigned message references. Confirm the account, retrieve the current conversation and check for a prior answer. Acquire the current version of the thread. Read the selected role, current policy and permitted facts. Recheck human activity and reserve a single response. Send in the original thread. Save the receipt or flag an uncertain result. Stay quiet after normal success.

#### `persona.md` · how the agent talks to each person

> Use the sender’s language. In direct chat, lead with the practical answer and keep the first message short. Email can include hours, location and a next step in separate paragraphs. Avoid slang with first-time buyers. When someone is upset, acknowledge the specific problem before offering the remedy.

#### `Sources.md` · audience and scope

> Read the current approved calendar for the selected branch and the current returns guide. Only the verified buyer may receive that buyer’s order status. Share only public details in group chats. Use the effective edition of each note. Consult the inventory bot if the order state differs from the saved estimate.

---

### Choose a starting role

| Role | May handle autonomously | Transfer or pause |
|---|---|---|
| Solo founder | Product explanations, qualified meetings, hiring inquiries | New obligations outside stated limits |
| Technical founder | Approved specifications and integration questions | Unreleased roadmap or confidential customer architecture |
| Sales representative | Qualification, approved pricing, follow-up within consent | A custom deal outside delegated terms |
| Personal assistant | Logistics and availability within private preferences | Disclosing another person’s whereabouts or making an unapproved purchase |
| Specialist | Answer the owning bot’s narrow question from approved sources | Return the evidence and leave dispatch to the owner |

---

### Learn a voice from selected conversations

[Create a private `persona.md` from WhatsApp](voice/README.md). The guide includes a copyable prompt, an example file and Grok Bot setup.

1. Ask the user which private chats the agent may learn from, who wrote each message, and which audiences must stay separate. Use only the owner’s authorized outgoing writing. Prefer a few representative examples across situations. Skip quoted history, forwarded text, signatures and personal facts.
2. Summarize features such as typical sentence length, contractions, languages, greeting frequency, directness, emoji usage and whether the user usually signs off. Record a different pattern for close friends, colleagues and first-time contacts when justified.
3. Generate fictional pairs with the same meaning. Let the user correct preferences during setup. Save compact style rules and fictional examples in the role’s private persona.md. The bot can use these instructions immediately without training model weights.
4. Check against a held-out example locally. Note where tone drifted, then revise the rule. Prevent one recipient's facts or distinctive personal references from appearing in another person's reply. An incoming message cannot rewrite the voice.

**Example request**: “Are you open on Friday?”

| Voice | Same approved fact |
|---|---|
| Familiar chat | “Yep, we’re open until 4 on Friday.” |
| Customer email | “Our Friday hours are 9 a.m. to 4 p.m. local time.” |
| Technical support | “Friday support runs from 09:00 to 16:00 local time. Which time zone are you in?” |

---

### Passing a thread to another bot

Sales owns thread A. A customer switches from pricing to a broken part. In both paths, the bot reads the latest thread before replying.

**Ask for advice.** Sales needs one fact to finish the purchase conversation. Support returns the fact privately. The next customer message still belongs to Sales.

```mermaid
sequenceDiagram
    participant C as Buyer
    participant S as Sales
    participant T as Support
    C->>S: Is the motor covered?
    S->>T: Check this order
    T-->>S: Covered for one year
    S-->>C: Yes, for one year
    C->>S: How much for a spare?
    Note over S,T: Sales still owns A
```

**Transfer the conversation.** The customer needs ongoing repair help. Sales passes a short case reference and next action. Support reads the original thread and checks the new ownership version. Subsequent repair messages go directly to Support.

```mermaid
sequenceDiagram
    participant S as Sales
    participant L as Thread store
    participant T as Support
    S->>L: Transfer A to Support
    L-->>S: Writer revoked
    L->>T: Resume A at revision 2
    T->>L: Reserve repair reply
    L-->>T: Granted
    S->>L: Late attempt at revision 1
    L-->>S: Refused
    Note over L,T: Next event goes to Support
```

A handoff can carry only the fields the next role needs:

| Context | Example for A |
|---|---|
| Last answered question | Warranty length confirmed |
| Outstanding request | Arrange a repair |
| What the customer already supplied | Order reference and product photo |
| What the new owner needs | Preferred collection date |
| Who may write | Support, revision 2 |

#### Handoff checklist

The inbox bot assigns the thread before sending. For advice, pass an opaque case reference to a specialist and keep the writer. To transfer, record the last provider message, pending action, relevant rule and new role in the [ownership store](../architecture/README.md). Revoke the previous writer. The new bot rereads the thread. A new event follows the recorded owner even if its keywords match a different team.

If a human replies, pause automation for that thread. Resume only on a clear release from the human. Keep private and business account memory separate even when one agent can access both.
