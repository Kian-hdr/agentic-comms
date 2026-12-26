<div align="center">

# Agentic Communication System

**Give each conversation one owner, a memory and a way to reply.**

[Start with one prompt](SETUP-PROMPT.md) · [Estimate costs](costs/README.md) · [Find a missing reply](troubleshooting/README.md)

</div>

A customer asks on WhatsApp, “Can I collect my order on Saturday?” A webhook wakes the right bot. It checks the order, retrieves the store’s approved hours and replies in the same chat. If there are two pickup locations, it asks the customer which one. The owner can stay offline.

This MIT template distills a setup its owner has used repeatedly with **Grok Bot and Codex across WhatsApp, LinkedIn and email**. Start with Grok Bot, or have Codex, Claude or another tool-capable agent guide setup. You bring your own accounts and decide what each bot may do.

```mermaid
flowchart TB
  WA[WhatsApp] --> W[Webhook receiver]
  LI[LinkedIn] --> W
  EM[Email] --> W
  W --> Q[Record once and route]
  Q --> B[One bot owns the thread]
  B --> M[Read thread, policy and memory]
  M --> R[Reply through the channel connector]
  R --> D[Record the provider result]
```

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

## Why webhooks matter

At five-minute intervals an agent can check **8,640 times in 30 days**. If 60 messages arrive and each starts one run, a webhook avoids 8,580 model starts in that example. At 10:01 a message can reach the bot immediately instead of waiting for 10:05. A follow-up at 10:02 can wake the same owner again.

```mermaid
sequenceDiagram
  participant S as Sender
  participant W as Webhook
  participant B as Bot
  participant P as Scheduled agent
  P->>P: 10:00 Check empty inbox
  S->>W: 10:01 Question
  W->>B: Wake with event ID
  B-->>S: Reply
  S->>W: 10:02 Follow-up
  W->>B: Same thread owner
  B-->>S: Continue
  P->>P: 10:05 Next check
```

Savings depend on what each check costs. A small program that checks for changes without calling a model already avoids idle AI tokens. Webhooks still reduce waiting. A saved event, duplicate check and recovery path make the difference when a provider retries or drops a notification. [Cost assumptions](costs/README.md) · [Recovery design](architecture/README.md)

## How a bot makes a decision

A webhook tells the bot **when** to work. A connector gives it **what it can read and send**. Memory supplies facts. The policy sets the bot’s authority. Its persona sets the wording.

```mermaid
flowchart TD
  A[New inbound message] --> B{Allowed to engage?}
  B -->|No| C[Stay silent]
  B -->|Yes| D{Enough approved facts?}
  D -->|Yes| E{Within authority?}
  D -->|No| F[Ask sender or consult another bot]
  E -->|Yes| G[Reply automatically]
  E -->|No| H[Escalate the decision]
  F -->|Still unresolved| H
```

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

## Run several bots

```mermaid
flowchart LR
    A[Inbox] --> B{Known thread?}
    B -->|Yes| C[Resume owner]
    B -->|No| D[Assign a role]
    D --> E[Sales]
    D --> F[Support]
    C --> G[One reply reservation]
    E --> G
    F --> G
```

A **routine** says when a bot wakes. Its **role** defines what it can decide. Its **persona** controls how it sounds. For example, Sales can answer a catalog question in the founder’s WhatsApp voice while Support uses a more detailed style for warranty email. The [role guide](roles/README.md) explains how to infer these differences from selected conversations.

Live operation is autonomous after account setup. Optional summaries and policy testing are independent choices. If the owner asks for a weekly digest, the system can summarize important outcomes without rereading the inbox every five minutes.

An inbox bot can pass a technical question to a specialist. Only the current owner can send. An owner taking over a thread cancels pending automation there. Optional summaries group important outcomes and decisions. Routine replies need no review.

This repository includes instructions, editable examples, an offline policy exercise and a reference relay. Provider accounts, hosted agent routines and the underlying provider services run in your own environment. The examples use fictional data. See the [agent entry point](AGENTS.md) for the reading order.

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
