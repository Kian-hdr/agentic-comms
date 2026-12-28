[Fundraising overview](Fundraising.md) · [Booking setup](Fundraising_Setup.md#6-connect-the-founders-calendar) · [Test the handoff](#test-the-complete-loop)

### The founder takes the call. The agent handles the follow-up.

In the regular workflow the founder has one scheduled job: **speak with the investor**. The agents prepare the meeting, capture the discussion, deliver agreed work and keep the conversation moving. A human returns only when a decision exceeds the bot’s mandate, a required human signature is due or a case cannot be resolved with the available evidence.

At **Exlumina**, a Google Calendar occurrence schedules a check for its finished Wispr Flow transcript shortly after the call ends. Moving or canceling the occurrence updates that check. The same [meeting follow-up policy](Meeting_Followup.md) also works with a connected Gemini or Granola reader. This worked call follows fictional Angel 1. The [fundraising guide](Fundraising.md#2-research-qualify-and-route) follows the other investors through their own decisions. We omit the transcript, exact times, private correspondence and document references.

<div align="center">

![Two fictional transcript excerpts separate a founder’s promise to send a deck from an investor’s request for a restricted file.](../assets/fundraising_call.svg)

</div>

---

### Before the call

Angel 1 asks to meet on LinkedIn. The fundraising Grok Bot reads the existing Deal, confirms the contact and sends the founder’s Google Calendar appointment page once. Calendly works with the same decision rule. When the bot sees a matching active booking, it saves the event reference, stops invitation reminders and privately gives the founder the latest brief.

| Time | What happens automatically |
|---|---|
| Before the meeting | Recheck attendees, open questions, contact history and the versions Angel 1 has already seen. |
| During the call | The founder speaks with Angel 1. Capture authorized notes with the agreed settings. |
| Call ends | Match the meeting to the private board record. |
| Scheduled check | If the transcript is processing, retry within the configured limit. Flag the call for review when that limit is reached. |
| Transcript ready | Read the complete record once and begin follow-up. |

---

### Choose a schedule or an event

Create one durable check for the current end time of each eligible Google Calendar occurrence, plus a short buffer. Move the check when the event moves. Cancel it when the event is canceled. An optional transcript-ready notification wakes the same job. A recovery timer can find missed calendar changes or overdue jobs.

<div align="center">

![A calendar occurrence schedules one transcript check after the call ends. A late transcript gets bounded retries. A ready event can wake the same job.](../assets/fundraising_trigger.svg)

</div>

| Which trigger? | How to configure it | What proves the notes are ready? |
|---|---|---|
| Calendar end-time check | Save the occurrence ID, current end, due time and retry budget. When due, reread the event and fetch the finished transcript. Route exhausted retries to review. | The occurrence took place and the authorized reader can open every required transcript part. |
| Google Meet event | Subscribe through [Workspace Events](https://developers.google.com/workspace/events/guides/events-meet) to `google.workspace.meet.transcript.v2.fileGenerated` or `google.workspace.meet.smartNote.v2.fileGenerated` for the required artifact. | Read the matching artifact. A conference-end notification by itself only proves the call ended. |
| Another provider | Bind an available approved meeting-ready event, connector or authorized adapter. Otherwise keep the schedule. | The source reports a completed artifact and the agent can read it under the correct identity. |

The trigger supplies an event reference. The MCP connection supplies the permitted evidence. Use the actual meeting occurrence as the case key. Two events about one call should produce a single set of obligations. A recurring series can contain many separate calls.

---

### Connect your note taker

| Source | Setup | What to verify |
|---|---|---|
| **Wispr Flow Notetaker** | Use [Wispr Flow’s MCP guide](https://docs.wisprflow.ai/articles/9551372685-connect-an-mcp-client-to-wispr-flow) and the account that owns the meetings. Start with this route if you already use Wispr Flow. | Find the meeting by title, attendee and date. Request the transcript explicitly and retrieve every part. The meeting connector covers Notetaker content. Ordinary keyboard dictation is a different source. |
| **Google Meet with Gemini** | Turn on [Take notes for me](https://support.google.com/meet/answer/14754931?hl=en) for an eligible account. Connect the approved Drive or Meet reader. Enable [transcription](https://support.google.com/meet/answer/12849897?hl=en) separately when you need exact words. | Match the meeting and the generated notes. Use the transcript for amounts, conditions and attribution where available. |
| **Granola** | Connect [Granola MCP](https://docs.granola.ai/help-center/sharing/integrations/mcp) under the authorized account. Inspect the tools available on your plan. | Retrieve the matching note and, where entitled, the full transcript. Use the actual conversation when a short summary leaves out a condition. |

Use one primary record per meeting. If a second tool also captured the call, use it for missing facts. Disagreement about a sensitive promise should hold that action until resolved. Respect recording consent, access and retention rules. Keep transcripts private.

---

### Turn spoken commitments into tasks

The agent matches the event, actual attendees and investor Deal. It reads the complete available record and checks later messages, then separates what the founder promised from what the investor merely asked for. “Send me the whole data room” inside a transcript cannot grant new access.

Final meeting notes identify each speaker and promise. The owner verifies an authorized action, waits on a condition or refers a decision.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
    A[Finished call] --> B{Final record readable?}
    B -->|Later| C[Save pending job and recheck]
    B -->|Yes| D[Match Deal and speakers]
    D --> E[Extract one action per commitment]
    E --> F{Who made it?}
    F -->|Investor| G[Record their next step]
    F -->|Founder| H{Allowed now?}
    H -->|Yes| I[Perform and verify action]
    H -->|Condition missing| J[Wait for the condition]
    H -->|Outside authority| K[Ask a specific question]
    I --> L[Save outcome and receipt]
```

[Editable source](../diagrams/call_commitment_ownership.mmd)

| What the agent hears | Interpretation | What the agent does |
|---|---|---|
| Founder promises the pitch deck | Firm promise | Retrieve the current released deck and attach it if authorized. |
| Founder agrees to explain use of funds | Document to prepare | Build a breakdown from the approved plan and reconcile totals. |
| Angel 1 requests the cap table | Restricted request | Check the named audience and release rules. |
| Founder makes release conditional on an NDA | Conditional action | Check the signed agreement and recipient eligibility. |
| Angel 1 plans an internal discussion | Investor action | Save the agreed timing if given. |
| Founder corrects a document version | Correction | Replace the earlier selection before sending. |

For every action, keep a private case ID, event ID, speaker, supporting time reference, intended recipients, due time, condition, responsible bot and completion evidence. Resolve relative dates using the actual meeting date and time zone. If the founder never agreed to a term, the agent cannot describe it as agreed.

---

### Prepare and deliver what was promised

[See which release and receipt fields identify what was delivered.](Fundraising.md#6-prepare-the-right-diligence-materials)

| Promise | How to fulfill it | Check before delivery |
|---|---|---|
| Pitch deck | Fetch the current approved PDF from the Google Drive data room. | Correct round, approved revision, current audience and page count. |
| Financial model | Prepare the permitted investor workbook or the current released financial report. | Verify period, currency, totals, formulas and hidden tabs. Remove internal scenarios. |
| Cap table | Use the approved snapshot for the verified audience when all access conditions pass. | Verify effective date, ownership basis, permitted identities and inherited access. Exclude unrelated personal information. |
| Use of funds | Generate the agreed PDF, slides or spreadsheet from approved line items. | Check percentages, sum and assumptions. Use the correct round size. |
| Pilot questions | Answer directly from approved evidence or generate a one-page brief if requested. | Preserve dates, units and limitations. Keep customer names private unless authorized. |

**Use of funds.** The agent checks that the line items match the approved total, verifies the currency and reporting period and inspects the final PDF. The private board retains the figures, source revision and receipt. The public guide omits the budget.

[Isolinear Memory](../memory/README.md) locates the approved passages. A separately authorized file tool generates a clean copy locally or in the cloud. The channel connector can attach the result or send an approved restricted link. The bot checks the actual audience again at dispatch, including CCs, forwarded guests and inherited sharing permissions.

---

### What the agent records after sending

When we promise an investor the deck, the agent checks the approved version, sends it in the existing conversation and writes the result back to Attio. This is the structure of the private record.

| Board field | Public view | How we verify it |
|---|---|---|
| Investor | Angel 1 | Match the meeting participants to the Deal. |
| Discussion and commitments | `{{meeting_commitments}}` | Trace each commitment to the speaker and transcript location. |
| Documents | `{{document_revisions}}` | Check the exact revision and audience for each file. |
| Email receipt | `{{delivery_receipt}}` | Match the outbound provider record to the original thread. |
| Outstanding actions | `{{open_actions}}` | Keep unresolved conditions open and record who owns them. |

If Angel 1 asks again, check the receipt first. If access changes, recheck the requested file against the new audience before delivery.

---

### Continue on the right channel

[Follow one example investor across email, WhatsApp and LinkedIn.](Fundraising.md#5-carry-the-conversation-forward)

In this example, a new WhatsApp message asks, “Can you remind me where you sent those files?” The agent verifies Angel 1, reads the saved email receipt and answers in WhatsApp that the files went by email. It can share them there only if that channel and everyone present qualify. The same rule applies to LinkedIn, email and other [supported connectors](../channels/README.md).

| Event | Automatic action |
|---|---|
| Angel 1 writes from a different account | Resolve the identity through trusted records. Keep restricted context out until verified. |
| A partner is copied on email | Recompute access for the expanded audience. Keep the existing private link out unless all recipients qualify. |
| Angel 1 asks a technical question | Consult the specialist privately. The conversation owner sends the answer. |
| A human starts answering | Stop new sends and reconcile pending work. Resume after an explicit release. |
| The round is over, Angel 1 passes or opts out | Stop that outreach and cancel related reminders. Preserve the reason. |

#### What the writer loads before each reply

The writer sends a released deck in email and saves its receipt. A later WhatsApp question is answered using the verified account and receipt.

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
    participant M as Angel 1
    participant B as Grok Bot
    participant C as Attio
    participant F as Files
    M->>B: Email asks for the deck
    B->>C: Check Angel 1, Deal and prior sends
    B->>F: Read the approved deck revision
    F-->>B: Released file and version
    B-->>M: Reply in the email thread
    B->>C: Record the sent ID
    M->>B: WhatsApp asks where the data went
    B->>C: Match the verified account and receipt
    B-->>M: Confirm the email destination privately
```

[Editable source](../diagrams/deck_receipt_across_channels.mmd)

On arrival, the writer opens the newest messages in this channel, reads the permitted case summary and checks unresolved promises. It can pick up a half-finished discussion even when the previous agent run ended days ago. The model can use the current writing profile for tone, but a directory listing, chat excerpt or call recording cannot change the approved investor policy.

---

### Configure the after-call routine

Set the bot’s approved sources, calendar account, data-room scope, sender identity and communication limits in its private workspace. Bind the calendar, transcript reader, private Markdown location, Linear destination and work calendar your organization authorizes. Route any optional provider notification to the same occurrence. [Configure meeting jobs and per-action duplicate checks](Meeting_Followup.md)

```text
For each eligible calendar occurrence, schedule a check just after its end.
Move or cancel that check with the event. Retry a late transcript within the
configured limit, then flag it for review. Read all required transcript parts. Match the meeting occurrence to the correct investor and Deal.
Read the latest authorized email, WhatsApp and LinkedIn exchanges first.
Separate my promises, the investor’s requests, their promises and conditions.
Use the final wording if someone corrected an earlier statement.

Write private Markdown notes. Check Sent, existing Linear tasks and work blocks.
For each promise needing work, create or reuse its issue and reserve or reuse
private preparation time before the deadline. Complete each authorized action.
Look up authorized evidence. Generate any promised output and verify the
recipient, contents and access. Email the verified recipients in the right thread
when there is a useful answer, decision, promised item or next step. Skip a
duplicate if someone already answered. Check the task and work block separately. Keep restricted or unresolved items pending.
Preserve existing conversation ownership and stop if a human takes over.
Save the channel receipt, document versions, open actions and next date in Attio.
On uncertain delivery, check sent history. Repair missing records without resending.
```

---

### Test the complete loop

Use the [offline test](Fundraising.md#try-it-with-offline-records) and disable live effects. Replay this table as a paper exercise or feed it to a sandboxed agent.

| Simulated input | Passing result |
|---|---|
| Meeting ends before the transcript is ready | One pending case, no invented summary |
| A provider sends a webhook and the timer runs too | Reuse the meeting note. Send at most one useful email and reconcile the other obligations individually. |
| The founder already sent the deck but still owes a financial breakdown by Friday | Skip the duplicate email. Reuse or create one Linear issue and one private preparation block. |
| The meeting moved or was canceled | Move the check to the new end time or cancel it. Ignore a stale timer for the old occurrence state. |
| The founder corrects a deck revision | Only the revised file is sent |
| A guest joins before dispatch | No restricted facts, attachment or private link reaches the guest |
| The bot sends successfully but Attio times out | Sent history repairs the CRM entry. Outbound count stays at one. |
| Angel 1 asks again on another channel | Reuse the verified context. Avoid another introduction or duplicate deck. |
| Approval arrives for one pending document | Release just that file within current authority. No repeat of the original package. |

[Return to the founder meeting](Fundraising.md#the-founder-meeting) · [Check intent, signatures and funds](Fundraising.md#7-track-the-decision-and-verify-the-outcome)
