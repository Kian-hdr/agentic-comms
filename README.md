<div align="center">

# Agentic Comms

**Autonomous replies for WhatsApp, LinkedIn and email.**

![One inbox routes messages to three agents.](assets/agentic_comms.svg)

</div>

## Copy setup prompt

Copy the prompt below into **Grok Bot**, **Codex** or **Claude**.

```text
Set up Agentic Comms from
github.com/Kian-hdr/agentic-comms

Read and follow SETUP-PROMPT.md.
Ask which channels to connect.
Once WhatsApp can read and reply,
offer to learn my writing style.
Offer Isolinear Memory setup.
Reply automatically within my rules.
Keep chats and secrets private.
```

If your agent can’t open [the repository](https://github.com/Kian-hdr/agentic-comms), paste the [full setup prompt](SETUP-PROMPT.md) and attach the guides it requests.

For dashboard steps such as linking an account or configuring a webhook, use [OpenAI Skydive](setup/README.md#use-skydive-for-dashboard-setup) if it’s available in your ChatGPT desktop app. You handle the consent screen and enter secrets directly.

[Why Grok Bot?](#why-i-chose-grok-bot) · [Memory](#how-an-agent-answers-from-isolinear-memory) · [Voice profiles](roles/voice/README.md) · [Setup](setup/README.md) · [Costs](costs/README.md)

## How three bots share an inbox

A buyer asks for a quote while someone applies for a job and another customer reports a broken part. Sales, Hiring and Support work in parallel. When the buyer adds “What about 50 units?”, Sales picks up where it left off.

![Sales claims quote A, Hiring claims application B and Support claims repair C. Follow-ups return to each thread’s existing bot.](assets/thread_routing.svg)

**A, B and C are separate threads in the same account.** Any connected channel can carry all three. The router checks who owns a thread before it considers new keywords. If the buyer in A asks about a job in the middle of a quote, Sales can consult Hiring privately or transfer the thread.

[Follow a claim](#how-a-bot-claims-a-thread) · [Compare triggers](#webhook-or-schedule) · [See escalation rules](#when-does-a-human-step-in)

## Why I chose Grok Bot

**Grok sounded the most like me.** I wanted the bot to match the way I already write on WhatsApp. In a short exchange, an extra greeting or a formal sign-off was enough to make a reply sound wrong to me.

| Agent | How the replies sounded to me | How to try your own voice |
|---|---|---|
| **Grok Bot** | Short, natural replies that matched my WhatsApp writing best. | Give the bot a [skill with your writing examples](https://docs.grok.com/grok-bot/skills-routines-and-automations) and bind it to the inbox routine. |
| **ChatGPT** | My drafts still felt too formal or mechanical after repeated prompting. | Add your style rules to [Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions). |
| **Claude** | My replies felt similarly formal. Claude kept identifying itself as AI in my chats. | Try Claude’s [writing voice exercise](https://academy.claude.com/use-cases/my-voice) with your own examples. |

**Cloud hosting mattered too.** I wanted the bots to keep replying after I shut my laptop. Grok Bot provides a [persistent cloud computer](https://docs.grok.com/grok-bot/computer-and-apps) and [webhook triggers](https://docs.grok.com/grok-bot/routine-triggers). The tools the routine relies on also need to be reachable. For example, I can keep chat analysis local and give the cloud bot a small, approved writing profile.

All three let you adjust the writing style. [Anthropic’s policy](https://www.anthropic.com/legal/aup) requires disclosure for consumer-facing bots interacting directly with external users at the start of each session or in the interface. [OpenAI’s terms](https://openai.com/policies/terms-of-use/) and [xAI’s policy](https://x.ai/legal/acceptable-use-policy) also set boundaries on misrepresenting who wrote a message.

### Create your own PERSONA.md from WhatsApp

First [connect WhatsApp](channels/whatsapp/README.md) and verify that the bot can read a test conversation and reply in it. Then let it read approved examples of your own outgoing messages through the same connection. It can turn those examples into a private **`PERSONA.md`** with rules for greetings, language, sentence length and how you say yes or no.

![One customer question gets a different reply depending on the calendar. The writing profile stays the same.](assets/voice_profile.svg)

Try all three agents with the same profile and the same question: **“Can we do four?”** If the slot is open, a good answer might be “4 works. Want me to book it?” Once the booking is confirmed, “Yep, see you at 4” fits. The tone stays familiar, and the promise follows the facts.

[Connect and verify WhatsApp](channels/whatsapp/README.md) · [Build your voice profile](roles/voice/README.md) · [Give different bots different voices](roles/README.md)

## Choose your channels

To work in your own repository, [create a private copy from this template](https://github.com/Kian-hdr/agentic-comms/generate).

| Message | Webhook | Agent tools |
|---|---|---|
| [WhatsApp](channels/whatsapp/README.md) | WasenderAPI → Cloudflare Worker | WasenderAPI MCP |
| [LinkedIn](channels/linkedin/README.md) | ConnectSafely → Cloudflare Worker | LinkedIn messaging MCP |
| [Email](channels/email/README.md) | Connected inbox trigger or Gmail push | Gmail connector or API |

The [three-channel example](costs/README.md) costs **$46 per month on average**, or **$552 per year** at the listed rates. The first month is $156 with annual LinkedIn prepayment. Your existing subscriptions and extra usage change that total.

Explore the [memory and clearance example](#how-an-agent-answers-from-isolinear-memory) or open the [companion projects](integrations/README.md) for additional connectors.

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

### Saturday pickup example

| Stage | Decision |
|---|---|
| Incoming | The WhatsApp receiver records the new message ID and filters a duplicate. |
| Context | The shop bot reads the customer’s order and finds the [approved pickup rule](memory/examples/README.md). |
| Clarification | Two branches exist. The bot asks “Which branch would you like to visit?” |
| Follow-up | The customer says “Harbor.” The same bot retrieves Saturday’s appointment rule. |
| Reply | “Saturday pickup at Harbor is by appointment. What time would suit you?” |
| Verification | The bot checks the sent record and saves the receipt. Booking still requires a confirmed slot. |

## How a bot claims a thread

The router checks **channel + connected account + thread ID** before it considers the topic. The first message needs a role. A follow-up already has an owner. The bot can finish a run and go idle while its claim stays in the shared store.

![Sales claims thread A, quotes 20 units, then resumes the same thread for 50 units.](assets/thread_claim.svg)

**What if two bots race for A?** Both can see the same event. Only one claim succeeds. The other bot stops before dispatch. The winner still reserves the individual reply, because even a single bot can be woken twice. [See the race and handoff](architecture/README.md#two-bots-claim-the-same-thread)

## Webhook or schedule?

With **polling**, the agent asks the server for updates at regular intervals. With a **webhook**, the server notifies the agent when a message arrives.

![The agent checks an empty inbox three times. With a webhook, the server sends one notification to the agent when a message arrives.](assets/polling_vs_webhook.svg)

A buyer asks about the blue kit at **10:01** and adds “I need 50” at **10:02**. Sales can start working as soon as the webhook arrives. A five-minute timer first sees both messages at **10:05**.

![Two messages arrive at 10:01 and 10:02. Webhooks can wake the bot immediately. Scheduled checks wait until 10:05.](assets/webhook_timing.svg)

The clock measures time until the agent can start. Provider delivery, model work and sending take additional time.

| Same inbox | Webhook | Agent scheduled every 5 minutes |
|---|---|---|
| 10:00 · Empty | No model call | Checks the inbox |
| 10:01 · “Do you have the blue kit?” | Sales can answer now | Waits four minutes |
| 10:02 · “I need 50.” | Sales continues with the quantity | Waits three minutes |
| 10:05 | Idle if caught up | Reads both messages together |

### How much AI work does that save?

For **20 eligible messages a day over 30 days**, a five-minute model check starts 8,640 runs. Waking once per message starts 600. That saves **8,040 starts, or 93.1%**, before counting the cost of the actual replies.

![Model starts over 30 days on a shared scale. Scheduled checks 8,640. Webhook 600.](assets/model_starts.svg)

A lightweight timer can check for missed events without calling the model. Keep that recovery path for dropped notifications. A scheduled digest can summarize completed work on request. Neither needs to run an inbox agent on an empty thread. [Adjust the inputs](costs/README.md) · [See how recovery works](architecture/README.md#recover-a-missing-event)

## How an agent answers from Isolinear Memory

A buyer asks on WhatsApp, **“When can I pick up the 50 kits, and what price did we agree on?”** The answer is missing from the chat. The Sales bot checks who’s in the conversation, finds the approved pickup rule and the buyer’s current quote, then replies directly.

> Saturday pickup is by appointment. Your price is $24 per kit, so the 50 kits come to $1,200. What time works for you?

That fictional reply combines two sources. With the right permissions in place, the bot can send it on its own without asking you to look anything up or approve the message.

[![Explore the full galaxy of linked notes in Star View for Obsidian](assets/star_view_galaxy.webp)](https://github.com/Kian-hdr/star-view)

[Star View](https://github.com/Kian-hdr/star-view) shows 8,690 notes as stars in [Obsidian](https://obsidian.md/). Lines connect related notes. [Isolinear Memory](https://github.com/Kian-hdr/isolinear-memory) helps the agent find the few passages it needs for this reply.

<div align="center">

[![Set up Isolinear Memory](assets/setup_isolinear.svg)](https://github.com/Kian-hdr/isolinear-memory)

[Copy the installation prompt](https://github.com/Kian-hdr/isolinear-memory/blob/main/SETUP-PROMPT.md#copy-the-install-prompt) · [Connect MCP](https://github.com/Kian-hdr/isolinear-memory/blob/main/docs/MCP.md) · [Configure Google Drive and access rules](memory/README.md#google-drive-and-recipient-clearance)

</div>

### Who can see which facts?

In this example, the owner stores approved notes in **Google Drive** and connects Isolinear Memory through **MCP**. Before searching, the agent checks the sender’s identity and the clearance of everyone who can read the reply. A group can receive only the facts every member is allowed to see.

| Fact in memory | Allowed audience | What the agent can send |
|---|---|---|
| Saturday pickup requires an appointment | Public | Anyone can receive the pickup instructions. |
| The agreed price for 50 kits | Restricted to the verified buyer and their purchasing team | Include it in a private reply to that buyer. Omit it when an unverified guest joins the chat. |
| The shop’s cost and margin | Internal finance team | Keep both out of the buyer’s reply, including totals that would reveal them. |

### What if the buyer asks for a file?

If the buyer follows up with **“Can you make that a PDF for purchasing?”**, Sales can turn the same approved facts into a one-page quote and attach it to the conversation.

| Request | What the agent sends |
|---|---|
| “What did we agree on?” | A direct text reply in the conversation |
| “Send a PDF for purchasing.” | A PDF with the quote and pickup instructions |
| “Give my team a short deck.” | A PowerPoint (.pptx) with quantities, prices and next steps |
| “Can we edit the instructions together?” | A Word document (.docx) or an editable file shared with the approved team |
| “Can I compare the totals?” | A spreadsheet (.xlsx) with approved quantities, prices and totals |

**Google Drive is optional.** The agent can generate a file locally and send it as an attachment, or create it in an authorized cloud workspace and share a link. It checks the finished file and its audience again before sending. If an unknown guest joins the chat, the agent can still share pickup instructions while keeping the buyer’s quote private.

[Isolinear’s read-only MCP tools](https://github.com/Kian-hdr/isolinear-memory/blob/main/docs/MCP.md) retrieve the facts. Your [communication policy](policies/README.md) determines what each person may receive. The agent uses separately authorized tools to [create and deliver the requested file](memory/README.md#creating-a-document-for-a-customer).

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

![A one-time exception pauses only thread A. Sales checks the latest messages once the owner decides.](assets/owner_decision.svg)

Sales can continue if the order still qualifies and nobody has already replied. An owner who takes over the conversation must release it before the bot can resume. [See the alternative outcomes](policies/README.md#after-the-human-responds).

### How the hiring bot answers a job inquiry

| What the bot knows | What it does |
|---|---|
| An open role matches | Shares the approved application link |
| There is a documented future need | Declines for now without promising a job |
| The business does not hire for that role | Gives a clear, final decline |
| The candidate asks for a binding offer | Uses the owner’s rule for commitments |

Change the role, evidence or authority in the [policy interview](policies/README.md). Try the result with [fictional messages](sandbox/README.md).

## Advice, transfer or human takeover?

The difference is **who can send the next message**. A specialist giving advice leaves the existing bot in charge. A transfer changes the writer. A person taking over pauses automated replies for that conversation.

![Advice keeps Sales in charge. A transfer gives Support the reply. A takeover pauses bots while the human writes.](assets/reply_ownership.svg)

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
  H --> I[Send through WasenderAPI MCP]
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

The [Star View galaxy](https://github.com/Kian-hdr/star-view/blob/main/docs/screenshots/Galaxy.webp) comes from the [Star View project](https://github.com/Kian-hdr/star-view/blob/main/LICENSE). Its upstream credits and MIT notices apply.

Created by Kian Konrad. [MIT license](LICENSE). Connected services and linked projects have their own terms.
