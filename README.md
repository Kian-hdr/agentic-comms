<div align="center">

# Agentic Communication System

**Give each conversation one owner, a memory and a way to reply.**

[Start with one prompt](SETUP-PROMPT.md) · [Estimate costs](costs/README.md) · [Find a missing reply](troubleshooting/README.md)

</div>

**Three Grok Bots can share an inbox. Each claims its own conversations.** A buyer asks for a price, an applicant asks about a job and a customer reports a broken part. The bots work in parallel. When the buyer adds “What about 50 units?”, Sales picks up where it left off.

```mermaid
flowchart TB
  W["WhatsApp · LinkedIn · Email"] --> R{"Who owns this thread?"}
  R -->|Claim found| P["Wake its current bot"]
  R -->|No claim| Q["Route by request"]
  Q -->|Quote| A["Sales bot<br/>Claims A"]
  Q -->|Job inquiry| B["Hiring bot<br/>Claims B"]
  Q -->|Repair| C["Support bot<br/>Claims C"]
  A --> A1["A · 50 units?<br/>Sales replies"]
  B --> B1["B · My résumé<br/>Hiring replies"]
  C --> C1["C · Photo attached<br/>Support replies"]
  classDef sales fill:#dbeafe,stroke:#2563eb,color:#172554,stroke-width:2px
  classDef hiring fill:#ede9fe,stroke:#7c3aed,color:#3b0764,stroke-width:2px
  classDef support fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-width:2px
  classDef hub fill:#253047,stroke:#94a3b8,color:#ffffff
  class W,R,Q hub
  classDef done fill:#dcfce7,stroke:#15803d,color:#14532d
  class P done
  class A,A1 sales
  class B,B1 hiring
  class C,C1 support
```

**A, B and C are separate threads in the same account.** Any connected channel can carry all three. An existing claim takes priority over keyword matching. If the buyer in A asks about a job in the middle of a quote, Sales can consult Hiring privately or transfer the thread.

