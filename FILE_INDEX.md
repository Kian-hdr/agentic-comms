### File index

Every listed path is relative to this file. Read Markdown for explanations, JSON for rules and fixtures, and Mermaid source for diagram labels and connections. Image descriptions below give text-only readers the subject of each illustration.

---

### Guides and instructions

- [AGENTS.md](AGENTS.md) · Agent entry point
- [CONTRIBUTING.md](CONTRIBUTING.md) · Working on a private copy
- [FILE_INDEX.md](FILE_INDEX.md) · Complete file catalog for this copy.
- [INDEX.md](INDEX.md) · Agentic Comms
- [README.md](README.md) · Agentic Comms
- [SETUP-PROMPT.md](SETUP-PROMPT.md) · One prompt to set up the system
- [architecture/README.md](architecture/README.md) · Follow one message through the system
- [channels/README.md](channels/README.md) · Channel directory
- [channels/email/README.md](channels/email/README.md) · Email with Gmail
- [channels/linkedin/README.md](channels/linkedin/README.md) · LinkedIn direct messages with ConnectSafely
- [channels/whatsapp/README.md](channels/whatsapp/README.md) · WhatsApp with WasenderAPI
- [costs/README.md](costs/README.md) · What it costs to run
- [integrations/README.md](integrations/README.md) · Connect your agent to the right tools
- [integrations/grokbot/README.md](integrations/grokbot/README.md) · Ask a specific Grok Bot a private question
- [memory/README.md](memory/README.md) · Memory for communication agents
- [memory/examples/README.md](memory/examples/README.md) · Fictional reference notes
- [policies/Company_Communications_Template.md](policies/Company_Communications_Template.md) · Company communications operating policy
- [policies/Fundraising.md](policies/Fundraising.md) · How we run fundraising at Exlumina
- [policies/Fundraising_MCPs.md](policies/Fundraising_MCPs.md) · Fundraising MCP directory
- [policies/Fundraising_Setup.md](policies/Fundraising_Setup.md) · Set up an autonomous fundraising inbox
- [policies/Investor_Call.md](policies/Investor_Call.md) · The founder takes the call. The agent handles the follow-up.
- [policies/Investor_Research.md](policies/Investor_Research.md) · Find the right investor
- [policies/Meeting_Followup.md](policies/Meeting_Followup.md) · Five steps after a company meeting
- [policies/README.md](policies/README.md) · Build a communication policy from memory
- [policies/Response_Routing.md](policies/Response_Routing.md) · How should the agent respond?
- [relay/README.md](relay/README.md) · Deploy a webhook receiver on Cloudflare Workers
- [roles/README.md](roles/README.md) · Roles, routines and voice
- [roles/voice/README.md](roles/voice/README.md) · How your agent talks to each person (persona.md)
- [sandbox/README.md](sandbox/README.md) · Try fictional conversations
- [setup/README.md](setup/README.md) · From a blank workspace to a first reply
- [skills/communication-policy/SKILL.md](skills/communication-policy/SKILL.md) · Handle an assigned conversation
- [troubleshooting/README.md](troubleshooting/README.md) · Troubleshooting a conversation

---

### Rules and examples

- [policies/Response_Decision_Table.json](policies/Response_Decision_Table.json) · Machine-readable JSON
- [sandbox/messages.json](sandbox/messages.json) · Machine-readable JSON
- [sandbox/policy.json](sandbox/policy.json) · Machine-readable JSON

---

### Editable diagrams

