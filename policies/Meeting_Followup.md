[Company policy](Company_Communications_Template.md) · [Investor call examples](Investor_Call.md) · [Specialist handoff](../roles/README.md#handoff-checklist) · [Raw response rules](Response_Decision_Table.json)

### Five steps after a company meeting

The calendar starts one follow-up for the actual meeting occurrence. The conversation owner reads the best authorized record, saves a private note, and completes the useful work the participants agreed to. The policy below is ready to copy into a private role. Enable each reader, writer and action only within the operator’s configured scope.

| Step | What the agent does | Evidence to advance |
|---|---|---|
| 1. Schedule the check | Track the exact calendar occurrence and its latest end time. | One active deadline at the verified end plus the configured buffer. |
| 2. Read the meeting record | Retrieve the matching final transcript or authorized notes. | Source identity, revision and coverage support the intended use. |
| 3. Identify the participants and writer | Match actual attendees to the thread, CRM relationship and purpose. | One accountable writer with an accepted claim, or a specific routing hold. |
| 4. Save the private note | Write decisions, questions and commitments in Markdown with attribution. | The saved note can be reopened in the owning private workspace. |
| 5. Carry out the follow-up | Send a useful authorized email, track each open promise and reserve work time where appropriate. | An independent receipt for each completed effect and an owner for each remaining one. |

#### 1. Schedule from the calendar occurrence

On an authorized event creation or update, use a stable occurrence key scoped to the calendar account and owner. For recurring meetings, use the series and original occurrence identifier. For a standalone meeting, use its stable event identifier. A title, a guest name or a rescheduled start time is a poor key.

Keep one pending check at the latest verified end plus the private buffer. A reschedule moves the existing check. A cancellation removes it. Re-read the event revision before running a queued job so an old deadline cannot start follow-up. Ignore the agent’s own calendar work blocks. At the deadline, verify that the call took place. An invitation, elapsed time or booking link alone cannot establish attendance.

If a required record is still processing, retry that occurrence within the configured attempt and time limits. A provider-ready event, if configured, wakes the same job. After the limit, record the missing evidence and route the case for private human review. Keep unrelated calls moving. 🔴 **REDACTED** `[REDACTED:MEETING_SCHEDULE_LIMITS]` covers source-specific buffers and retry limits. Configure equivalents privately.

#### 2. Retrieve and check the complete source

| Available source | How to use it |
|---|---|
| Wispr Notes / Wispr Flow Notetaker | Retrieve the matching meeting under its recording account. Request the full transcript when required and follow each continuation through the last segment. A meeting summary alone is a notes source. [Wispr Flow MCP guide](https://docs.wisprflow.ai/articles/9551372685-connect-an-mcp-client-to-wispr-flow) |
| Gemini Notes / Google Meet | A GPT with authorized Calendar, Meet and Drive connections can use the calendar event to locate the matching artifact where the connected tools expose it. Identify whether the artifact is Gemini notes or an actual transcript. Check the completed transcript separately when required. [Gemini meeting notes](https://support.google.com/meet/answer/14754931) · [Meet transcription](https://support.google.com/meet/answer/12849897) |
| Granola | Retrieve the matching note under the authorized account. Request the full transcript when the connector and entitlement support it. Verify the returned coverage before relying on exact statements. [Granola MCP](https://docs.granola.ai/help-center/sharing/integrations/mcp) |
| Another authorized provider | Match occurrence, recording account, participants, time overlap, artifact type and final revision. Confirm that the connector can actually read the required content. |

**Transcript path.** Read all pages and segments. Check for gaps, truncated text, unclear speakers and later corrections. Try an authorized copy of the same recording for a missing segment. Leave any remaining gap explicit. If the role requires a full transcript, retry or hold until that requirement is met. A summary cannot fill in missing words, conditions, numbers or ownership.

**Notes-only path.** When the role explicitly allows notes for routine follow-up, label the source as notes. Use them for supported topics or an ordinary answer independently grounded in an approved source. Exact quotations, amounts, deadlines, promises, disputed terms and their speakers need evidence that verifies the detail in question. Hold any dependent action when that evidence is missing. Honor the configured consent, access and retention rules for all sources.

#### 3. Resolve the participants, matter and owner

Compare actual participation, verified identities and addresses, the prior conversation, the exact CRM opportunity and the substance of the discussion. Invited guests may have been absent. A shared email domain, a title or a majority of attendees cannot determine the owner.

| Verified purpose | Accountable writer |
|---|---|
| Fundraising, including an investor introduction | Investor Relations. Link the occurrence and existing investor matter. Verify the exact recipients for any material. |
| Customer discussion for a specific opportunity | The sales bot assigned to that customer and project. Use that project’s release and commercial rules. |
| General, mixed or unresolved | Inbox coordinates the unresolved classification. Preserve any existing writer until an authorized handoff is accepted. Hold audience- or project-dependent actions while resolving the scope. |

An adviser can return facts to the current writer. For a real transfer, the specialist must accept the named case and scope, and the ownership store must confirm the new exclusive writer. Verify pending actions and the previous writer’s release before dispatch.

#### 4. Save the private meeting note

Upsert one Markdown note for the occurrence in its owning private meeting folder. Include the event and source references, source type and coverage, actual attendees, purpose, decisions, open questions, agreed deadlines and responsible owners. Separate **our promises**, **the other party’s actions** and **requests nobody accepted**. Attribute material commitments to a speaker and source position. Keep restricted transcript excerpts, addresses, tokens and provider receipts in their authorized private stores.

Reopen the saved note and verify the occurrence and contents. A later source revision updates the same note with its correction and provenance. Reassess only the obligations affected by the new evidence.

#### 5. Complete and verify each effect independently

| Effect | Before acting | Read back |
|---|---|---|
| Email | Check the actual thread, Sent, drafts, scheduled messages, human activity and exact audience. Send automatically when a useful answer, agreed item or confirmed next step is ready and authorized. Skip an empty courtesy recap. | Confirm the message in the intended thread with the correct recipients and material. A timeout requires reconciliation before a retry. |
| Linear issue | For each explicit, outstanding company-side promise that needs work, find or create the native issue in the responsible team. Include scope, source, accountable owner, dependencies, estimated work and verified due date. | Reopen the issue and check its ID, project, owner and deadline. The other party’s promise stays with that party. |
| Private calendar work block | Find existing work for the same commitment. Check the owner’s availability and reserve sufficient time before the deadline. Split the work when necessary. Use a private title and exclude the counterparty. | Reopen the block and verify calendar, privacy, duration, busy time and association with the commitment. |
| CRM and notes | Update only supported facts and link the actual receipts to the correct matter. | Read the saved fields and note independently. Missing bookkeeping after a confirmed email calls for a record repair. |

Use a stable operation key for **each** effect, scoped to the occurrence, specific obligation and effect type. Persist the intended action before a provider write. Search earlier receipts and provider state across runs and writers. Store the confirmed provider reference afterward. If two runs overlap, only the one holding the reservation may perform that effect. Hold a disputed outcome for reconciliation. Missing permission for one effect leaves other independently authorized work eligible.

**Fictional example.** The founder promises to send a released deck and prepare a cost breakdown by Friday. The investor says they will circulate the deck internally. Match the exact meeting date and time zone to resolve “Friday.” Verify the current released deck and every intended recipient. Investor Relations can send it in the existing thread and acknowledge the breakdown’s agreed due date. The email must describe the breakdown as pending. It cannot grant access to new recipients. Create or reuse one Linear issue for the breakdown and reserve the necessary time on the founder’s private calendar before Friday. Record the investor’s circulation plan as their action. If the founder already sent the follow-up email, suppress duplicate email and still check for the missing issue, work block and note. An explicit takeover or stop covering those internal effects also governs them.

---

### When one investor refers another

Investor A introduces Investor B. Verify the referring exchange, named participants, actual investing entity and purpose. Link the referral privately to A’s relationship. Match or create B’s own relationship and any distinct opportunity after checking existing records. Keep each participant’s history, originating thread, permissions, suppression and owner separately. Link a shared matter by reference only when the evidence supports it.

An introduction in a group thread changes the audience. Share only information appropriate for everyone present. A can introduce B without permission to forward A’s private history, share the deck with B, or grant room access. Investor Relations owns the fundraising work through the existing writer or an accepted transfer. If B raises a separate customer matter, seek acceptance from the assigned sales owner before transferring that matter. Refresh the relevant thread, claim and audience before the next reply.
