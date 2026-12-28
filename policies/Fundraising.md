[Overview](../README.md) · [Decision rules](README.md) · [Thread ownership](../architecture/README.md)

### How we run fundraising at Exlumina

**Contributed by Exlumina, Inc.** · [@Exlumina on GitHub](https://github.com/Exlumina)

We use agents to find angels and funds, assess their investment history and continue the conversation through diligence. The founder takes the call. Afterward, the agent reads the transcript and completes the agreed work.

The numbered investors in this guide are fictional. Angel 1 illustrates a deck request and founder call. The other cases show how an existing relationship, a milestone, or a fund mandate changes the next step. Double braces mark fields for your own board.

[**Which MCPs should I install for fundraising?**](#which-mcps-should-i-install-for-fundraising) · [Set up the connectors and routines](Fundraising_Setup.md) · [Investor Fit and Conviction](#how-to-calculate-fit-and-conviction) · [Founder meeting](#the-founder-meeting) · [Practice offline](#try-it-with-offline-records)

---

### Which MCPs should I install for fundraising?

**Start with StartupDB and Signed for discovery.** Connect Attio before saving prospects. Add Apify when you need evidence from company announcements or investor websites.

| Priority | Starter MCP | First job |
|---|---|---|
| 1 | [StartupDB](https://startupdb.com/api) | Find candidates by stage and sector. Free, read-only, no login. |
| 2 | [Signed](https://mcp.signed.com/investors/) | Look for angels investing personally. No login required. |
| 3 | [Attio](https://attio.com/help/reference/attio-ai/attio-mcp) | Check existing relationships and exclusions before creating a Deal. Requires OAuth. |
| 4 | [Apify](https://docs.apify.com/mcp) | Give the scout selected scraping tools called Actors. Set a spending limit before running them. |

**Start free.** StartupDB and Signed work without a login. Attio offers a free plan. Apify usage depends on the selected Actor and your remaining credits.

**Pay for a specific gap.** If the stage at entry is missing, check the original announcement first. Compare paid round databases only if you still need evidence.

[**Full fundraising MCP directory**](Fundraising_MCPs.md) · [Free options](Fundraising_MCPs.md#free-and-free-tier-mcps) · [Paid options](Fundraising_MCPs.md#paid-mcps) · [Account requirements](Fundraising_MCPs.md#check-your-existing-account)

[Install in Codex, Claude Code or Grok Bot](Fundraising_Setup.md#connect-the-fundraising-mcps) · [Compare research providers](Investor_Research.md#choose-an-investor-data-connector) · [Connect notes and documents](Fundraising_Setup.md#meeting-and-document-connectors)

---

### From research to the founder call

**The normal path needs one founder action during the conversation: taking the call.** The agent manages the research, qualified introductions, replies, files, scheduling, meeting notes and follow-through. A human handles any required approvals, unusual terms and signatures.

| What do you want to do? | Start here |
|---|---|
| Find investors and confirm their thesis | [Research and scraper directory](Investor_Research.md) |
| Configure the CRM, writer and scheduler | [Seven-step setup](Fundraising_Setup.md) |
| Turn the call into a completed follow-up | [Transcript, email and document delivery](Investor_Call.md) |
| Keep the same case across apps | [Cross-channel continuation](Investor_Call.md#continue-on-the-right-channel) |

<p align="center">
  <a href="Investor_Research.md"><img src="../assets/research_guide.svg" alt="How we qualify investors" width="46%"></a>
  &nbsp;
  <a href="Investor_Call.md"><img src="../assets/call_guide.svg" alt="How call follow-up works" width="46%"></a>
</p>

---

### 1. Tell the agent what counts as a fit

Give the research bot access to the approved round brief and the existing relationship records. Start with a brief like this in a private workspace.

```text
Read the current private round brief. Find angels and funds backing companies
like Exlumina. Check satellite manufacturing and orbital infrastructure separately.
Compare the stage at first investment with the stage we are raising for.
Check existing relationships, previous decisions and opt-outs before research.
For each person, show the source, date and exact claim it supports.
Separate personal investments from their employer’s investments.
Show the best permitted way to start a conversation and what is missing.
```

Set the channel, sender, contact limits and permitted outreach separately. The founder decides whether the particular round may be promoted to each audience and on which terms before enabling outreach.

---

### 2. Research, qualify and route

<div align="center">

![In a fictional announcement, Fund A invests and its partner speaks for the fund. A personal check needs separate evidence.](../assets/fundraising_discovery.svg)

</div>

[Follow the Crunchbase and Apify research steps](Investor_Research.md#turn-a-batch-into-a-shortlist).

Search the existing CRM through its MCP connector first. For gaps, use [Apify](https://docs.apify.com/platform/actors) or another permitted scraper on public investment directories, then check the investor’s own site and portfolio announcements. An MCP server exposes tools to the agent. A scraper gathers candidate records. The investor’s own current statement can establish what they invest in.

Save a source link, retrieval date, evidence, uncertainty, assigned owner and next action for each decision. Keep private contact details outside the template.

| Fictional investor | Evidence in this example | What the agent does |
|---|---|---|
| Angel 1, an operator investing personally | A founder announcement names Angel 1 as an individual investor in a comparable pre-seed round. Angel 1 has asked for the deck. | Confirm current fit and recipient access, then send the approved deck in the existing thread. |
| Angel 2, a founder who backs former operators | A referral arrives, but the CRM shows the founder already introduced the company and is handling the conversation. | Give the referral to the existing owner. Skip a second introduction and respect the human takeover. |
| Angel 3, a sector specialist | Angel 3 says they would like an update once the first paid pilot is running. | Record the invitation and its condition. When the pilot is verified, check the thread before sending the agreed update. |
| VC 1, a seed fund | A partner appears in a funding announcement on behalf of the fund. Its published mandate starts at seed and this startup is raising pre-seed. | Record the stage mismatch against the fund. The announcement gives no evidence of a personal angel investment. |
| Family office | Its investment director confirms they invest directly at this stage and asks for a one-page overview before discussing a meeting. | Verify the recipient and approved revision, send the overview, and wait for their response before offering a call. |
| Corporate venture team | The contact requests a product trial. The message gives no evidence that the investment team wants to review the round. | Route the pilot question to the customer owner. Open an investment opportunity only if a separate investment conversation develops. |

#### How a source becomes a qualified opportunity

Check existing contact and suppression, then verify the thesis, entry stage, check size and region before saving a qualified opportunity.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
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

[Editable source](../diagrams/investor_qualification.mmd)

---

### 3. Build the investor record in Attio

We use **[Attio](https://attio.com/) through MCP** for relationship records, **[Apify](https://docs.apify.com/integrations/grok-bot) through MCP** for authorized discovery and **[Isolinear Memory](../memory/README.md)** for approved source material. MCP lets the bot call those tools from the same routine. The bot needs separate permissions to read, update records, send messages and share files.

1. Connect the intended Attio workspace and list its objects, attributes and available list entries. Check the fundraising pipeline and existing stages before mapping fields. Use private aliases for credentials.
2. Run an approved search actor through Apify MCP. For [Crunchbase](https://data.crunchbase.com/docs/mcp-overview), use the access your account permits, such as a licensed export, authorized API or allowed public page. Record the original source and date. A directory hit is a lead to verify.
3. Match the firm by domain and the person by verified profile or business address. Check linked deals, prior rounds and suppression records. A shared surname or company name alone cannot identify the right investor.
4. Update the existing record when it matches. For a new qualified opportunity, create one Deal for this round, link its people and company and set its pipeline, stage and accountable owner. Two partners at one fund normally share the firm’s opportunity. Create a standalone angel opportunity when the person invests independently.
5. Read back the saved record and associations through MCP before putting the opportunity in the contact queue. Keep an unqualified name in research until its missing facts are resolved. If your connector lacks a write operation, mark the update pending.

#### What belongs on the card?

The field names below follow the workflow. Stage preferences, check range and thesis are suggested additions where your workspace lacks them. An investor can prefer seed rounds while your conversation is still at the introduction stage.

| Private Attio board field | Angel 1 | What the agent checks |
|---|---|---|
| Investor type | Angel | Distinguish personal capital from a fund mandate. |
| Stage and thesis | `{{stage_and_thesis}}` | Compare stage at entry and current published mandate. |
| Comparable investments | `{{comparable_investments}}` | Store the company, round, date, investing entity and evidence. |
| Founder fit | `{{founder_fit}}` | Record specific experience relevant to our founding team. |
| Geography and check size | `{{geography_and_check_size}}` | Compare against the current round brief. |
| Investor Fit | `{{fit_score}}` | Save the rationale and missing evidence separately. |
| Conviction | `{{conviction}}` | Cite the latest direct signal from the investor. |
| Owner, thread and next action | `{{owner_and_next_action}}` | Reuse the active writer and respect contact restrictions. |

#### How to calculate fit and conviction

<div align="center">

![A matrix separates mandate fit from investor interest. A deck request creates a task. A strong match alone leaves interest unknown.](../assets/fundraising_score.svg)

</div>

**Investor Fit** measures alignment with the round. The scout compares the investor’s current thesis, stage at entry, check range, geography, comparable deals and founder fit against the private round brief. For each criterion, record a match, conflict or unknown with a dated source. Apply the scoring rules configured in your CRM. Leave the score pending when required evidence is missing.

**Conviction** tracks what the investor has actually done. A portfolio match gives us a reason to investigate. A deck request gives us a task. A booked meeting gives us a date. Only the investor’s own words and actions support changes to conviction. A pass ends outreach even when fit remains high.

We keep the weights, thresholds and individual scores private. To reproduce the process, configure your own weights and hard exclusions before running the scout.

**Useful views:** sort qualified investors by fit to decide whom to research next. Filter active conversations by conviction and next decision date to plan diligence. Keep unanswered obligations visible even when the score is low.

#### Give the scout a repeatable job

Use the [connector checklist](../integrations/README.md) to register the [Attio MCP server](https://attio.com/help/reference/attio-ai/attio-mcp) and [Apify MCP server](https://docs.apify.com/platform/integrations/mcp). In a client with remote MCP support, add `https://mcp.attio.com/mcp`, complete OAuth and inspect available operations in the selected workspace. Bind only the approved Apify Actors to the scout. Test with offline records before enabling writes. Give research access to permitted sources and CRM operations. Assign outbound messaging to the fundraising bot alone.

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

**Scout handoff.** The fundraising bot receives the verified Deal reference, evidence for the match and permitted route. If Angel 1 has an active thread, the current writer gets the update.

---

### 4. Assign one writer

**Outreach starts from a qualified task. Replies start from the channel webhook.** Researchers, founders and investment specialists can all help without sending competing messages.

Once the introduction arrives in a verified email thread, the receiver records the inbound ID. The router checks the account and thread, finds the existing relationship and assigns the fundraising Grok Bot. A shared record grants one bot the right to send. The research and diligence bots can provide evidence privately.

A known conversation returns to its owner. An authorized first contact creates a thread for a single writer that follows later replies.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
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

[Editable source](../diagrams/fundraising_thread_owner.mmd)

When a directly authorized route exists, the assigned sender can initiate outreach within its limits. If the provider creates a thread on the first send, reserve the prospect and action first, then associate the returned conversation ID. Check sent history after an uncertain result. Cancel queued follow-ups as soon as the investor responds, opts out or a human takes over.

---

### 5. Carry the conversation forward

<div align="center">

![One example case across email, WhatsApp and LinkedIn. The writer sends the deck, checks its receipt and then responds to a meeting request.](../assets/fundraising_threads.svg)

</div>

#### How the first outreach works

Check whether the investor accepts direct submissions or prefers a warm introduction.

Use the approved route from the investor’s own instructions. For an invitation by email, check the existing thread, the recipient’s current role and recent contact across channels. A warm introduction takes precedence when that is the investor’s preference. A required application form goes to the form owner. Suppress other sequences while that route is active.

The first message identifies the sender, gives the specific reason for the match and asks one question. If the investor asks to wait until the milestone, Attio records a milestone and a date. A confirmed milestone can wake the same conversation without a new cold introduction.

#### What the investor actually receives

For Angel 1, the writer checks the private board before each reply.

| Investor request | Agent action |
|---|---|
| What does Exlumina build? | Explain satellite manufacturing using the current public description. |
| Can you share the deck? | Verify the recipient and send the current released version once. |
| Where did you send it? | Check the receipt and confirm the channel privately. |
| Can we meet? | Send the booking page and watch for confirmation. |
| Can we discuss terms? | Add the question to the founder brief. Leave terms to the authorized decision maker. |

---

### 6. Prepare the right diligence materials

<div align="center">

![Pair the deck release record with the channel receipt to verify the file, audience, destination and delivery.](../assets/fundraising_files.svg)

</div>

#### Connect a Google Drive data room

Keep released investor materials in an approved folder for this round. Give the bot a current index in Isolinear Memory that points to the authorized edition of the deck, pilot report, operating model and other evidence. For each file record its audience, version, effective date and whether it may be attached, linked or summarized.

When Angel 1 asks for the latest deck, the bot resolves the current file through the Drive connector, checks the actual version, confirms the recipient’s permission and sends the approved attachment or restricted link. When the investor asks for a tailored deck, it can synthesize one from permitted notes using an authorized presentation tool, save it in the designated private output folder and check it before sending. If an updated deck replaces an earlier one, the next request must resolve the new edition.

The memory reader retrieves evidence. Drive or another authorized file service controls storage and access. The messaging connector handles delivery. An investor’s access to one file never grants access to the whole data room.

#### Match the response to the request

Use [Isolinear Memory](../memory/README.md) to retrieve facts within the verified audience’s clearance. Give the specialist a private case reference, the requested format and the facts the audience may receive. The assigned writer checks the result and sends it.

| Investor request | What the bot does |
|---|---|
| Which milestones have you reached? | Use dated, released evidence and distinguish completed milestones from plans. |
| “Send your deck.” | Select the current approved edition, verify the revision and share that exact file. |
| “Can you give my partners three slides?” | Build a new PowerPoint from authorized findings, trial conditions and next milestones. Inspect slide notes and embedded charts. |
| “How does the capital get spent?” | Generate a PDF or spreadsheet from the approved operating plan. Recalculate totals, label assumptions and check hidden sheets. |
| “I added someone from another firm.” | Recheck every recipient. Keep restricted files and previous private links out of the expanded conversation. |

A private note can mix an approved pilot result and a restricted customer name. Search the approved extract for that audience. Keep the date, units and limitations with the result. If no current fact supports a claim, leave it out and route the missing question to its owner.

[File creation and delivery](../memory/README.md#creating-a-document-for-a-customer) can use attachments or controlled links. Store the file revision, verified audience and provider receipt privately. A duplicate webhook should reuse the recorded outcome.

#### The founder meeting

<div align="center">

![An invitation stays pending until an active booking matches the investor and event. Then the writer can brief the founder.](../assets/fundraising_handoff.svg)

</div>

| What the founder sees before the call | What the agent already handled |
|---|---|
| Relevant investments by Angel 1 | Verify the role and stage in each comparable round |
| Questions about milestones and use of funds | Retrieve the approved sources and flag missing information. |
| Any proposed terms | Identify the decision the founder needs to make. |
| Confirmed meeting time and audience | Checked the booking, canceled redundant reminders and linked the conversation |

#### After the call

When the founder promises to send the deck, the agent checks whether Angel 1 already has that revision. If the founder specified a newer deck, the agent sends the newer one. It can generate a budget PDF, answer operational questions and give the investor restricted access to the appropriate financials when the agreed conditions are met.

[Calendar checks, promised work and investor referrals](Meeting_Followup.md) · [Connect Wispr Flow, Gemini or Granola](Investor_Call.md#connect-your-note-taker) · [Inspect the commitments and follow-up email](Investor_Call.md#what-the-agent-records-after-sending) · [Continue across channels](Investor_Call.md#continue-on-the-right-channel)

---

### 7. Track the decision and verify the outcome

After each event the assigned bot rereads the Deal, stores new evidence, updates only the affected fields and verifies the result. For example, a request for pilot data changes the conversation stage, conviction, last signal and next action. Sending the PDF clears that particular obligation and records the file revision. It leaves the investor’s signal date alone. A later question starts another turn with the same owner.

If a CRM write fails after the channel accepted a reply, recover the CRM update using the saved receipt. Never send the investor a second copy just to fix the CRM.

A pass, an agreed reminder and active interest produce different next steps. Proposed amounts, signed instruments and reconciled receipts are tracked separately.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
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

[Editable source](../diagrams/investment_outcome_evidence.mmd)

Record proposed amounts and conditions privately. Track verbal interest, signed documents and reconciled payments separately.

Use one dated reminder if Angel 1 asks to revisit after a milestone. Before following up, read the thread again and check for a later response, a human takeover or a stop request. An explicit decline ends that sequence.

---

### Try it with offline records

Paste this into an agent with the guide open.

```text
Use sandbox mode. Keep accounts, live tools and real writes disabled.
Create fictional records for Angels 1, 2 and 3 and VC 1 from the examples above.
Replay Angel 1’s deck request, Angel 2’s duplicate referral and Angel 3’s
milestone invitation. Try the fund’s stage mismatch and a separate opt-out.
Show the evidence for each decision.
Show the private record before contact and after a reply.
Keep fit independent of conviction. Replay the deck request twice.
Then add an unverified guest.
Ask for a founder conversation. Compare sending the scheduling link with
receiving a confirmed booking. Simulate a duplicate event and a reschedule.
Simulate a human takeover and verify the bot pauses.
Compare a statement of interest, a signature and a partial payment.
Show the evidence needed to update each field.
```

**Check your result.** Angel 1 gets one deck and one current booking, the new guest sees no private material, the founder controls the exception and the bot stops writing during takeover. Angel 2 stays with the current owner. Angel 3 receives an update only after the agreed milestone. VC 1 stays out of outreach for this round. The suppressed record receives nothing. Track signatures and receipts separately.
