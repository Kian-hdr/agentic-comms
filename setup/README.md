[Overview](../README.md) · [Prompt](../SETUP-PROMPT.md) · [Costs](../costs/README.md)

### From a blank workspace to a first reply

Use the [copy prompt](../README.md#copy-setup-prompt) to have an agent do the work, or follow these steps yourself. Both routes use the same checks. If your account is already connected, start at the first check you cannot prove. Keep any existing holds in place.

The running example is one shop bot answering questions about pickup. The [message walkthrough](../README.md#what-happens-between-the-webhook-and-the-reply) explains what each tool does.

Define scope, prepare private records and test offline. Authorized live setup then binds the runtime, verifies the first response and permits expansion.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
    A["1 · Pick an inbox and budget"] --> B["2 · Prepare private files"]
    B --> C["3 · Test the policy offline"]
    C --> D{Authorized for live use?}
    D -->|Sandbox| E[Stop with simulated replies]
    D -->|Live| F["4 · Prepare the runtime"]
    F --> G["5 · Bind one account and writer"]
    G --> H["6 · Verify the first reply"]
    H --> I["7 · Add a voice or another inbox"]
    classDef live fill:#223241,stroke:#80b8de,color:#edf1f5
    classDef test fill:#312c40,stroke:#b6a2dd,color:#edf1f5
    class F,G,H,I live
    class E test
```

[Editable source](../diagrams/inbox_setup_sequence.mmd)

---

### 1. Pick one inbox and a budget

Choose one account you control. If you have an existing deployment, record its sender, owner, trigger, suppression list, pending replies and pause state before adding any automation. Reuse an existing writer for the same inbox.

| Your goal | What you need now | Where to stop |
|---|---|---|
| Learn the policy in a sandbox | A local copy, Python 3.9+ and the fictional examples | Finish step 3. Leave real connectors and sending disabled. |
| Run a live inbox | One approved account, a runtime, provider access and a place to record receipts | Verify step 6 before personalizing or expanding. |

For a live inbox, pick [WhatsApp](../channels/whatsapp/README.md), [LinkedIn](../channels/linkedin/README.md) or [email](../channels/email/README.md). Check [subscriptions and usage](../costs/README.md) against the tools you already have. Confirm the plan supports both inbound events and replies. Resolve the monthly and annual spend before subscribing.

**Checkpoint.** You know which mode to follow. For live use, you can name the operator, account, budget and current writer.

[Continue to step 2](#2-prepare-a-private-workspace)

---

### 2. Prepare a private workspace

If the setup agent has already prepared a private copy, reuse it. Otherwise [create a private repository from this template](https://github.com/Kian-hdr/agentic-comms/generate) and clone its URL from the Code menu. Alternatively, use the public source directly with the following commands.

```sh
git clone https://github.com/Kian-hdr/agentic-comms.git
cd agentic-comms
```

Keep account records, source notes, private rules and secrets in a separate workspace. Give the agent a pinned copy of the guides or install the [memory bundle](../memory/README.md) into a folder it may read. Use a new private destination or keep your existing index if you already installed the guides.

```sh
python3 scripts/install_memory.py "$HOME/PrivateNotes/Notes"
```

The installer copies the reference material and prints the index path. Use that path to check the bot can read the guides. Keep executable tests in the source checkout. A hosted bot will need a private copy it can reach when your laptop is offline.

**Checkpoint.** You can open the instructions from the intended workspace and a private note stays outside the Git checkout.

[Continue to step 3](#3-define-what-the-bot-may-decide)

---

### 3. Define what the bot may decide

Run the [fictional policy exercise](../sandbox/README.md) before connecting an account. It uses a local rules file and does not send messages.

```sh
python3 sandbox/demo.py
```

Look for an answer about Friday pickup and an escalation for a 10% discount. The supplied limit is 5%. In a disposable copy of [the sandbox policy](../sandbox/policy.json), change the limit to 10 and run the same command again. The eligible request should now get a direct reply. That change affects only the demonstration.

**Sandbox checkpoint.** You can explain the two outcomes. Stop here for offline use. You can revise the [example rules](../policies/README.md), try different cases or [test a voice](../sandbox/README.md#ask-an-agent-for-a-voice-test) without touching live accounts.

[Set up meeting follow-up and referrals](../policies/Meeting_Followup.md) when the inbox also handles calls. Test transcript access and each downstream action under the intended account.

#### Write the operating policy for the live bot

Start with the [prefilled company communications policy](../policies/Company_Communications_Template.md). Keep the defaults that apply, then bind your private owners, sources and permissions. Use the [visual guide](../policies/Response_Routing.md) to walk through one common request and one case where the evidence changes the answer. Give the agent the [raw decision table](../policies/Response_Decision_Table.json) from the same revision. In the private workspace, bind the selected rules to real evidence sources and approved reply wording.

Use the [role files](../roles/README.md), [policy interview](../policies/README.md) and [memory map](../memory/README.md). Set the operator’s actual discount limit, permitted facts, escalation contact and human takeover behavior. Choose a default tone. The optional WhatsApp profile comes after the reply check.

For example, the fictional shop can explain appointment rules and ask which branch the customer means. It may book only after the customer agrees and the calendar confirms availability. For private memory, test a fictional buyer alone and again with an unknown guest. Only facts authorized for everyone belong in the group.

A bot needs a factual lookup and an actual decision procedure. A memory search result saying “we once offered a 20% discount” can suggest a setup question. Only the active delegation rule grants permission to offer that rate again.

A policy skill is a folder containing a SKILL.md entry point. Copy the [skill](../skills/communication-policy/SKILL.md) together with its linked guides into your private bot knowledge. Keep the relative paths intact. When a platform imports only the skill directory, replace the relative links in the private copy with addresses the bot can read through its file connector. Ask the bot to retrieve the specific rule for a hiring inquiry and name its revision. Check that a new routine can find it without the original setup chat.

**Checkpoint.** The role has an approved fact source, a rule for a missing detail and a limit that triggers a specific handoff. The recipient checks produce the expected public and private answers.

[Continue with live setup](#4-set-up-one-runtime)

---

### 4. Set up one runtime

Choose **one** option below. The runtime keeps the bot available between messages. The connector gives it access to the selected inbox. Prepare the runtime and keep the new route inactive while you configure it.

| Runtime | What starts the work | What to configure |
|---|---|---|
| Grok Bot | A native routine with a webhook trigger, or eligible native mail trigger | Standing role, private knowledge, account connectors and routine |
| Codex | A supervised runner receives a job from your queue and invokes a noninteractive session | Private working directory, scoped MCP tools, instructions and durable receipt storage |
| Claude or another agent | An authorized host integration, queue consumer or equivalent event runtime | Supply the same knowledge and operations through that host’s tools |

A local runtime needs an online process to receive work. To keep it running while your laptop sleeps, host the receiver, runtime, memory and connectors somewhere the agent can reach. A cloud webhook alone cannot wake a powered-off local tool.

#### Grok Bot

**Using Codex too?** Follow the [Codex and Grok Bot tutorial](../integrations/grokbot/README.md). You can test a private question before connecting an inbox. Leave the inbox trigger and its permissions separate. Shared memory is optional.

1. Create or reuse one inbox bot in your Grok workspace. Give it the [role instructions](../roles/README.md) and authorized access to the installed Markdown. Add specialists only where the rules or access differ.
2. Identify the required tools and read the [MCP servers](https://docs.grok.com/grok-bot/mcp) guide. MCP is the interface the bot uses to call a provider’s tools. Save the list of required operations, then bind the account in step 5.
3. Ask the bot to create a [webhook routine](https://docs.grok.com/grok-bot/routine-triggers) with the instruction below. Open the saved routine. Put its POST URL and bearer key into the relay’s secret store. Use the key alone for the example’s ROUTINE_KEY. Keep the URL private too.
4. Reopen the saved routine and check its role and trigger. Leave the new writer paused until the account and trigger checks in step 5 pass.
5. For the pilot, send events to one routine. The [example relay](../relay/README.md) targets a single routine per deployment. [Assign specialists](../roles/README.md) after you can verify the pilot.

**Routine instruction to adapt**

> On a webhook, validate the event reference against my assigned account. Read AGENTS.md and my role, retrieve the current thread through the bound connector and claim it in the private conversation store. Apply current policy and authorized memory. Reply once in the same conversation when allowed. Record the result. If a send is uncertain, check the thread before doing anything else. Escalate only unresolved decisions. Do not send a summary unless I enabled it.

#### Codex

Open the private workspace, load the [startup instructions](../SETUP-PROMPT.md) and check the available tools with `codex mcp list`. Record any missing inbox tools for step 5. If you have an existing deployment, reuse its queue and writer.

For unattended operation, have a private consumer lease a job, place its opaque identifier in the input and run a fixed instruction such as `codex exec "Handle the next assigned inbox event using AGENTS.md"` in the configured project. Bind the job through a runner-specific tool. Keep untrusted text out of command arguments. Use [noninteractive mode](https://developers.openai.com/codex/noninteractive/) and restrict writes to the approved tools. The process exit code cannot prove a message was sent. If Grok Bot owns the thread, Codex can prepare policy updates or advise it without sending.

#### Claude and other agents

For Claude Code, open the folder and point its private project instructions at AGENTS.md. Use [Claude Code’s MCP configuration](https://code.claude.com/docs/en/mcp) to add the required tools. With a chat-only agent, attach the linked Markdown files, ask for a checklist and perform provider actions in their dashboards. Verify support for background runs and tool access in the actual runtime.

**Checkpoint.** Reopen the runtime and confirm it can read the role and policy. You know which trigger will wake it and how to stop it. Continue to step 5 for account binding.

[Continue to step 5](#5-connect-the-selected-account)

---

### 5. Connect the selected account

Use only the channel guide for your pilot. In each guide, complete account access and the receiver configuration first. Wait to activate the new route until the writer and permissions below are verified. Preserve any active human takeover.

| Channel | Prepare | What to verify |
|---|---|---|
| [WhatsApp](../channels/whatsapp/README.md) | Pair the intended session and attach the provider tools | Session identity, inbound ID and original chat |
| [LinkedIn](../channels/linkedin/README.md) | Select the connected account and subscription | Matching author, conversation and same-thread reply permission |
| [Email](../channels/email/README.md) | Select one native trigger or mailbox adapter | Exact mailbox, permitted sender and thread lookup |

For a dashboard step, use the walkthrough below or navigate the provider’s site yourself. Keep credentials in the supported private fields.

#### Bind the provider tools

For a hosted bot, add the authorized channel connector in the bot’s own workspace and confirm it is available to the saved routine. For Claude Code, use the configured MCP client in the same project that will run the role. For Codex, follow the binding example below.

For **Codex**, check existing connections with `codex mcp list`. If this provider is missing, set `CHANNEL_MCP_URL` to its documented endpoint. For a server with OAuth, run:

```sh
codex mcp add channel --url "$CHANNEL_MCP_URL"
codex mcp login channel
codex mcp list
```

For bearer authentication use the client’s supported token environment reference instead of the OAuth login. Use distinct names for separate accounts. See [Codex MCP configuration](https://developers.openai.com/codex/mcp/).

#### Use Skydive for dashboard setup

[OpenAI Skydive](https://openai.com/index/meet-skydive/) is useful when setup moves from code into a provider’s dashboard. If it’s available in your ChatGPT desktop app for macOS, use it alongside you to find the connected account, open the webhook or MCP settings, fill in public endpoint URLs and check the saved settings. Availability depends on your plan and region. Keep repo edits and repeatable commands in the setup agent.

| Step | How to handle it |
|---|---|
| Find the right dashboard | Open the provider’s official site. Confirm the account, workspace and intended sender before changing settings. |
| Connect an account | Use the provider’s normal consent screen. Review the requested scopes and complete passkeys, codes, account verification and required approvals yourself. |
| Move a key or signing secret | Have the assistant navigate to the credential field. Pause it while the key is displayed or copied. Enter it yourself through the destination’s secret field or approved secret manager. Keep the value out of chat, screenshots, command history and Git. |
| Check the saved setup | Reopen the configuration after the secret is masked. Confirm the correct account, endpoint, enabled event and scope. Use a read-only check or a fictional test event where supported. |

Copy this into Skydive when you reach a dashboard step. Replace the bracketed fields with the service you’re configuring.

```text
Help me configure [provider] in its official dashboard.
Use only my selected account and workspace.
Find the webhook or connector settings.
Fill in the non-secret settings from the guide.
Stop for sign-in, scope consent, required approval,
payment or any API key or signing secret.
After I enter the secret, verify the saved settings
without reading or showing its value.
```

If a dashboard blocks a step, use the provider’s documented recovery or approval process. If Skydive is unavailable, follow the same steps by hand.

#### Check the account before enabling dispatch

Ask your setup agent to map the operations it actually sees. A connector can support reading while lacking permission to reply.

> List the authorized operations for each connected inbox, their required account, message and conversation parameters and the response field that confirms submission. Write the mapping in my private Sources.md. Mark an unsupported operation as unavailable. Choose the same-thread reply operation for an existing inbound conversation. Use the sender identity returned by the provider and the thread selected by the bound event. Keep the test sandbox isolated.

Bind one owner, one trigger and one receipt store to the authorized account. Reopen the saved configuration and confirm it still points at the intended routine and account. Check that the selected bot can read the intended thread and that no other writer is active. If the provider enables notifications during pairing, hold new sends until the bindings are correct.

**Checkpoint.** A configured account has a saved inbound route, scoped tools, one owner and a place to record the result. If a capability is missing, keep that account on hold and document the missing provider step.

[Continue to step 6](#6-verify-one-real-reply)

---

### 6. Verify one real reply

When the live account is ready within its existing authorization, activate its single writer. Routine replies can proceed automatically. Use an authorized conversation you control or observe the first eligible inbound event. A fictional policy run cannot prove delivery.

| Check | Evidence | If missing |
|---|---|---|
| Did the message arrive? | Provider inbound ID matched to the intended account and conversation | Inspect the account subscription and receiver. |
| Did the bot read it? | A run read the matching message and latest conversation as the assigned owner | Check the trigger, connector identity and history permission. |
| Did the bot reply once? | One outbound ID and a matching sent item in the original conversation | Reconcile sent history before retrying. Record any delivery status separately. |

Compare the [three receipts](../troubleshooting/README.md#three-receipts-answer-three-questions). A routine can accept an event without completing the reply. A sent message can still be awaiting delivery.

**Checkpoint.** A single inbound message produced one reply in the correct thread. Record the evidence privately. If the channel is quiet, report that it is configured and waiting for the first eligible message.

[Continue to step 7](#7-personalize-how-the-agent-talks-to-each-person-personamd)

---

### 7. Personalize how the agent talks to each person (persona.md)

A private `persona.md` file describes how the agent should write to a particular person or audience. It can say “lead with the answer and skip the greeting on an ongoing chat” for a regular buyer, and “include a greeting and the full date” for a first-time customer. It cannot change the approved facts, who can see them or what the bot may promise.

**Optional voice setup.** After step 6 proves WhatsApp can read and reply in the same thread, [create the private writing guide](../roles/voice/README.md) from approved messages you wrote. Load the profile assigned to this conversation and try the same fictional case with two audiences. The wording can vary while the answer stays accurate. Keep the default tone if you prefer.

**Try it.** Give the agent the same fictional booking twice, once for a friend and once for a first-time customer. It might write “Yep, see you at 4!” to the friend and “Your appointment is confirmed for 4 p.m.” to the customer. Both answers must match the booking.

**Checkpoint.** Record the active bot, account, trigger, receipt reference, budget and pause procedure. Keep a private resume point for every channel. Offer a digest only when requested.

---

### Pause and resume

Stop dispatch in the private owner store first. Pause the routine or provider subscription, preserve pending events and reconcile uncertain sends. To resume, compare the provider thread and last handled ID, recheck current rules and re-enable one owner.
