[Overview](../README.md) · [Roles](../roles/README.md) · [Practice](../sandbox/README.md)

### Build a communication policy from memory

A policy answers three questions. What does the sender need? What evidence supports an answer? What may this bot do? Apply the first matching rule in the global controls, then the most specific applicable role rule. A voice profile changes the words, never the decision.

[Prefilled company communications policy](Company_Communications_Template.md) · [Response decision table and visual guide](Response_Routing.md) · [Raw rules for the agent](Response_Decision_Table.json)

[Investor journey](Fundraising.md) · [Automated setup](Fundraising_Setup.md) · [Investor sources](Investor_Research.md) · [Call to follow-up](Investor_Call.md)

---

### Guided interview

Start with the owner's existing authorized memory, including a basic agent memory if that is all they use. Look for repeated choices, published terms and recent corrections. Propose one default at a time with a short reason. Ask for missing decisions during setup. Once configured, apply them autonomously.

| Ask the operator | Suggest from their own knowledge |
|---|---|
| What do you do, and who contacts you? | Rank common requests by role. A hardware founder may need delivery and supplier rules. A solo consultant may need qualification and booking rules. |
| Which accounts and languages go together? | Match each sender identity to a role and a private voice profile. |
| Which answers are safe to share? | Identify current public facts, customer-specific facts and restricted facts. Set a source and expiry for each. |
| What can I commit to? | Extract published price tiers, dates, maximum concessions and terms. A one-off exception is a reason to ask during setup. |
| When is a softer decline useful? | Identify evidence of future fit and whether retaining a contact is allowed. |
| What decisions should reach a human? | Name an owner, channel, urgency and backup for each boundary. Ask when the user wants silence. |
| Do you want a summary? | Offer an on-demand recap or a chosen cadence and time zone. Leave it off by default. |

For sparse memory, ask for three frequent requests, one situation they would always decline and one decision only they can make. Use those to generate five fictional cases. When sources conflict, favor current explicit instructions and authoritative records. Look for another approved source, clarify with the sender or withhold the disputed claim.

---

### Decision tree

Ignore duplicates and respect takeover and opt-outs. A supported answer can be sent, while a missing fact goes to the sender, specialist or decision maker.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
 A[Inbound] --> B{Duplicate or automatic echo?}
 B -->|Yes| C[Ignore]
 B -->|No| D{Opt-out or takeover?}
 D -->|Yes| E[Stop automated replies]
 D -->|No| F{Routine answer supported?}
 F -->|Yes| G[Reply directly]
 F -->|No| H{Missing detail?}
 H -->|Sender knows| I[Ask sender]
 H -->|Specialist knows| J[Consult assigned bot]
 H -->|Human decision required| K[Escalate once]
```

[Editable source](../diagrams/inbound_reply_decision.mmd)

---

### What the owner sees

Sales has a 5% discount limit. A buyer asks for 10% on an eligible order. The bot checks whether there is an approved offer, consults a pricing specialist if useful and sends one private decision request only if the exception still needs a person. While that decision is pending, thread B can keep moving.


Sales holds an exception on one thread while answering another. A one-order approval requires a final check on the original thread.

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
    participant A as Thread A
    participant S as Sales
    participant H as Owner
    participant B as Thread B
    A->>S: Can you offer 10 percent?
    S->>H: Limit is 5. Allow 10 on A?
    Note over A,S: Hold the exception in A
    B->>S: What time do you open?
    S-->>B: Friday at 9
    A->>S: Any news?
    Note over S,H: Update the same case
    H-->>S: Allow 10 for this order
    S->>A: Read latest order and thread
    S-->>A: Confirm approved offer
```

[Editable source](../diagrams/owner_exception_two_threads.mmd)

The operator can **decide one point** or **take control**. A decision allows the bot to continue within the answer. Taking control suspends that writer until the person releases it. Use the private owner channel configured during setup and include only the facts needed for the decision.

| Include | Example |
|---|---|
| Decision | May I offer 10% on this order? |
| Evidence | Eligible order, limit 5%, no applicable promotion |
| Default if declined | Offer the standard 5% |
| Scope | This order and this request only |
| What changed while waiting | The buyer changed quantity, so eligibility needs a fresh check |

#### After the human responds



After a decision or release of takeover, recheck whether the thread was answered and whether the same order and terms still apply.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
    A[Owner response] --> B{Decision or takeover?}
    B -->|Takeover| C[Pause automation on A]
    C -->|Explicit release| D[Reread thread A]
    B -->|Decision| D
    D --> E{Already answered?}
    E -->|Yes| F[Record outcome and stop]
    E -->|No| G{Same order and terms?}
    G -->|Yes| H[Apply decision once]
    G -->|No| I[Reevaluate changed facts]
    classDef hold fill:#3b3225,stroke:#d4b37b,color:#edf1f5
    classDef live fill:#203731,stroke:#7fcbb5,color:#edf1f5
    class C,I hold
    class F,H live
