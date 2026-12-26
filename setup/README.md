[Overview](../README.md) · [Prompt](../SETUP-PROMPT.md) · [Costs](../costs/README.md)

# From a blank workspace to a first reply

Pick one account to start. A bot needs a way to wake up, a way to read and write, and a place to keep its rules. Install the shared parts once. Repeat the account steps for each channel.

```mermaid
flowchart TD
    A[Choose accounts and spending limits] --> B[Load private memory]
    B --> C[Set roles and authority]
    C --> D[Connect read and reply tools]
    D --> E[Bind the matching webhook]
    E --> F[Automatic replies]
    F --> G[Verify first real receipt]
```

## 1. Create a private working copy

Use GitHub’s **Use this template → Create a new repository**. Choose **Private**. With Git installed, clone the copy from its Code menu. For local use you can also download the source ZIP and extract it. Keep a second private directory outside this checkout for live rules and configuration.

```sh
git clone https://github.com/Kian-hdr/agentic-comms.git
cd agentic-comms
python3 scripts/install_memory.py "$HOME/PrivateNotes/Notes"
```

The clone command requires repository access. Run the last command only if that destination belongs to your private workspace. The installer copies plain Markdown. It does not provision an account. If you already use [Isolinear Memory](../memory/README.md), point it at the appropriate notes directory and link the installed index from your project. You can skip installation and give the bot read access to a pinned copy of the guides.

## Use Skydive for dashboard setup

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

## 2. Choose the runtime

| Runtime | What starts the work | What to configure |
|---|---|---|
| Grok Bot | A native routine with a webhook trigger, or eligible native mail trigger | Standing role, private knowledge, account connectors and routine |
| Codex | A supervised runner receives a job from your queue and invokes a noninteractive session | Private working directory, scoped MCP tools, instructions and durable receipt storage |
| Claude or another agent | An authorized host integration, queue consumer or equivalent event runtime | Supply the same knowledge and operations through that host’s tools |

A laptop agent needs a process online to receive work. For operation while the laptop sleeps, place the inbound receiver, runtime, memory and connectors on available hosts. A cloud webhook alone cannot wake a powered-off local tool.

### Grok Bot

