<div align="center">

# Agentic Comms

**Autonomous replies for WhatsApp, LinkedIn and email.**

![One inbox routes messages to three agents.](assets/agentic_comms.svg)

</div>

---

### Copy setup prompt

Copy the prompt below into **Grok Bot**, **Codex** or **Claude**.

```text
Set up Agentic Comms from
github.com/Kian-hdr/agentic-comms

Read and follow SETUP-PROMPT.md.
Ask which channels to connect.
Once WhatsApp can read and reply,
offer to create my persona.md.
Offer Isolinear Memory setup.
Reply automatically within my rules.
Keep chats and secrets private.
```

If your agent can’t open [the repository](https://github.com/Kian-hdr/agentic-comms), paste the [full setup prompt](SETUP-PROMPT.md) and attach the guides it requests.

[How it works](#how-it-works) · [Fundraising](#how-a-founder-runs-an-angel-round) · [Why this setup](#why-these-parts-work-together) · [Build your first inbox](#build-your-first-inbox) · [Troubleshooting](troubleshooting/README.md)

---

### How it works

A new message wakes the bot that owns the conversation. It checks the latest chat, looks up approved facts and decides whether to answer, ask for a missing detail or bring in a person. It saves the result for the next turn.

---

### How three bots share an inbox

A buyer asks for a quote while someone applies for a job and another customer reports a broken part. Sales, Hiring and Support work in parallel. When the buyer adds “What about 50 units?”, Sales picks up where it left off.

![Sales claims quote A, Hiring claims application B and Support claims repair C. Follow-ups return to each thread’s existing bot.](assets/thread_routing.svg)

**A, B and C are separate threads in one account.** A follow-up goes back to its owner even when the subject changes. If the buyer asks about a job during a quote, Sales can consult Hiring or hand over the conversation.

---

### What happens between the webhook and the reply?

A customer asks on WhatsApp, **“Can I pick up my order on Saturday?”** WhatsApp sends a webhook with a message ID. The receiver checks whether it has seen that ID before. For a new message it wakes the assigned bot, which opens the conversation through its connector.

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

**MCP** (Model Context Protocol) lets the bot call tools to read the thread and send a reply. **Memory** supplies facts. **Policy** sets the bot’s authority. A [voice profile](roles/README.md) guides the phrasing. Look for [separate receipts](troubleshooting/README.md#three-receipts-answer-three-questions) when the bot wakes and when it sends.

#### What the customer sees

The shop can explain the pickup rule immediately. Booking an appointment requires an available slot and the customer’s agreement.

| Stage | Decision |
|---|---|
| Incoming | The WhatsApp receiver records the new message ID and filters a duplicate. |
| Context | The shop bot reads the customer’s order and finds the [approved pickup rule](memory/examples/README.md). |
| Clarification | Two branches exist. The bot asks “Which branch would you like to visit?” |
| Follow-up | The customer says “Harbor.” The same bot retrieves Saturday’s appointment rule. |
| Reply | “Saturday pickup at Harbor is by appointment. What time would suit you?” |
| Verification | The bot checks the sent record and saves the receipt. Booking still requires a confirmed slot. |

---

### How a bot claims a thread

The router checks **channel + connected account + thread ID** before it considers the topic. For a new thread it picks a role. For a follow-up it returns to the previous owner. The bot can finish a run and go idle while its claim stays in the shared store.

![Sales claims thread A, quotes 20 units, then resumes the same thread for 50 units.](assets/thread_claim.svg)

**What if two bots race for A?** Both can see the same event. Only one claim succeeds. The other bot stops before dispatch. The winner still reserves the individual reply, because even a single bot can be woken twice. [See the race and handoff](architecture/README.md#two-bots-claim-the-same-thread)

---

### Webhook or schedule?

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

##### How much AI work does that save?

For **20 eligible messages a day over 30 days**, a five-minute model check starts 8,640 runs. Waking once per message starts 600. That saves **8,040 starts, or 93.1%**, before counting the cost of the actual replies.

![Model starts over 30 days on a shared scale. Scheduled checks 8,640. Webhook 600.](assets/model_starts.svg)

A lightweight timer can check for missed events without calling the model. Keep that recovery path for dropped notifications. A scheduled digest can summarize completed work on request. Neither needs to run an inbox agent on an empty thread. [Adjust the inputs](costs/README.md) · [See how recovery works](architecture/README.md#recover-a-missing-event)

---

### How an agent answers from Isolinear Memory

A buyer asks on WhatsApp, **“When can I pick up the 50 kits, and what price did we agree on?”** The answer is missing from the chat. The Sales bot checks who’s in the conversation, finds the approved pickup rule and the buyer’s current quote, then replies directly.

> Saturday pickup is by appointment. Your price is $24 per kit, so the 50 kits come to $1,200. What time works for you?

That fictional reply combines two sources. With the right permissions in place, the bot can send it on its own without asking you to look anything up or approve the message.

[![Explore the full galaxy of linked notes in Star View for Obsidian](assets/star_view_galaxy.webp)](https://github.com/Kian-hdr/star-view)

[Star View](https://github.com/Kian-hdr/star-view) shows 8,690 notes as stars in [Obsidian](https://obsidian.md/). Lines connect related notes. [Isolinear Memory](https://github.com/Kian-hdr/isolinear-memory) helps the agent find the few passages it needs for this reply.

<div align="center">

[![Set up Isolinear Memory](assets/setup_isolinear.svg)](https://github.com/Kian-hdr/isolinear-memory)

[Copy the installation prompt](https://github.com/Kian-hdr/isolinear-memory/blob/main/SETUP-PROMPT.md#copy-the-install-prompt) · [Connect MCP](https://github.com/Kian-hdr/isolinear-memory/blob/main/docs/MCP.md) · [Configure Google Drive and access rules](memory/README.md#google-drive-and-recipient-clearance)

</div>

#### Who can see which facts?

In this example, the owner stores approved notes in **Google Drive** and connects Isolinear Memory through **MCP**. Before searching, the agent checks the sender’s identity and the clearance of everyone who can read the reply. A group can receive only the facts every member is allowed to see.

| Fact in memory | Allowed audience | What the agent can send |
|---|---|---|
| Saturday pickup requires an appointment | Public | Anyone can receive the pickup instructions. |
| The agreed price for 50 kits | Restricted to the verified buyer and their purchasing team | Include it in a private reply to that buyer. Omit it when an unverified guest joins the chat. |
| The shop’s cost and margin | Internal finance team | Keep both out of the buyer’s reply, including totals that would reveal them. |

#### What if the buyer asks for a file?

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

---

### When does a human step in?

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

#### What happens while the owner decides?

![A one-time exception pauses only thread A. Sales checks the latest messages once the owner decides.](assets/owner_decision.svg)

Sales can continue if the order still qualifies and nobody has already replied. An owner who takes over the conversation must release it before the bot can resume. [See the alternative outcomes](policies/README.md#after-the-human-responds).

#### How the hiring bot answers a job inquiry

| What the bot knows | What it does |
|---|---|
| An open role matches | Shares the approved application link |
| There is a documented future need | Declines for now without promising a job |
| The business does not hire for that role | Gives a clear, final decline |
| The candidate asks for a binding offer | Uses the owner’s rule for commitments |

Change the role, evidence or authority in the [policy interview](policies/README.md). Try the result with [fictional messages](sandbox/README.md).

---

### Advice, transfer or human takeover?

The difference is **who can send the next message**. A specialist giving advice leaves the existing bot in charge. A transfer changes the writer. A person taking over pauses automated replies for that conversation.

![Advice keeps Sales in charge. A transfer gives Support the reply. A takeover pauses bots while the human writes.](assets/reply_ownership.svg)

[Follow a transfer](roles/README.md#passing-a-thread-to-another-bot) · [Trace an escalation and return](policies/README.md#what-the-owner-sees)

---

### How a founder runs an angel round

**The founder takes the investor call. The agents handle the digital work before and after it.** Once the founder has set the round criteria and delegated authority, the system can find investors, start eligible conversations, manage diligence, book meetings and deliver what was promised.

![The automated fundraising cycle from finding angels and VCs to a verified booking, founder call, document delivery and ongoing conversation.](assets/fundraising_overview.svg)

[Follow the full round](policies/Fundraising.md) · [Copy the setup prompt](policies/Fundraising_Setup.md#copy-the-fundraising-setup-prompt) · [Connect the tools](policies/Fundraising_Setup.md) · [Choose research tools](policies/Investor_Research.md) · [Automate the follow-up](policies/Investor_Call.md)

#### How does the agent know whom to contact?

Harbor, a fictional startup building factory inspection cameras, is raising **$600,000 at pre-seed**. Its scout checks Attio CRM through MCP, then uses Apify MCP, permitted Crunchbase and AngelList lookups, investor websites and portfolio announcements to fill gaps. It verifies who makes the decision, the investment thesis, stage, geography and check size.

Maya invests $25,000 to $75,000 in industrial hardware. Her [Investor Fit is 90/100](policies/Fundraising.md#how-to-calculate-fit-and-conviction). Her conviction is unknown until she shows interest. A second source mentioning the same deal updates the existing Attio card.

#### Who keeps the conversation going?

The fundraising Grok Bot takes the approved contact route, claims the thread and handles the replies. Maya asks for pilot data by email, follows up on WhatsApp and requests a call on LinkedIn. The bot uses the verified relationship history to keep its place. It checks the audience on each channel before disclosing anything.

![The conversation continues across email, WhatsApp and LinkedIn. A booking replaces the invitation reminders.](assets/fundraising_threads.svg)

When Maya wants to meet, the bot sends the founder’s [Google Calendar booking page or Calendly link](policies/Fundraising_Setup.md#6-connect-the-founders-calendar). A verified booking stops the reminders and triggers a private brief for the founder.

#### What happens when the call ends?

The founder says **“I’ll send you our updated pitch deck and a breakdown of how we’ll use the funds.”** A scheduled routine picks up the completed meeting record from Wispr Flow Notetaker, Gemini notes in Google Meet or Granola. A supported webhook can start the same work sooner.

![After the founder leaves, the agent matches the transcript, extracts commitments, checks access, sends the agreed files and updates Attio.](assets/fundraising_call.svg)

The agent reads the conversation, retrieves approved evidence from Isolinear Memory and the Google Drive data room, then emails the released deck and a new use-of-funds PDF in the original thread. It records both receipts in Attio. If Maya also requested a restricted cap table, that request stays open until she qualifies for access.

[Read the transcript and example email](policies/Investor_Call.md#turn-spoken-commitments-into-tasks) · [Configure the schedule or webhook](policies/Investor_Call.md#choose-a-schedule-or-an-event) · [Test the whole cycle offline](policies/Investor_Call.md#test-the-complete-loop)

---

### Why these parts work together

The shop can update the calendar without touching the WhatsApp connector. It can also change the bot’s booking authority without changing pickup hours.

| What can go wrong? | Design choice | Why it helps |
|---|---|---|
| A message waits in a quiet inbox | [Webhook](#webhook-or-schedule) | New activity starts work without running an idle model check. |
| Two routines answer at once | [Shared thread ownership](#how-a-bot-claims-a-thread) | One bot reserves the reply and the other stops. |
| A chat lacks the current terms | [Scoped memory](#how-an-agent-answers-from-isolinear-memory) | The bot can look up approved facts for everyone who will receive them. |
| A customer asks for an exception | [Delegated limits](#when-does-a-human-step-in) | The bot sends one precise question to the owner and keeps other threads moving. |
| An inbox should run overnight | [Hosted runtime](#why-i-chose-grok-bot) | The receiver, tools and agent can stay available when your computer sleeps. |

---

### Why I chose Grok Bot

**Grok sounded the most like me.** I wanted the bot to match the way I already write on WhatsApp. In a short exchange, an extra greeting or a formal sign-off was enough to make a reply sound wrong to me.

| Agent | How the replies sounded to me | How to try your own voice |
|---|---|---|
| **Grok Bot** | Short, natural replies that matched my WhatsApp writing best. | Give the bot a [skill with your writing examples](https://docs.grok.com/grok-bot/skills-routines-and-automations) and bind it to the inbox routine. |
| **ChatGPT** | My drafts still felt too formal or mechanical after repeated prompting. | Add your style rules to [Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions). |
| **Claude** | My replies felt similarly formal. Claude kept identifying itself as AI in my chats. | Try Claude’s [writing voice exercise](https://academy.claude.com/use-cases/my-voice) with your own examples. |

**Cloud hosting mattered too.** I wanted the bots to keep replying after I shut my laptop. Grok Bot provides a [persistent cloud computer](https://docs.grok.com/grok-bot/computer-and-apps) and [webhook triggers](https://docs.grok.com/grok-bot/routine-triggers). The tools the routine relies on also need to be reachable. For example, I can keep chat analysis local and give the cloud bot a small, approved writing profile.

All three let you adjust the writing style. [Anthropic’s policy](https://www.anthropic.com/legal/aup) requires disclosure for consumer-facing bots interacting directly with external users at the start of each session or in the interface. [OpenAI’s terms](https://openai.com/policies/terms-of-use/) and [xAI’s policy](https://x.ai/legal/acceptable-use-policy) also set boundaries on misrepresenting who wrote a message.

---

### Build your first inbox

Start with **one account, one bot and one kind of question**. This tutorial follows the same WhatsApp pickup request. If you pasted the [setup prompt](#copy-setup-prompt), use each check to follow your agent’s progress. To do the work yourself, follow the [detailed setup guide](setup/README.md).

Use **steps 1–3** to learn offline, **steps 4–6** to connect and verify a live sender, and **step 7** to personalize or expand. The repository provides instructions, sample data and a [reference receiver](relay/README.md). Live operation requires your own connected accounts.

---

### 1. Pick one inbox and a budget

Choose **sandbox** to try steps 1–3 offline with fictional messages. Choose **live** to continue through the first authorized reply. For a live pilot, check who already answers that inbox and confirm the provider plan supports incoming events and replies before subscribing.

| Message | Webhook | Agent tools |
|---|---|---|
| [WhatsApp](channels/whatsapp/README.md) | WasenderAPI → Cloudflare Worker | WasenderAPI MCP |
| [LinkedIn](channels/linkedin/README.md) | ConnectSafely → Cloudflare Worker | LinkedIn messaging MCP |
| [Email](channels/email/README.md) | Connected inbox trigger or Gmail push | Gmail connector or API |

The [three-channel example](costs/README.md) costs **$46 per month on average**, or **$552 per year** at the listed rates. The first month is $156 with annual LinkedIn prepayment. Your existing subscriptions and extra usage change that total.

**Check:** You know which mode you chose. A live inbox also has a named owner, a single sender and a budget. [Step 1 instructions](setup/README.md#1-pick-one-inbox-and-a-budget)

---

### 2. Prepare a private workspace

Reuse your agent’s checkout or [create a private copy from the template](https://github.com/Kian-hdr/agentic-comms/generate). Open the copy in the agent’s workspace. Keep customer records and credentials outside the checkout.

From the repository root, run this with Python 3.9 or later:

```sh
python3 sandbox/demo.py
```

**Check:** The demo prints a reply for Friday pickup and escalates the 10% discount request. The next step explains the difference. [Step 2 instructions](setup/README.md#2-prepare-a-private-workspace)

---

### 3. Define what the bot may decide

Give the shop bot one [role](roles/README.md), a source for the pickup hours and a person to ask about exceptions. A [memory note](memory/README.md) tells it when Harbor opens. The [policy](policies/README.md) tells it whether it may promise a slot.

| Try this fictional request | Expected action |
|---|---|
| “When can I collect on Friday?” | Give the approved hours for the correct branch. |
| “Could I collect on Saturday?” | Ask which branch if missing. Check the appointment rule before offering a time. |
| “Can you give me 10% off?” | With the example 5% limit and an eligible order, ask the owner once. |

**Check:** You can explain who may answer, which fact is missing and which decision belongs to a person. [Try changing the limit](sandbox/README.md) and rerun the demo. **Stop here for sandbox mode.** [Step 3 instructions](setup/README.md#3-define-what-the-bot-may-decide)

---

### 4. Set up one runtime

Choose where the bot runs. In Grok Bot, save the role, install the policy skill and prepare a webhook routine. With Codex or Claude, assign a running process to receive events and call the configured tools. Keep dispatch paused for the new route while you bind the account.

**Check:** The saved role, rules and trigger are still there when you reopen the bot. Leave the new sender paused for the account check. [Step 4 instructions](setup/README.md#4-set-up-one-runtime)

---

### 5. Connect the selected account

Open the guide for your pilot. [WhatsApp](channels/whatsapp/README.md) and [LinkedIn](channels/linkedin/README.md) both use a receiver. [Email](channels/email/README.md) can use a native trigger or a mailbox adapter. Confirm the sending identity and tool permissions before enabling the inbound subscription.

For dashboard steps such as linking an account or configuring a webhook, use [OpenAI Skydive](setup/README.md#use-skydive-for-dashboard-setup) if it’s available in your ChatGPT desktop app. You handle the consent screen and enter secrets directly.

**Check:** The tools read the intended thread, the trigger points to the assigned routine and only one writer can send. If a bot already handles that account, keep it as the writer. [Step 5 instructions](setup/README.md#5-connect-the-selected-account)

---

### 6. Verify one real reply

Enable the verified writer within the live scope you authorized. Observe the first eligible inbound message or use a conversation you control. Match its ID to the run and the sent item. [Trace the three receipts](troubleshooting/README.md#three-receipts-answer-three-questions).

**Check:** Look for one reply in the correct thread. A webhook acknowledgment alone proves only that the receiver accepted a request. If the send is uncertain, check history before retrying. [Pause or resume the account](setup/README.md#pause-and-resume) if the writer needs attention. [Step 6 instructions](setup/README.md#6-verify-one-real-reply)

---

### 7. Personalize how the agent talks to each person (persona.md)

**`persona.md` is a private writing guide.** It tells the agent how you speak to the person on the other end of the chat. It covers language, greetings, directness, punctuation and how long your replies tend to be.

For example, the same confirmed appointment could sound like this:

| Who you’re talking to | How the agent might reply |
|---|---|
| A friend | “Yep, see you at 4!” |
| A returning customer | “You’re booked for 4. See you then.” |
| A new client | “Your appointment is confirmed for 4 p.m.” |

**Optional setup.** Once WhatsApp can read and reply in the same conversation, [build your private `persona.md`](roles/voice/README.md) from approved replies you wrote for that audience. Keep different audiences separate. The agent can use its default tone until the file is ready.

#### Same voice, different facts

![One customer question gets a different reply depending on the calendar. The writing profile stays the same.](assets/voice_profile.svg)

Ask **“Can we do four?”** twice with the same profile. An available time can produce “4 works. Want me to book it?” A confirmed booking can produce “Yep, see you at 4.” Only the second case permits a confirmation.

**Check:** Start a fresh chat with the bot. Have it draft the same fictional confirmation for a friend and a customer. The tone should change while the time and booking status stay the same. [Step 7 instructions](setup/README.md#7-personalize-how-the-agent-talks-to-each-person-personamd)

**Adding an inbox?** Repeat steps 1–6 for [each new account](channels/README.md). Reuse a profile only when its audience and channel match.

---

### Troubleshooting and reference

| Situation | Visual guide |
|---|---|
| A customer writes on two channels | [How separate threads share verified facts](channels/README.md#the-same-person-writes-twice) |
| The owner takes over one case | [How other conversations keep moving](policies/README.md#what-the-owner-sees) |
| The owner gives a one-time exception | [How a bot resumes safely](policies/README.md#after-the-human-responds) |
| A webhook never arrives | [How the receiver finds missed work](architecture/README.md#recover-a-missing-event) |
| A routine runs but the sender sees no reply | [How to check the three receipts](troubleshooting/README.md#three-receipts-answer-three-questions) |
| The customer asks for a callback on Friday | [When to use a timer](architecture/README.md#choose-the-right-trigger-for-each-job) |
| You want your bots to sound like you | [How a private voice profile works](memory/README.md#teach-the-bot-a-voice) |

---

### What you can run locally

Use Python 3.9+ and Node.js 22+ from the repository root. Use these checks for the installed memory bundle, local documentation links, relay events and thread ownership.

```sh
python3 scripts/check.py
python3 -m unittest discover -s architecture
```

[Reference Worker](relay/README.md) · [Agent memory index](INDEX.md) · [Policy skill](skills/communication-policy/SKILL.md) · [Testing and contributions](CONTRIBUTING.md)

---

### License

The [Star View galaxy](https://github.com/Kian-hdr/star-view/blob/main/docs/screenshots/Galaxy.webp) comes from the [Star View project](https://github.com/Kian-hdr/star-view/blob/main/LICENSE). Its upstream credits and MIT notices apply.

Created by Kian Konrad. [MIT license](LICENSE). Connected services and linked projects have their own terms.
