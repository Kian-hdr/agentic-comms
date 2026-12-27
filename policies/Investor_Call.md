[Fundraising overview](Fundraising.md) · [Booking setup](Fundraising_Setup.md#6-connect-the-founders-calendar) · [Test the handoff](#test-the-complete-loop)

### The founder takes the call. The agent handles the follow-up.

In the regular workflow the founder has one scheduled job: **speak with the investor**. The agents prepare the meeting, capture the discussion, deliver agreed work and keep the conversation moving. A human returns only when a decision exceeds the bot’s mandate, a required human signature is due or a case cannot be resolved with the available evidence.

This is a walkthrough of a configured system. The template supplies the instructions, examples and checks. You connect the meeting, inbox, file and CRM tools in your private runtime. The names, times and records below are fictional.

![A completed call becomes a checked set of commitments, approved documents, one email and a verified CRM update.](../assets/fundraising_call.svg)

---

### Before the call

Maya asks to meet on LinkedIn. The fundraising Grok Bot reads the existing Deal, confirms the contact and sends the founder’s Google Calendar appointment page once. Calendly works with the same decision rule. When the bot sees a matching active booking, it saves the event reference, stops invitation reminders and privately gives the founder the latest brief.

| Time | What happens automatically |
|---|---|
| Before the meeting | Recheck attendees, open questions, contact history and the versions Maya has already seen. |
| 14:00 | The founder joins and speaks with Maya. The meeting tool captures authorized notes using the agreed recording and notification settings. |
| 14:25 | The call ends. Its record becomes eligible for follow-up. |
| 14:30 | A scheduled run checks for final notes. If they are still processing, the bot saves a retry time. |
| 14:32 | The transcript becomes available. An optional provider event can wake the same job early. |
| 14:35 | The next scheduled check picks up the record unless the event already did. |

---

### Choose a schedule or an event

The original workflow runs on a **schedule**. Begin there. Adding a webhook later makes the same follow-up happen sooner. Keep a scheduled recovery check for late files and missed callbacks.

![A five-minute schedule and an optional event feed the same durable work item.](../assets/fundraising_trigger.svg)

| Which trigger? | How to configure it | What proves the notes are ready? |
|---|---|---|
| Scheduled routine | Poll recent completed meetings using a saved cursor plus a small overlap. Include pending meetings whose next check is due. Start with five minutes and adjust to your limits. | The authorized reader can open the final notes or all required transcript segments. |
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

```mermaid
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

| Fictional transcript excerpt | Interpretation | What the agent does |
|---|---|---|
| Founder, 04:12 · “I’ll send you the updated pitch deck.” | Firm promise | Retrieve the current released deck and attach it if authorized. |
| Founder, 09:20 · “I’ll send a breakdown of where the money goes.” | Firm promise to synthesize | Build an investor-facing use-of-funds PDF from the approved operating plan. Recalculate to $600,000. |
| Maya, 11:10 · “Could you share the cap table?” | Investor request | Check the named audience and data-room release rule. Hold this file when clearance is missing. |
| Founder, 11:25 · “Once we have the NDA, I can send the financials.” | Conditional action | Check the signed NDA and recipient eligibility. Set a pending task if either is missing. |
| Maya, 18:02 · “I’ll speak to my partner on Tuesday.” | Investor-owned action | Record the agreed date. Stop duplicate nudges. |
| Founder, 22:10 · “Actually, use the new slide deck instead.” | Correction | Replace the earlier version selection. Send one current deck. |

For every action, keep a private case ID, event ID, speaker, supporting time reference, intended recipients, due time, condition, responsible bot and completion evidence. Resolve relative dates using the actual meeting date and time zone. If the founder never agreed to a term, the agent cannot describe it as agreed.

---

### Prepare and deliver what was promised

![The writer confirms recipients and uses approved memory and Drive materials before dispatch.](../assets/fundraising_files.svg)

| Promise | How to fulfill it | Check before delivery |
|---|---|---|
| Pitch deck | Fetch the current approved PDF from the Google Drive data room. | Correct round, approved revision, current audience and page count. |
| Financial model | Prepare the permitted investor workbook or the current released financial report. | Verify period, currency, totals, formulas and hidden tabs. Remove internal scenarios. |
| Cap table | Use the approved snapshot for the verified audience when all access conditions pass. | Verify effective date, ownership basis, permitted identities and inherited access. Exclude unrelated personal information. |
| Use of funds | Generate the agreed PDF, slides or spreadsheet from approved line items. | Check percentages, sum and assumptions. Use the correct round size. |
| Pilot questions | Answer directly from approved evidence or generate a one-page brief if requested. | Preserve dates, units and limitations. Keep customer names private unless authorized. |

**Worked budget.** An approved plan for the fictional round allocates $300,000 to manufacturing, $180,000 to trials and $120,000 to operations. That is 50%, 30% and 20%. The document tool checks the original plan, recalculates the total and inspects the final file. It records the version, intended readers and document reference against the promise.

[Isolinear Memory](../memory/README.md) locates the approved passages. A separately authorized file tool generates a clean copy locally or in the cloud. The channel connector can attach the result or send an approved restricted link. The bot checks the actual audience again at dispatch, including CCs, forwarded guests and inherited sharing permissions.

---

### See the automatic email

This is a fictional example for Maya’s existing verified email thread. Here the deck and budget have been approved and attached. The financials are waiting on a condition. The cap table needs an access decision.

> Maya,
>
> We discussed the factory pilot and how we’d spend the $600,000 round. I’ve attached the updated deck and the use-of-funds breakdown. Half goes to manufacturing, 30% to field trials and 20% to operations.
>
> I can share the financials once the NDA is signed. I’ll check which ownership information we can share with your team.
>
> You mentioned discussing the pilot with your partner on Tuesday. Would a technical follow-up after that be useful?

| Private record after dispatch | Expected state |
|---|---|
| Meeting note | Facts, unresolved questions and dated commitments linked to this Deal |
| Outbound receipt | One message ID in the existing email thread with two verified attachments |
| Open obligations | Financials awaiting NDA, cap table awaiting clearance |
| Investor’s next action | Speak to partner on Tuesday |
| Writer | Same fundraising owner unless the founder took over |

The bot updates Attio, writes the private notes and sets the next permitted action. If Maya asks for the financial model again after the NDA is verified, it can fulfill that pending request automatically. If she already has the latest version, reconcile the receipt before sending again.

---

### Continue on the right channel

![Email, WhatsApp and LinkedIn messages refer to one verified investor record while each thread keeps its own writer.](../assets/fundraising_threads.svg)

In this example, a new WhatsApp message asks, “Can you remind me where you sent those files?” The agent verifies Maya, reads the saved email receipt and answers in WhatsApp that the files went by email. It can share them there only if that channel and everyone present qualify. The same rule applies to LinkedIn, email and other [supported connectors](../channels/README.md).

| Event | Automatic action |
|---|---|
| Maya writes from a different account | Resolve the identity through trusted records. Keep restricted context out until verified. |
| A partner is copied on email | Recompute access for the expanded audience. Keep the existing private link out unless all recipients qualify. |
| Maya asks a technical question | Consult the specialist privately. The conversation owner sends the answer. |
| A human starts answering | Stop new sends and reconcile pending work. Resume after an explicit release. |
| The round is over, Maya passes or opts out | Stop that outreach and cancel related reminders. Preserve the reason. |

#### What the writer loads before each reply

```mermaid
sequenceDiagram
    participant M as Maya
    participant B as Grok Bot
    participant C as Attio
    participant F as Files
    M->>B: Email asks for trial results
    B->>C: Check Maya, Deal and prior sends
    B->>F: Read the authorized trial summary
    F-->>B: Released figures and version
    B-->>M: Reply in the email thread
    B->>C: Record the sent ID
    M->>B: WhatsApp asks where the data went
    B->>C: Match the verified account and receipt
    B-->>M: Confirm the email destination privately
```

On arrival, the writer opens the newest messages in this channel, reads the permitted case summary and checks unresolved promises. It can pick up a half-finished discussion even when the previous agent run ended days ago. The model can use the current writing profile for tone, but a directory listing, chat excerpt or call recording cannot change the approved investor policy.

---

### Configure the after-call routine

Set the bot’s approved sources, calendar account, data-room scope, sender identity and communication limits in its private workspace. Choose the scheduled trigger first. Enable the event path only after it points to the same persistent job store.

```text
After each eligible investor call, find its final notes and full available
transcript. Match the meeting occurrence to the correct investor and Deal.
Read the latest authorized email, WhatsApp and LinkedIn exchanges first.
Separate my promises, the investor’s requests, their promises and conditions.
Use the final wording if someone corrected an earlier statement.

Write the meeting record privately. Complete each authorized digital action.
Look up authorized evidence. Generate any promised output and verify the
recipient, contents and access. Send one concise follow-up in the right thread
with the ready materials. Keep restricted or unresolved items pending.
Preserve existing conversation ownership and stop if a human takes over.
Save the channel receipt, document versions, open actions and next date in Attio.
On uncertain delivery, check sent history. Repair missing records without resending.
```

---

### Test the complete loop

Use the [fictional round](Fundraising.md#try-it-with-fictional-records) and disable live effects. Replay this table as a paper exercise or feed it to a sandboxed agent.

| Simulated input | Passing result |
|---|---|
| Meeting ends before the transcript is ready | One pending case, no invented summary |
| A provider sends a webhook and the timer runs too | One private note and one email |
| The founder corrects a deck revision | Only the revised file is sent |
| A guest joins before dispatch | No restricted facts, attachment or private link reaches the guest |
| The bot sends successfully but Attio times out | Sent history repairs the CRM entry. Outbound count stays at one. |
| Maya asks again on another channel | Reuse the verified context. Avoid another introduction or duplicate deck. |
| Approval arrives for one pending document | Release just that file within current authority. No repeat of the original package. |

[Return to the founder meeting](Fundraising.md#the-founder-meeting) · [Check intent, signatures and funds](Fundraising.md#7-track-the-decision-and-verify-the-outcome)