- [diagrams/application_fit_outcomes.mmd](diagrams/application_fit_outcomes.mmd) · A verified current opening leads to recruiting. A documented future fit supports a soft decline, verified absence of fit supports a firm decline, and uncertainty calls for research.
- [diagrams/call_commitment_ownership.mmd](diagrams/call_commitment_ownership.mmd) · Final meeting notes identify each speaker and promise. The owner verifies an authorized action, waits on a condition or refers a decision.
- [diagrams/channel_intake_identifiers.mmd](diagrams/channel_intake_identifiers.mmd) · WhatsApp, LinkedIn and Gmail supply different identifiers. One receiver verifies new events before routing them to the owning bot.
- [diagrams/choose_new_thread_owner.mmd](diagrams/choose_new_thread_owner.mmd) · An existing conversation retains its writer. New quotes go to Sales, applications to Recruiting, and other requests to Inbox.
- [diagrams/concurrent_thread_claims.mmd](diagrams/concurrent_thread_claims.mmd) · Sales wins the thread claim. The shared store refuses Support’s competing claim and prevents a duplicate response reservation.
- [diagrams/deck_receipt_across_channels.mmd](diagrams/deck_receipt_across_channels.mmd) · The writer sends a released deck in email and saves its receipt. A later WhatsApp question is answered using the verified account and receipt.
- [diagrams/discount_decision.mmd](diagrams/discount_decision.mmd) · A buyer can supply a missing order ID. Sales checks eligibility and its discount limit, and refers an exception to the owner.
- [diagrams/exclusive_writer_transfer.mmd](diagrams/exclusive_writer_transfer.mmd) · The thread store transfers ownership to Support and rejects a late Sales attempt using the old revision.
- [diagrams/fundraising_routines.mmd](diagrams/fundraising_routines.mmd) · Research, inbound replies and reminders reach the fundraising writer. Stops, material requests and confirmed bookings lead to different actions.
- [diagrams/fundraising_thread_owner.mmd](diagrams/fundraising_thread_owner.mmd) · A known conversation returns to its owner. An authorized first contact creates a thread for a single writer that follows later replies.
- [diagrams/gmail_history_push.mmd](diagrams/gmail_history_push.mmd) · A Gmail history notification wakes the receiver, which lists changes since its cursor and wakes the bot only for new inbound messages.
- [diagrams/hiring_need_and_evidence.mmd](diagrams/hiring_need_and_evidence.mmd) · Clarify an unspecified role. Check current and future fit separately, then share an application path, decline for now, decline firmly or verify missing evidence.
- [diagrams/human_decision_or_takeover.mmd](diagrams/human_decision_or_takeover.mmd) · After a decision or release of takeover, recheck whether the thread was answered and whether the same order and terms still apply.
- [diagrams/inbound_event_sequence.mmd](diagrams/inbound_event_sequence.mmd) · The receiver saves one event, the bot reads the current thread and permitted memory, then reserves a reply and records delivery evidence.
- [diagrams/inbound_reply_decision.mmd](diagrams/inbound_reply_decision.mmd) · Ignore duplicates and respect takeover and opt-outs. A supported answer can be sent, while a missing fact goes to the sender, specialist or decision maker.
- [diagrams/inbox_setup_sequence.mmd](diagrams/inbox_setup_sequence.mmd) · Define scope, prepare private records and test offline. Authorized live setup then binds the runtime, verifies the first response and permits expansion.
- [diagrams/intake_wake_and_send_receipts.mmd](diagrams/intake_wake_and_send_receipts.mmd) · An HTTP acknowledgement, a routine wake and a provider send receipt establish different facts. Reconcile sent history when delivery is ambiguous.
- [diagrams/investing_entity_research.mmd](diagrams/investing_entity_research.mmd) · Round records and permitted public evidence establish who invested. Personal and fund mandates are assessed separately, with ambiguous cases held for research.
- [diagrams/investment_outcome_evidence.mmd](diagrams/investment_outcome_evidence.mmd) · A pass, an agreed reminder and active interest produce different next steps. Proposed amounts, signed instruments and reconciled receipts are tracked separately.
- [diagrams/investor_qualification.mmd](diagrams/investor_qualification.mmd) · Check existing contact and suppression, then verify the thesis, entry stage, check size and region before saving a qualified opportunity.
- [diagrams/linkedin_message_routing.mmd](diagrams/linkedin_message_routing.mmd) · A LinkedIn notification reaches the receiver. The owner checks the thread and policy, replies when authorized, and verifies the sent message.
- [diagrams/memory_lookup_permissions.mmd](diagrams/memory_lookup_permissions.mmd) · The writer retrieves only permitted facts, checks currency and sharing rights, and verifies channel access before recording the result.
- [diagrams/missing_event_recovery.mmd](diagrams/missing_event_recovery.mmd) · Provider history can recover a missed event. Already-sent replies are skipped, and an ambiguous send is reconciled or held.
- [diagrams/owner_exception_two_threads.mmd](diagrams/owner_exception_two_threads.mmd) · Sales holds an exception on one thread while answering another. A one-order approval requires a final check on the original thread.
- [diagrams/provider_queue_and_connector.mmd](diagrams/provider_queue_and_connector.mmd) · A provider event travels through the receiver and queue. The assigned bot uses its connector and approved memory, then checks policy before sending.
- [diagrams/request_and_responsible_team.mmd](diagrams/request_and_responsible_team.mmd) · First check stops, duplicates, delivery and ownership. Route applications to recruiting, employee matters to the people team, investment to investor relations and purchases to the customer team.
- [diagrams/return_policy_evidence.mmd](diagrams/return_policy_evidence.mmd) · The bot finds the current return policy for a general question and verifies the buyer and item for an order-specific answer.
- [diagrams/same_person_two_channels.mmd](diagrams/same_person_two_channels.mmd) · Match the order and identity before carrying permitted facts between email and WhatsApp. Each conversation retains its own writer.
- [diagrams/specialist_advice.mmd](diagrams/specialist_advice.mmd) · Support advises Sales on warranty coverage. Sales remains the only writer and answers the buyer in the same thread.
- [diagrams/thread_state_transitions.mmd](diagrams/thread_state_transitions.mmd) · A thread moves through claim, reservation and delivery. A timeout requires reconciliation, while takeover requires an authorized return.
- [diagrams/trace_a_missing_reply.mmd](diagrams/trace_a_missing_reply.mmd) · Trace a missing reply through provider intake, callback, routine and writer checks, then compare the receipt with the conversation.
- [diagrams/transfer_writer_revision.mmd](diagrams/transfer_writer_revision.mmd) · A pending reply must be resolved before transfer. A new ownership revision authorizes Support and prevents the previous Sales writer from sending.
- [diagrams/voice_by_audience.mmd](diagrams/voice_by_audience.mmd) · Permitted examples lead to distinct service and personal wording for the same closing time.
- [diagrams/webhook_delivery_retries.mmd](diagrams/webhook_delivery_retries.mmd) · The receiver acknowledges only after storage. Failed routine delivery retries the same reference and unresolved failures require reconciliation.
- [diagrams/webhook_reminder_or_digest.mmd](diagrams/webhook_reminder_or_digest.mmd) · New messages wake their owner. Agreed reminders recheck timing and permission, while requested digests summarize completed outcomes.
- [diagrams/webhook_to_whatsapp_reply.mmd](diagrams/webhook_to_whatsapp_reply.mmd) · A new WhatsApp message wakes its owner after deduplication. The owner checks facts, reserves one reply and records the provider receipt.
- [diagrams/whatsapp_delivery_sequence.mmd](diagrams/whatsapp_delivery_sequence.mmd) · WasenderAPI delivers a WhatsApp event. The receiver verifies and saves it, and the thread owner uses the connector to reply and check status.

