[Overview](../README.md) · [Decision rules](README.md) · [Thread ownership](../architecture/README.md)

### From an angel search to a verified investment

Harbor builds inspection cameras for factories. Its founder wants to raise $600,000 in pre-seed funding. Walk through the first investor conversation below. The company, people, amounts and messages are fictional. All examples run on paper.

[Set up the connectors and routines](Fundraising_Setup.md) · [Investor Fit and Conviction](#how-to-calculate-fit-and-conviction) · [Founder meeting](#the-founder-meeting) · [Practice offline](#try-it-with-fictional-records)

![Research, outreach, calendar handoff, the investor call, documents and payment verification.](../assets/fundraising_overview.svg)

**The normal path needs one founder action during the conversation: taking the call.** The agent manages the research, qualified introductions, replies, files, scheduling, meeting notes and follow-through. A human handles any required approvals, unusual terms and signatures.

| What do you want to do? | Start here |
|---|---|
| Find investors and confirm their thesis | [Research and scraper directory](Investor_Research.md) |
| Configure the CRM, writer and scheduler | [Seven-step setup](Fundraising_Setup.md) |
| Turn the call into a completed follow-up | [Transcript, email and document delivery](Investor_Call.md) |
| Keep the same case across apps | [Cross-channel continuation](Investor_Call.md#continue-on-the-right-channel) |

---

### 1. Tell the agent what counts as a fit

Give the research bot access to the approved round brief and the existing relationship records. Start with a brief like this in a private workspace.

```text
Find angels investing their own money in US industrial hardware at pre-seed.
Our target check is $25,000 to $100,000. Favor people with factory experience.
Check existing relationships, previous decisions and opt-outs before research.
For each person, show the source, date and exact claim it supports.
Separate personal investments from their employer’s investments.
Show the best permitted way to start a conversation and what is missing.
```

Set the channel, sender, contact limits and permitted outreach separately. The founder decides whether the particular round may be promoted to each audience and on which terms before enabling outreach.

---

### 2. Research, qualify and route

![The agent evaluates an investment mandate, identifies the decision maker and reconciles the right opportunity.](../assets/fundraising_discovery.svg)

[Choose among Apify Actors, research APIs and investor directories](Investor_Research.md#which-scraper-or-source-should-i-use). Try the [40-record example](Investor_Research.md#turn-a-batch-into-a-shortlist) to see why only five contact tasks survive.

Search the existing CRM through its MCP connector first. For gaps, use [Apify](https://docs.apify.com/platform/actors) or another permitted scraper on public investment directories, then check the investor’s own site and portfolio announcements. An MCP server exposes tools to the agent. A scraper gathers candidate records. The investor’s own current statement can establish what they invest in.

Save a source link, retrieval date, evidence, uncertainty, assigned owner and next action for each decision. Keep private contact details outside the template.

| Candidate | What the agent finds | Decision |
|---|---|---|
| Maya, former plant manager | Her current personal investment page lists $25k–$75k hardware checks. A founder she backed confirms an early factory investment. She invites introductions through portfolio founders. | Strong fit. Ask the existing relationship owner for the permitted introduction. |
| Alex, partner at a hardware fund | Fund investments match. Personal checks and stage are unknown. | Keep in research. A fund’s check size cannot establish Alex’s personal range. |
| Jo, an experienced operator | The CRM shows a request to stop investment outreach. | Suppress outreach. A fresh directory listing cannot reopen it. |

If Maya is already talking to a founder, continue that relationship. A good match alone gives the research bot no sending authority.

#### How a source becomes a qualified opportunity

```mermaid
flowchart TD
    A[Read round brief and previous contact] --> B[Check existing Attio records]
    B --> C{Contact suppressed?}
    C -->|Yes| D[Stop the outreach path]
    C -->|No| E[Research gaps with approved sources]
    E --> F{Current thesis and stage verified?}
    F -->|Unknown| G[Keep a research task]
    F -->|Mismatch| H[Record the mismatch and stop]
    F -->|Yes| I["Check size, region and conflicts"]
    I --> J[Save the assessment and read it back]
```

---

### 3. Build the investor record in Attio

Our example uses **[Attio](https://attio.com/) through MCP** for relationship records, **[Apify](https://docs.apify.com/integrations/grok-bot) through MCP** for authorized discovery and **[Isolinear Memory](../memory/README.md)** for approved source material. MCP lets the bot call those tools from the same routine. The bot needs separate permissions to read, update records, send messages and share files.

1. Connect the intended Attio workspace and list its objects, attributes and available list entries. Check the fundraising pipeline and existing stages before mapping fields. Use private aliases for credentials.
2. Run an approved search actor through Apify MCP. For sources such as [Crunchbase](https://www.crunchbase.com/) and [AngelList](https://www.angellist.com/), use the access your account permits, such as a licensed export, authorized API or allowed public page. Record the original source and date. A directory hit is a lead to verify.
3. Match the firm by domain and the person by verified profile or business address. Check linked deals, prior rounds and suppression records. A shared surname or company name alone cannot identify the right investor.
4. Update the existing record when it matches. For a new qualified opportunity, create one Deal for this round, link its people and company and set its pipeline, stage and accountable owner. Two partners at one fund normally share the firm’s opportunity. Create a standalone angel opportunity when the person invests independently.
5. Read back the saved record and associations through MCP before putting the opportunity in the contact queue. Keep an unqualified name in research until its missing facts are resolved. If your connector lacks a write operation, mark the update pending.

#### What belongs on the card?

The field names below follow the workflow. Stage preferences, check range and thesis are suggested additions where your workspace lacks them. An investor can prefer seed rounds while your conversation is still at the introduction stage.

| Field | Fictional example | Update rule |
|---|---|---|
| Investor Type | Angel, former manufacturing operator | Distinguish personal capital from a fund mandate. |
| Stage preference | Pre-seed and seed | Keep the exact stages supported by evidence. |
| Thesis | Factory automation and industrial hardware | Summarize the person’s stated thesis and record contrary evidence. |
| Geography and check range | US, $25k–$75k | Preserve the currency and separate typical checks from exceptional ones. |
| Pipeline, Deal stage, Deal owner | Fundraising, qualified, founder | Keep the human relationship owner distinct from the current bot writer. |
| Investor Fit and Fit rationale | 90/100, pre-seed hardware and check size align | Reassess when the mandate, evidence or round changes. |
| Investor Conviction and Conviction rationale | Unassessed before a return signal | Reassess from the investor’s actions and wording. |
| Assessment evidence | Dated thesis page, portfolio evidence and later thread references | Keep the source, relevant observation, date and confidence together. |
| Last investor signal | Date of Maya’s latest substantive message | An outgoing follow-up leaves this date unchanged. |
| Next action and due date | Ask for the agreed introduction this week | Record the responsible person or bot, due date and stop condition. |

#### How to calculate fit and conviction

![A strong mandate match stays at 90 while the fictional investor’s interest changes with evidence.](../assets/fundraising_score.svg)

**Investor Fit** answers “Does this person invest in companies like ours at this stage?” **Investor Conviction** answers “How much interest has this person shown in our particular round?” Both use 0–100. Leave an unassessed score blank. Zero is an assessed value. The numbers below are fictional examples you can customize. A score of 85 does not mean an 85% probability of investing.

**Maya’s fit score.** Save this number once as Investor Fit. The table shows how each component contributes.

| Criterion | Maximum | Maya | Evidence |
|---|---:|---:|---|
| Stage | 25 | 25 | Explicitly includes pre-seed |
| Thesis | 25 | 25 | Names industrial hardware |
| Check size | 20 | 20 | $50k fits the documented range |
| Geography | 15 | 15 | Invests in US companies |
| Relevant experience | 15 | 5 | Worked in a plant, limited evidence of helping companies scale |
| **Investor Fit** | **100** | **90** | **Strong match with a gap in operating support** |

Record a source and date for every component. If a necessary fact is unknown, leave the assessment pending and name the missing evidence. A seed-only mandate can disqualify an investor from a pre-seed round regardless of the total. An opt-out always stops contact.

**Example conviction changes.** Use current evidence and read the complete exchange. Each row replaces the previous estimate. Opens, clicks, outbound messages and automatic acknowledgments alone cannot establish investment intent.

| New evidence | Fit | Conviction | Next action |
|---|---:|---:|---|
| Public profile matches, no response | 90 | Unassessed | Seek an authorized introduction |
| Maya asks what Harbor builds | 90 | 25 | Answer her question |
| She asks for pilot results and a deck | 90 | 50 | Send the approved materials |
| She books a diligence call and names a decision date | 90 | 70 | Record open questions and the date |
| She proposes $50k subject to final review | 90 | 85 | Record the condition and route the terms |
| She subsequently passes on this round | 90 | 0 | Stop this round’s outreach and preserve the reason |

This table shows alternative outcomes. Continue the worked example below from the introduction. If the interface uses ten-block meters, display **90/100** as `▰▰▰▰▰▰▰▰▰▱`. Store the exact number alongside the meter. Refresh both on every change and verify the saved result.

**Useful views:** sort qualified investors by fit to decide whom to research next. Filter active conversations by conviction and next decision date to plan diligence. Keep unanswered obligations visible even when the score is low.

#### Give the scout a repeatable job

Use the [connector checklist](../integrations/README.md) to register the [Attio MCP server](https://attio.com/help/reference/attio-ai/attio-mcp) and [Apify MCP server](https://docs.apify.com/platform/integrations/mcp). In a client with remote MCP support, add `https://mcp.attio.com/mcp`, complete OAuth and inspect available operations in the selected workspace. Bind only the approved Apify Actors to the scout. Test with fictional records before enabling writes. Give research access to permitted sources and CRM operations. Assign outbound messaging to the fundraising bot alone.

```text
Read my current round brief, CRM schema and active contact rules.
Start with Attio. Resolve firms, people, existing Deals and previous passes.
Use Apify only on sources I am allowed to access and within my budget.
Check the investor’s own thesis and recent activity against directory entries.
Identify who can actually decide, whether they invest personally or via a fund,
pre-seed versus seed preference, geography, check range and deal conflicts.
For qualified opportunities, save the authorized Attio record with source dates,
both scores, separate reasons, the next action and its owner. Read it back.
Return the verified Deal reference to the fundraising bot. Do not send as Scout.
```

**Example handoff.** The scout records Maya as an angel, Fit 90 and Conviction blank. It returns a case reference to the router. The fundraising bot checks for a permitted introduction, takes responsibility for the next action and logs its outcome. The same verified record follows the conversation from the first introduction through diligence.

---

### 4. Assign one writer

**Outreach starts from a qualified task. Replies start from the channel webhook.** Researchers, founders and investment specialists can all help without sending competing messages.

Once the introduction arrives in a verified email thread, the receiver records the inbound ID. The router checks the account and thread, finds the existing relationship and assigns the fundraising Grok Bot. A shared record grants one bot the right to send. The research and diligence bots can provide evidence privately.

```mermaid
flowchart TD
    A[Approved prospect] --> B{Existing conversation?}
    B -->|Yes| C[Resume the recorded owner]
    B -->|No| D[Use the authorized contact route]
    D --> E[Record the new thread ID]
    E --> F[Fundraising bot claims thread]
    C --> G[One writer]
    F --> G
    G --> H[Check latest messages and recipients]
    H --> I[Reply and save receipt]
    I --> J[Next webhook resumes the owner]
```

When a directly authorized route exists, the assigned sender can initiate outreach within its limits. If the provider creates a thread on the first send, reserve the prospect and action first, then associate the returned conversation ID. Check sent history after an uncertain result. Cancel queued follow-ups as soon as the investor responds, opts out or a human takes over.

---

### 5. Carry the conversation forward

![Maya asks for files in email, checks the receipt in WhatsApp and requests a meeting on LinkedIn.](../assets/fundraising_threads.svg)

#### How the first outreach works

A second fictional investor, Pat, explicitly accepts first contact through a published submission address. The writer reserves the action against the investor and round, sends the approved introduction and saves the returned thread. Maya prefers an introduction, so the bot follows that route instead. If both contacts reply in the same minute, each gets an independent conversation owner.

Use the approved route from the investor’s own instructions. For an invitation by email, check the existing thread, the recipient’s current role and recent contact across channels. A warm introduction takes precedence when that is the investor’s preference. A required application form goes to the form owner. Suppress other sequences while that route is active.

The first message identifies the sender, gives the specific reason for the match and asks one question. If the investor asks to wait until the pilot, Attio records a milestone and a date. A confirmed milestone can wake the same conversation without a new cold introduction.

#### What the investor actually receives

Maya has accepted the introduction. The following turns show how the same writer keeps the discussion moving without repeating the pitch.

| Maya’s message | What the fundraising bot checks | Example response |
|---|---|---|
| “What are you building?” | Current approved company description and use case | “We build cameras that flag defects on factory lines. We’re raising $600,000 to put the first units into customer trials.” |
| “I usually invest $50,000. Would that fit?” | Current round limits and available allocation | “Yes, that’s within the range we’re discussing. What would you like to see before deciding?” |
| “Send the deck and your pilot results.” | Latest released deck, permission to share trial data and actual results | “Here’s the deck and a one-page trial summary. The table separates bench tests from factory trials.” |
| “Can we speak with the founder?” | Correct meeting type, verified founder and no existing booking | “Here’s the founder’s 25-minute booking page: `{{founder_booking_url}}`. Pick a time that suits you.” |
| “I booked Thursday. Can we discuss a board seat?” | Matching confirmed event and authority to negotiate governance | “I see Thursday’s booking. I’ve added the board seat request to the founder’s agenda.” |

The last reply requires a confirmed booking and an actual handoff. The bot flags the governance request privately and records the proposed amount and the open decision. It can handle other threads while the founder decides. If the founder replies personally, the bot waits for release before resuming.

---

### 6. Prepare the right diligence materials

![From checking Maya’s identity to retrieving a verified deck and recording one file receipt in Attio.](../assets/fundraising_files.svg)

#### Connect a Google Drive data room

Keep released investor materials in an approved folder for this round. Give the bot a current index in Isolinear Memory that points to the authorized edition of the deck, pilot report, operating model and other evidence. For each file record its audience, version, effective date and whether it may be attached, linked or summarized.

When Maya asks for the latest deck, the bot resolves the current file through the Drive connector, checks the actual version, confirms the recipient’s permission and sends the approved attachment or restricted link. When she asks for a tailored deck, it can synthesize one from permitted notes using an authorized presentation tool, save it in the designated private output folder and check it before sending. If an updated deck replaces an earlier one, the next request must resolve the new edition.

The memory reader retrieves evidence. Drive or another authorized file service controls storage and access. The messaging connector handles delivery. An investor’s access to one file never grants access to the whole data room.

#### Match the response to the request

Use [Isolinear Memory](../memory/README.md) to retrieve facts within the verified audience’s clearance. Give the specialist a private case reference, the requested format and the facts the audience may receive. The assigned writer checks the result and sends it.

| Investor request | What the bot does |
|---|---|
| “How many units were tested?” | Answer directly from the dated trial log. Distinguish built, tested, shipped and paid units. |
| “Send your deck.” | Select the current approved edition, verify the revision and share that exact file. |
| “Can you give my partners three slides?” | Build a new PowerPoint from authorized findings, trial conditions and next milestones. Inspect slide notes and embedded charts. |
| “How does the capital get spent?” | Generate a PDF or spreadsheet from the approved operating plan. Recalculate totals, label assumptions and check hidden sheets. |
| “I added someone from another firm.” | Recheck every recipient. Keep restricted files and previous private links out of the expanded conversation. |

A private note can mix an approved pilot result and a restricted customer name. Search the approved extract for that audience. Keep the date, units and limitations with the result. If no current fact supports a claim, leave it out and route the missing question to its owner.

[File creation and delivery](../memory/README.md#creating-a-document-for-a-customer) can use attachments or controlled links. Store the file revision, verified audience and provider receipt privately. A duplicate webhook should reuse the recorded outcome.

#### The founder meeting

![Grok Bot shares the booking page and waits for a verified reservation before briefing the founder.](../assets/fundraising_handoff.svg)

| What the founder sees before the call | What the agent already handled |
|---|---|
| Maya’s industrial hardware track record and typical check | Verified her role, thesis and history in Attio |
| Questions about trial quality and use of funds | Sent the current deck and approved trial results |
| A request for a board seat | Routed the decision privately without committing |
| Confirmed meeting time and audience | Checked the booking, canceled redundant reminders and linked the conversation |

#### After the call

![The scheduled bot reads the final transcript, resolves promises and sends the owner-authorized reply in the existing email thread.](../assets/fundraising_call.svg)

When the founder promises to send the deck, the agent checks whether Maya already has that revision. If the founder specified a newer deck, the agent sends the newer one. It can generate a budget PDF, answer operational questions and give the investor restricted access to the appropriate financials when the agreed conditions are met.

[Connect Wispr Flow, Gemini or Granola](Investor_Call.md#connect-your-note-taker) · [Inspect the commitments and follow-up email](Investor_Call.md#see-the-automatic-email) · [Continue across channels](Investor_Call.md#continue-on-the-right-channel)

---

### 7. Track the decision and verify the outcome

After each event the assigned bot rereads the Deal, stores new evidence, updates only the affected fields and verifies the result. For example, a request for pilot data changes the conversation stage, conviction, last signal and next action. Sending the PDF clears that particular obligation and records the file revision. It leaves the investor’s signal date alone. A later question starts another turn with the same owner.

If a CRM write fails after the channel accepted a reply, recover the CRM update using the saved receipt. Never send the investor a second copy just to fix the CRM.

```mermaid
flowchart TD
    A[Investor reviewing materials] --> B{Response}
    B -->|Question| C[Answer from approved facts]
    C --> A
    B -->|Pass| D[Record the decision and stop]
    B -->|Later| E[Set the agreed reminder]
    B -->|Interested| F[Record proposed amount]
    F --> G[Route final terms to authorized signers]
    G --> H{All required signatures present?}
    H -->|No| I[Track outstanding signatures]
    H -->|Yes| J[Record signed instrument]
    J --> K{Funds reconciled?}
    K -->|No| L[Payment pending]
    K -->|Yes| M[Record amount received]
```

If Maya says “I’m in for $50,000,” record the exact statement, proposed amount, conditions and next action. Reserve binding terms and signatures for the authorized parties. Record execution only after checking the completed instrument. When finance confirms a matched payment, record the actual amount received. A partial payment leaves the balance outstanding.

Use one dated reminder if Maya asks to revisit after a milestone. Before following up, read the thread again and check for a later response, a human takeover or a stop request. An explicit decline ends that sequence.

---

### Try it with fictional records

Paste this into an agent with the guide open.

```text
Use sandbox mode. Keep accounts, live tools and real writes disabled.
Take Maya, Alex and Jo through the qualification table.
Show who may contact each person and what evidence supports that decision.
For Maya, show an Attio card before contact and after the first reply.
Keep fit independent of conviction. Replay the deck request twice.
Then add an unverified guest.
Ask for a founder conversation. Compare sending the scheduling link with
receiving a confirmed booking. Simulate a duplicate event and a reschedule.
Ask for a board seat, simulate a founder takeover and request a follow-up.
Finally simulate a $50,000 statement of interest, a signed document and
a $20,000 payment. Show the proposed private records at each stage.
```

**Check your result.** Maya gets one deck and one current booking, the new guest sees no private material, the founder controls the exception and the bot stops writing during takeover. Alex stays in research and Jo receives nothing. The last record shows $50,000 signed, $20,000 received and $30,000 outstanding.