1. Create an inbox bot in your Grok workspace. Give it the [role instructions](../roles/README.md) and authorized access to the installed Markdown. Add specialists only where the rules or access differ.
2. Connect the selected [MCP servers](https://docs.grok.com/grok-bot/mcp). MCP is the protocol an agent uses to discover and call tools. An API is the provider interface those tools use. List the actual read, thread, reply and receipt tools that appear for this bot. Verify which account each one selects. Keep sender access with a single authorized writer.
3. Ask the bot to create a [webhook routine](https://docs.grok.com/grok-bot/routine-triggers) with the instruction below. Open the saved routine. Put its POST URL and bearer key into the relay’s secret store. Use the key alone for the example’s ROUTINE_KEY. Keep the URL private too.
4. Confirm the saved role, selected tools, account and webhook on the hosted bot. Connect the provider following [the channel guides](../channels/README.md). A successful HTTP response from the routine records acceptance. Check the run and channel separately.
5. For several bots use an account and thread routing table. The [reference relay](../relay/README.md) targets one routine per deployment. A central inbox can call specialists for advice without granting them send access.

**Routine instruction to adapt**

> On a webhook, validate the event reference against my assigned account. Read AGENTS.md and my role, retrieve the current thread through the bound connector and claim it in the private conversation store. Apply current policy and authorized memory. Reply once in the same conversation when allowed. Record the result. If a send is uncertain, check the thread before doing anything else. Escalate only unresolved decisions. Do not send a summary unless I enabled it.

### Codex

Open the private agent workspace, supply [the prompt](../SETUP-PROMPT.md) and inspect installed tools with `codex mcp list`. For an HTTP MCP with OAuth, use the provider URL, then complete its supported login if needed.

```sh
codex mcp add channel --url "$CHANNEL_MCP_URL"
codex mcp login channel
codex mcp list
```

For bearer authentication use the client’s supported token environment reference instead of the OAuth login. Use distinct names for separate accounts. See [Codex MCP configuration](https://developers.openai.com/codex/mcp/).

For unattended operation, have a private consumer lease a job, place its opaque identifier in the input and run a fixed instruction such as `codex exec "Handle the next assigned inbox event using AGENTS.md"` in the configured project. Bind the job through a runner-specific tool. Keep untrusted text out of command arguments. Use [noninteractive mode](https://developers.openai.com/codex/noninteractive/) and restrict writes to the approved tools. The process exit code cannot prove a message was sent. If Grok Bot owns the thread, Codex can prepare policy updates or advise it without sending.

### Claude and other agents

For Claude Code, open the folder and point its private project instructions at AGENTS.md. Use [Claude Code’s MCP configuration](https://code.claude.com/docs/en/mcp) to add the required tools. With a chat-only agent, attach the linked Markdown files, ask for a checklist and perform provider actions in their dashboards. Verify support for background runs and tool access in the actual runtime.

## 3. Give it rules and a budget

### From the first prompt to autonomous replies


```mermaid
flowchart TD
    A[Startup prompt] --> B{Authorized memory available?}
    B -->|Yes| C[Suggest rules from past decisions]
    B -->|No| D[Ask for a few typical cases]
    C --> E[Set authority and escalation rules]
    D --> E
    E --> F{Sandbox requested?}
    F -->|Yes| G[Show fictional replies only]
    F -->|No| H[Connect the selected inboxes]
    H --> I[Enable each ready account]
    I --> J[Reply autonomously]
    classDef live fill:#ccfbf1,stroke:#0d9488,color:#134e4a
    classDef test fill:#ede9fe,stroke:#7c3aed,color:#3b0764
    class I,J live
    class G test
```

The user can choose different authority for each bot during setup. Routine replies then proceed on their own. A test session stays isolated until the user asks for live setup.

A policy skill is a folder containing a SKILL.md entry point. Copy the [skill](../skills/communication-policy/SKILL.md) together with its linked guides into your private bot knowledge. Keep the relative paths intact. When a platform imports only the skill directory, replace the relative links in the private copy with addresses the bot can read through its file connector. Ask the bot to retrieve the specific rule for a hiring inquiry and name its revision. Check that a new routine can find it without the original setup chat.

Use this interview to connect a runtime that has a different set of MCP names:

> List the authorized operations for each connected inbox, their required account, message and conversation parameters and the response field that confirms submission. Write the mapping in my private Sources.md. Mark an unsupported operation as unavailable. Choose the same-thread reply operation for an existing inbound conversation. Use the sender identity returned by the provider and the thread selected by the bound event. Keep the test sandbox isolated.

A bot needs a factual lookup and an actual decision procedure. A memory search result saying “we once offered a 20% discount” can suggest a setup question. Only the active delegation rule grants permission to offer that rate again.

Read the [price examples](../costs/README.md). Choose an account and one role. Use the [policy interview](../policies/README.md) and [memory map](../memory/README.md). Define whose voice the bot uses, which facts it can disclose, who can authorize exceptions and where an urgent handoff goes.

## 4. Connect and observe

Follow [WhatsApp](../channels/whatsapp/README.md), [LinkedIn](../channels/linkedin/README.md) or [Gmail](../channels/email/README.md). Ensure the connector has the right identity and the receiver knows the correct destination before enabling the provider subscription. A connected authorized live channel replies automatically. Observe the first eligible event, same-thread reply and receipt. Record the type of evidence the provider offers.

**Then personalize WhatsApp.** After a test proves the connection can read an incoming message and send an authorized reply in the same chat, [create the voice profile](../roles/voice/README.md). Use approved outgoing messages the same connection can read. The bot can use its default tone until the profile is ready.

**Pause** by stopping dispatch in the private owner store first. Pause the routine or provider subscription, preserve pending events and reconcile uncertain sends. To resume, compare the provider thread and last handled ID, recheck current rules and re-enable one owner. If you only want to experiment, choose the [offline sandbox](../sandbox/README.md) before connecting a live account.