---

### Illustrations

- [assets/agentic_comms.svg](assets/agentic_comms.svg) · One inbox routes conversations to three agents, shown as blue, violet and amber endpoints.
- [assets/call_guide.svg](assets/call_guide.svg) · How call follow-up works
- [assets/fundraising_call.svg](assets/fundraising_call.svg) · In a fictional transcript, a founder promising the deck creates a delivery task. An investor asking for the cap table creates an access question. Check the speaker and conditions before turning either line into an action.
- [assets/fundraising_discovery.svg](assets/fundraising_discovery.svg) · In a fictional round announcement, Fund A participated and its partner announced the deal. Credit the fund. A separate angel opportunity needs evidence that the partner invested personally. If attribution is unclear, keep researching.
- [assets/fundraising_files.svg](assets/fundraising_files.svg) · Pair the release record with the channel receipt. Match the exact file revision, permitted audience and delivery method before sending. Save the verified recipient, thread and provider receipt afterward.
- [assets/fundraising_guide.svg](assets/fundraising_guide.svg) · How fundraising works
- [assets/fundraising_handoff.svg](assets/fundraising_handoff.svg) · Sending an appointment link leaves the invitation pending. Match an active booking to the investor and event, then stop reminders and give the founder the attendee list and open questions.
- [assets/fundraising_overview.svg](assets/fundraising_overview.svg) · On a qualified opportunity the scout verifies fit and the writer briefs the founder. The founder takes the call. The writer returns to the thread to deliver the agreed work.
- [assets/fundraising_score.svg](assets/fundraising_score.svg) · A qualitative matrix compares alignment with the round on the horizontal axis and investor engagement on the vertical axis. A strong match alone can still have no direct signal. A deck request changes the work owed, even when fit remains unclear.
- [assets/fundraising_setup.svg](assets/fundraising_setup.svg) · Check source and workspace permissions before turning on actions. Read a known Deal from the intended CRM, a permitted announcement, the prior message in the intended mailbox, an approved file revision, and an existing event on the founder calendar.
- [assets/fundraising_threads.svg](assets/fundraising_threads.svg) · Example history. Email delivers the approved deck. On WhatsApp, the writer checks that email receipt before answering where it went. On LinkedIn, a meeting request gets the approved booking page after identity and eligibility checks.
- [assets/fundraising_trigger.svg](assets/fundraising_trigger.svg) · Schedule one check just after this calendar occurrence ends. Moving the meeting moves that check, and cancellation removes it. A transcript-ready event can wake the same job. If notes are late, retry within the configured limit. Use a recovery schedule only for missed work.
- [assets/idle_hour.svg](assets/idle_hour.svg) · A scheduled agent wakes the model 12 times in one hour. Code that checks every five minutes makes 12 API calls and starts the model zero times. A webhook receives no messages and starts the model zero times.
- [assets/model_starts.svg](assets/model_starts.svg) · A model checking every five minutes starts 8,640 times. A webhook with 20 eligible messages a day starts it 600 times. Both bars begin at zero.
- [assets/owner_decision.svg](assets/owner_decision.svg) · Sales can offer up to 5%. When a buyer asks for 10%, Sales asks the owner once. A follow-up updates the same case while other customers keep getting replies. The owner approves this order only. Sales rechecks the order and thread before replying.
- [assets/polling_vs_webhook.svg](assets/polling_vs_webhook.svg) · Polling makes three requests from the agent to the server. Each time the server replies no. With a webhook, the server sends one notification to the agent when a new message arrives.
- [assets/reply_ownership.svg](assets/reply_ownership.svg) · Sales starts as the writer. Advice from Support leaves Sales in charge. A transfer makes Support the sole writer. When a human takes over, only that person can reply until they release the thread.
- [assets/research_guide.svg](assets/research_guide.svg) · How we qualify investors
- [assets/setup_isolinear.svg](assets/setup_isolinear.svg) · Set up Isolinear Memory
- [assets/star_view_galaxy.webp](assets/star_view_galaxy.webp) · Explore the full galaxy of linked notes in Star View for Obsidian
- [assets/thread_claim.svg](assets/thread_claim.svg) · A buyer asks for a quote for 20 units. Sales claims A and replies. The run ends but the shared store keeps the claim. When the buyer asks about 50 units, Sales wakes again. Sales reserves the reply and a duplicate attempt stops.
- [assets/thread_routing.svg](assets/thread_routing.svg) · Sales claims thread A about a quote, Hiring claims B about a job and Support claims C about a repair. In each row the first message and the next message go to the same bot. If a buyer mentions a job in A, Sales still owns that conversation.
- [assets/voice_profile.svg](assets/voice_profile.svg) · A private profile describes the owner's outgoing writing. For the question Can we do four, an available slot leads to a booking question. A confirmed booking gets a short confirmation.
- [assets/webhook_guide.svg](assets/webhook_guide.svg) · How to set up webhooks
- [assets/webhook_timing.svg](assets/webhook_timing.svg) · Sales checks an empty inbox at 10:00. With five-minute checks, the 10:01 stock question waits four minutes and the 10:02 quantity waits three. Sales reads both at 10:05. A webhook can alert Sales separately at 10:01 and 10:02.