[Follow a claim](#how-a-bot-claims-a-thread) · [Compare triggers](#webhook-or-schedule) · [See escalation rules](#when-does-a-human-step-in)

This MIT template distills a setup its owner has used repeatedly with **Grok Bot and Codex across WhatsApp, LinkedIn and email**. Start with Grok Bot, or have Codex, Claude or another tool-capable agent guide setup.

## Start here

| Message | Webhook | Agent tools |
|---|---|---|
| [WhatsApp](channels/whatsapp/README.md) | WasenderAPI → Cloudflare Worker | WhatsApp MCP |
| [LinkedIn](channels/linkedin/README.md) | ConnectSafely → Cloudflare Worker | LinkedIn messaging MCP |
| [Email](channels/email/README.md) | Connected inbox trigger or Gmail push | Gmail connector or API |

The [three-channel example](costs/README.md) costs **$46 per month on average**, or **$552 per year** at the listed rates. The first month is $156 with annual LinkedIn prepayment. Your existing subscriptions and extra usage change that total.

For a full workspace, pair [Isolinear Memory](https://github.com/Kian-hdr/isolinear-memory) with [Obsidian](https://obsidian.md/) and [Star View](https://github.com/Kian-hdr/star-view). The agent can find a fact in a note while you explore how that note connects to the rest of your knowledge. [Browse the companion tools](integrations/README.md).

Choose **Use this template** to create a private copy, or open a local clone. Paste this into your setup agent with the folder open.

> Read [SETUP-PROMPT.md](SETUP-PROMPT.md) in this project and follow it. Use my existing authorized memory to propose communication rules. Set up the channels I choose and tell me which account steps require me. Use live autonomous replies by default. Keep my personal data in private storage.

For a chat without file access, paste the [full prompt](SETUP-PROMPT.md) and attach the guides it requests. An agent needs a writable workspace or deployment tools to perform installation. Reading this page alone grants no account access.

| I want to… | Open |
|---|---|
| Pick plans and see the monthly, yearly and usage costs | [Subscription guide](costs/README.md) |
| Set up the bot, APIs and MCP tools | [Setup walkthrough](setup/README.md) |
| Connect one inbox | [WhatsApp](channels/whatsapp/README.md) · [LinkedIn](channels/linkedin/README.md) · [Email](channels/email/README.md) |
| Add another channel | [Connector checklist](channels/README.md) |
| See how workers and agents cooperate | [Architecture](architecture/README.md) · [Webhook relay](relay/README.md) |
| Choose who answers and how they sound | [Roles and voice](roles/README.md) · [Policy table](policies/README.md) |
| Give bots context | [Memory bundle](memory/README.md) · [Companion projects](integrations/README.md) |
| Try a policy privately or investigate a missed reply | [Sandbox](sandbox/README.md) · [Troubleshooting](troubleshooting/README.md) |

## What happens after setup?

**A live account is autonomous.** The setup agent learns your preferences, asks where its authority ends and connects the inbox. The bot can reply, ask the sender for details, hand off to another bot or leave a thread alone. Turn on a digest if you want highlights. Request sandbox mode only when you want to inspect fictional replies.

<details>
<summary><strong>Follow a Saturday pickup request from start to finish</strong></summary>

| Stage | Decision |
|---|---|
| Incoming | The WhatsApp receiver records the new message ID and filters a duplicate. |
| Context | The shop bot reads the customer’s order and finds the [approved pickup rule](memory/examples/README.md). |
| Clarification | Two branches exist. The bot asks “Which branch would you like to visit?” |
| Follow-up | The customer says “Harbor.” The same bot retrieves Saturday’s appointment rule. |
| Reply | “Saturday pickup at Harbor is by appointment. What time would suit you?” |
| Verification | The bot checks the sent record and saves the receipt. Booking still requires a confirmed slot. |

</details>

## How a bot claims a thread

The router checks **channel + connected account + thread ID** before it considers the topic. The first message needs a role. A follow-up already has an owner. The bot can finish a run and go idle while its claim stays in the shared store.

```mermaid
sequenceDiagram
    participant A as Buyer
    participant L as Router
    participant S as Sales
    A->>L: How much for 20?
    L->>S: New quote request
    S->>L: Claim thread A
    L-->>S: Sales owns A
    S-->>A: Quote for 20
    Note over L,S: Run ends. Claim stays.
    A->>L: What about 50?
    L->>S: Resume A
    S-->>A: Updated quote for 50
```

**What if two bots race for A?** Both can see the same event. Only one claim succeeds. The other bot stops before dispatch. The winner still reserves the individual reply, because even a single bot can be woken twice. [See the race and handoff](architecture/README.md#two-bots-claim-the-same-thread)

## Webhook or schedule?

One buyer writes at **10:01** and adds a detail at **10:02**. Both systems receive the same traffic. The webhook can start a reply while the customer is still in the chat. The scheduled agent can first see both messages at 10:05.

```mermaid
flowchart TB
  A["10:01 · Blue kit in stock?"] --> W["Webhook<br/>Event arrives"]
  A --> P["Schedule<br/>Last check 10:00"]
  W --> B["10:01 · Sales checks stock"]
  P --> Q["10:01 · Waiting"]
  B --> C["10:02 · I need 50<br/>Sales checks quantity"]
  Q --> D["10:02 · I need 50<br/>Both messages wait"]
  C --> E["10:05 · Idle if done"]
  D --> F["10:05 · Read both<br/>Start first reply"]
  classDef live fill:#ccfbf1,stroke:#0d9488,color:#134e4a,stroke-width:2px
  classDef wait fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
  classDef neutral fill:#253047,stroke:#94a3b8,color:#ffffff
  class W,B,C,E live
  class P,Q,D,F wait
  class A neutral
```

<details>
<summary><strong>See the four-minute wait on a timeline</strong></summary>

```mermaid
gantt
    dateFormat HH:mm:ss
    axisFormat %H:%M
    tickInterval 1minute
    section Webhook
    Question     :milestone, w1, 10:01:00, 0s
    Follow-up    :milestone, w2, 10:02:00, 0s
    section Schedule
    Empty check  :milestone, p0, 10:00:00, 0s
    Wait for next check :crit, wait, 10:01:00, 4m
    Read both    :milestone, p1, 10:05:00, 0s
```

The clock measures time until the agent can start. Provider delivery, model work and sending take additional time.

</details>

| Same inbox | Webhook | Agent scheduled every 5 minutes |
|---|---|---|
| 10:00 · Empty | No model call | Checks the inbox |
| 10:01 · “Do you have the blue kit?” | Sales can answer now | Waits four minutes |
| 10:02 · “I need 50.” | Sales continues with the quantity | Waits three minutes |
| 10:05 | Idle if caught up | Reads both messages together |

### How much AI work does that save?

For **20 eligible messages a day over 30 days**, a five-minute model check starts 8,640 runs. Waking once per message starts 600. That saves **8,040 starts, or 93.1%**, before counting the cost of the actual replies.

```mermaid
xychart-beta
    title "Model starts in 30 days"
    x-axis ["Schedule · 8640", "Webhook · 600"]
    y-axis "Starts" 0 --> 9000
    bar [8640, 600]
```

A lightweight timer can check for missed events without calling the model. Keep that recovery path for dropped notifications. A scheduled digest can summarize completed work on request. Neither needs to run an inbox agent on an empty thread. [Adjust the inputs](costs/README.md) · [See how recovery works](architecture/README.md#recover-a-missing-event)

## When does a human step in?

A customer asks for a discount. Sales has a **5% limit** in the [fictional policy](sandbox/policy.json). The bot can use approved facts, ask the sender for missing information, or get help from another bot. A person sees only a decision that needs their authority or a case the bots cannot resolve.

```mermaid
flowchart TD
    A["Can I get a discount?"] --> B{Enough information?}
    B -->|Missing order ID| C["Ask the customer"]
    B -->|Need a fact| D["Check memory or ask a specialist"]
    B -->|Yes| E{"Eligible order?"}
    C -->|ID supplied| E
    D -->|Evidence found| E
    D -->|Still unresolved| H["Ask the owner once"]
    E -->|No| F["Explain the rule"]
    E -->|Yes| G{"Within 5%?"}
    G -->|Yes| I["Apply the discount"]
    G -->|Exception requested| H
    classDef routine fill:#ccfbf1,color:#134e4a,stroke:#0d9488
    classDef research fill:#dbeafe,color:#172554,stroke:#2563eb
    classDef decision fill:#fef3c7,color:#78350f,stroke:#d97706,stroke-width:2px
    class I,F routine
    class C,D research
    class H decision
```

The owner gets a specific question: **“This order qualifies for 5%. The buyer asked for 10%. May I make a one-time exception?”** Other threads continue. The owner’s answer applies to this case unless they explicitly change the standing policy.

### What happens while the owner decides?

```mermaid
sequenceDiagram
    participant A as Thread A
    participant B as Sales
    participant H as Owner
    A->>B: Can I get 10 percent?
    B->>H: Approve 10 for this order?
    Note over A,B: Only A waits
    A->>B: Any news?
    Note over B,H: Same case, no second alert
    H-->>B: Yes, once
    B->>A: Read the latest messages
    B-->>A: Confirm the exception
```

Sales can continue if the order still qualifies and nobody has already replied. An owner who takes over the conversation must release it before the bot can resume. [See the alternative outcomes](policies/README.md#after-the-human-responds).

<details>
<summary><strong>Try a policy change: a candidate asks about a job</strong></summary>

| What the bot knows | What it does |
|---|---|
| An open role matches | Shares the approved application link |
| There is a documented future need | Declines for now without promising a job |
| The business does not hire for that role | Gives a clear, final decline |
| The candidate asks for a binding offer | Uses the owner’s rule for commitments |

Change the role, evidence or authority in the [policy interview](policies/README.md). Try the result with [fictional messages](sandbox/README.md).

</details>

## Advice, transfer or human takeover?

The difference is **who can send the next message**. A specialist giving advice leaves the existing bot in charge. A transfer changes the writer. A person taking over pauses automated replies for that conversation.

```mermaid
flowchart TD
    A["Sales owns A"] --> B{"Who should reply?"}
    B -->|Advice| C["Support checks<br/>the warranty"]
    B -->|Transfer| D["Support claims A<br/>Sales steps out"]
    B -->|Takeover| E["Human pauses<br/>the bots in A"]
    C --> F["Sales explains<br/>the coverage"]
    D --> G["Support books<br/>the repair"]
    E --> H["Human replies<br/>and releases A"]
    classDef sales fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef tech fill:#ccfbf1,stroke:#0d9488,color:#134e4a
    classDef person fill:#fef3c7,stroke:#d97706,color:#78350f
    class A,F sales
    class C,D,G tech
    class E,H person
```

[Follow a transfer](roles/README.md#passing-a-thread-to-another-bot) · [Trace an escalation and return](policies/README.md#what-the-owner-sees)

## What happens between the webhook and the reply?

This example follows the WhatsApp route. LinkedIn uses its own subscription and MCP tools. Email can use a native trigger or a mailbox adapter. All three need a way to identify the thread, check the bot’s authority and verify what the provider accepted.

```mermaid
flowchart TB
  A[WhatsApp message] --> B[Cloudflare Worker]
  B --> C{New inbound ID?}
  C -->|Duplicate or echo| D[Stop before AI]
  C -->|New| E[Store event and wake owner]
  E --> F[Read latest chat through MCP]
  F --> G[Check facts and permissions]
  G --> H[Reserve one reply]
  H --> I[Send through WhatsApp MCP]
  I --> J[Save provider message ID]
  classDef infra fill:#dbeafe,stroke:#2563eb,color:#172554
  classDef bot fill:#ede9fe,stroke:#7c3aed,color:#3b0764
  classDef done fill:#ccfbf1,stroke:#0d9488,color:#134e4a
  class B,C,E infra
  class F,G,H bot
  class I,J done
```

The **webhook** wakes the bot. **MCP** lets it read and act. **Memory** provides evidence. **Policy** sets the limits. The [persona](roles/README.md) sets the wording. A successful wake and a successful send have separate receipts. [Trace a missing reply](troubleshooting/README.md).

This repository includes instructions, editable examples, an offline policy exercise and a reference relay. Provider accounts, hosted agent routines and the underlying provider services run in your own environment. The examples use fictional data. See the [agent entry point](AGENTS.md) for the reading order.

## Follow another path

| Situation | Visual guide |
|---|---|
| A customer writes on two channels | [How separate threads share verified facts](channels/README.md#the-same-person-writes-twice) |
| The owner takes over one case | [How other conversations keep moving](policies/README.md#what-the-owner-sees) |
| The owner gives a one-time exception | [How a bot resumes safely](policies/README.md#after-the-human-responds) |
| A webhook never arrives | [How the receiver finds missed work](architecture/README.md#recover-a-missing-event) |
| A routine runs but the sender sees no reply | [How to check the three receipts](troubleshooting/README.md#three-receipts-answer-three-questions) |
| The customer asks for a callback on Friday | [When to use a timer](architecture/README.md#choose-the-right-trigger-for-each-job) |
| You want your bots to sound like you | [How a private voice profile works](memory/README.md#teach-the-bot-a-voice) |

## What you can run locally

Use Python 3.9+ and Node.js 22+ from the repository root. These commands use fictional messages and a mock routine.

```sh
python3 sandbox/demo.py
python3 scripts/check.py
python3 -m unittest discover -s architecture
```

[Reference Worker](relay/README.md) · [Agent memory index](INDEX.md) · [Policy skill](skills/communication-policy/SKILL.md) · [Testing and contributions](CONTRIBUTING.md)

## License

[MIT](LICENSE) · Kian Konrad. Connected services and linked projects have their own terms.