```

[Editable source](../diagrams/human_decision_or_takeover.mmd)

If the owner says “Yes for this buyer,” record an exception on A. If the owner says “From now on all eligible orders over 50 units get 10%,” update the private rule with its start date and eligibility conditions. Keep the two records separate.

#### An order exception is different from a failed send

If the sales tool times out, the bot first checks sent history. Asking for a higher discount or repeating the original message cannot resolve a missing receipt. [Follow delivery recovery](../architecture/README.md#recover-a-missing-event).

---

### Starter table

Customize this table privately. The examples describe fictional businesses. Apply opt-outs, takeover, duplicates and scope limits across all roles.

| Situation | Evidence or condition | Autonomous action | When to involve a person |
|---|---|---|---|
| Duplicate notification | Same account and message ID | Return the existing disposition | Never for a normal retry |
| Automated delivery report | Matches an outgoing message | Update receipt and stop | Repeated failures needing account repair |
| Stop request | Sender explicitly opts out | Record the scope and stop the sequence | Only an unresolved scope dispute |
| Human took over | A person is already responding | Cancel queued automation | Wait for release |
| Existing promise | A prior answer set a deadline | Check current status and keep the commitment if authorized | A new obligation exceeds limits |
| Simple product question | Current shareable source | Answer the actual question first | Sources conflict after lookup |
| Price request | Product, quantity and tier known | Quote approved terms with currency and basis | Custom terms exceed authority |
| Missing location | Multiple branches | Ask which branch in the same thread | No valid service location can be determined |
| Delivery status | Verified customer and matching order | Share the authorized status privately | Identity or ownership stays disputed |
| Discount | Within role limit and eligibility is verified | Apply the published rule | An exception needs a decision |
| Meeting request | Clear purpose and eligible audience | Share the relevant calendar link or available slot | A personal exception is required |
| General pitch | No operational fit | Decline briefly or ignore per preference | A specific relevant exception |
| Applicant matches | Open role and relevant evidence | Route directly to recruiting | Binding offer authority is required |
| Possible future fit | Documented planned need, no opening | Soft decline without promising a future role | User must authorize retention outside policy |
| No foreseeable fit | No matching current or planned role | Firm, respectful decline | Unexpected personal exception |
| Partner | Specific complementary proposal | Route to the matching role and ask for the missing business detail | Terms bind the organization beyond policy |
| Investor | Verified audience and approved public materials | Supply the requested current material | Restricted financial information or commitment |
| Complaint | Known fix and eligible account | Explain the remedy and act within limits | Unresolved dispute or exceptional compensation |
| Attachment | Requested, current and permitted for this recipient | Send the approved version in the existing thread | Rights or audience remain uncertain |
| Recipient requests a different account | Identity switch | Use the approved verification path before sharing | Verification fails and action is still needed |
| Confidential request | Recipient lacks access | Decline disclosure and continue with public facts | A real exception is needed |
| Ambiguous dispatch | Provider timed out after submission | Read sent history and hold a repeat | Evidence cannot resolve the outcome |
| Automated reply or bounce | Machine-generated message | Record, suppress loops and route any legitimate redirect | Account repair needs human action |
| Unknown topic | No direct rule | Retrieve allowed facts, ask a targeted question or consult another bot | Every permitted route is exhausted |

---

### Example: a job inquiry

A verified current opening leads to recruiting. A documented future fit supports a soft decline, verified absence of fit supports a firm decline, and uncertainty calls for research.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
 A[Applicant] --> B{Current opening fits?}
 B -->|Yes| C[Route to recruiting]
 B -->|Unknown| G[Check with recruiting]
 B -->|Verified no opening| D{Documented future need?}
 D -->|Yes| E[Soft decline]
 D -->|Confirmed no fit| F[Firm decline]
 D -->|Unknown| G[Check with recruiting]
```

[Editable source](../diagrams/application_fit_outcomes.mmd)

- **Soft**: “Thanks for reaching out. We don’t have an opening right now. You’re welcome to check our careers page later this year.”
- **Firm**: “Thanks for reaching out. We don’t hire for this kind of work, so we’ll pass. I wish you well with your search.”

---

### Turn the table into a skill

Give the role the [policy skill](../skills/communication-policy/SKILL.md). For each private rule record a name, trigger, required evidence, permitted action, stop condition, bot owner, example and counterexample. Put the most specific cases first. Store the fact source, revision and audience beside the rule. Use [the editable example](../sandbox/policy.json) to exercise a small subset.

On escalation, send the human one private note with the question, relevant evidence, rule that ran out and a proposed decision. Avoid forwarding unrelated history. Reuse the same unresolved case ID for follow-ups. If the owner supplies an ongoing rule, update private policy with its effective date. A reply to a single case applies only to that case unless the owner says otherwise.