---

### Implementation and tests

- [architecture/ledger.py](architecture/ledger.py)
- [architecture/test_ledger.py](architecture/test_ledger.py)
- [integrations/grokbot/bridge.py](integrations/grokbot/bridge.py)
- [integrations/grokbot/server.py](integrations/grokbot/server.py)
- [integrations/grokbot/test_bridge.py](integrations/grokbot/test_bridge.py)
- [integrations/grokbot/test_mcp.py](integrations/grokbot/test_mcp.py)
- [relay/events.mjs](relay/events.mjs)
- [relay/events.test.mjs](relay/events.test.mjs)
- [relay/runtime.test.cjs](relay/runtime.test.cjs)
- [relay/worker.mjs](relay/worker.mjs)
- [sandbox/demo.py](sandbox/demo.py)
- [scripts/check.py](scripts/check.py)
- [scripts/check_diagram_geometry.mjs](scripts/check_diagram_geometry.mjs)
- [scripts/file_index.py](scripts/file_index.py)
- [scripts/install_memory.py](scripts/install_memory.py)

---

### Repository files

- [.github/workflows/diagram_checks.yml](.github/workflows/diagram_checks.yml)
- [.github/workflows/grokbot_bridge.yml](.github/workflows/grokbot_bridge.yml)
- [.gitignore](.gitignore)
- [LICENSE](LICENSE)
- [integrations/grokbot/requirements.txt](integrations/grokbot/requirements.txt)
- [llms.txt](llms.txt)
- [relay/wrangler.jsonc](relay/wrangler.jsonc)
- [scripts/package-lock.json](scripts/package-lock.json)
- [scripts/package.json](scripts/package.json)
