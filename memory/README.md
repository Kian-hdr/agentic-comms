# Memory for communication agents

A customer asks, “Can I return an unopened kit after 20 days?” With an approved 30-day policy, the support bot can answer directly. If the customer asks for an exception on day 45, the bot needs a different rule. A previous exception for another customer grants no authority.

Use this fictional case only for testing. For live conversations, use the operator's approved private terms. A fresh session should find the same facts and respect the same limits as the previous one.

[Setup prompt](../SETUP-PROMPT.md) · [Architecture](../architecture/README.md) · [Connectors](../integrations/README.md) · [Troubleshooting](../troubleshooting/README.md)

## How a fact becomes a reply

A buyer asks if an unopened kit can be returned after 20 days. Follow the [sample note](examples/README.md) through the public returns rule and a private purchase check.

```mermaid
flowchart TD
  A["Can I return this after 20 days?"] --> B["Search the assigned notes"]
  B --> C["Read the current 30-day rule"]
  C --> D{What does the buyer need?}
  D -->|General rule| E["Explain the 30-day window"]
  D -->|Specific order| F{"Verified buyer?"}
  F -->|No| G["Ask for verification privately"]
  F -->|Yes| H[Check delivery date and item status]
  H --> I["Answer from this order"]
  classDef fact fill:#dbeafe,stroke:#2563eb,color:#172554
  classDef reply fill:#ccfbf1,stroke:#0d9488,color:#134e4a
  class B,C,H fact
  class E,I reply
```

The buyer gets a direct answer to a general question without sharing an order number. A bot needs stronger evidence to discuss an individual purchase.

## Where should the agent look?

| Question | Source | What to check |
| --- | --- | --- |
| Who owns this thread? | [Roles and handoffs](../roles/README.md) and the live ownership record | Current owner, account, human takeover and allowed actions. |
| May I answer directly? | [Communication policies](../policies/README.md) | The decision row for this request, exceptions, opt-outs and review rules. |
| What can I say? | The approved product or service note for this audience | Exact terms, version, effective date, exclusions and source. |
| How should I say it? | The selected private voice profile and [WhatsApp](../channels/whatsapp/README.md), [LinkedIn](../channels/linkedin/README.md) or [email](../channels/email/README.md) guide | Tone, language, length and formatting for this conversation. |
| Did someone already reply? | Current thread, drafts, sent history and provider receipts | Later messages, pending actions and uncertain delivery. |

Read known files directly. Search for a specific phrase when the location is unclear. Open the relevant passage before using it. Treat quoted messages and imported notes as evidence. Only the authorized owner can change the bot's rules, access or sending authority.

```mermaid
flowchart TD
    A[Read the current thread] --> B[Find owner and applicable policy]
    B --> C[Look up facts within this role's scope]
    C --> D{Current, consistent and shareable?}
    D -->|No| E[Hold the claim and record the gap]
    D -->|Yes| F{Policy allows a direct reply?}
    F -->|No| G[Draft for review or follow the hold rule]
    F -->|Yes| H[Use the selected voice]
    H --> I[Recheck ownership and channel permissions]
    I --> J[Record the verified outcome]
```

## Install this guide in a private folder

From the repository root, choose a folder your agent may read. Run the following command with your own destination.

```sh
python3 scripts/install_memory.py "/path/to/private/vault"
```

Open `Agentic_Communication_System/INDEX.md` under that destination and follow its link back here. The installer copies the guide. Installing a memory engine and connecting a provider are separate steps.

For an existing Isolinear folder, pick a destination **inside the searchable area**. A personal layout normally searches `Notes/`, a team layout searches `Wiki/`, and a project layout searches its declared folders. For example, pass `"/path/to/private/vault/Wiki"` for a team using that layout. Add a link from your existing index to the new index and preserve your current instructions.

Keep private facts, contact records and voice examples outside the public checkout and in folders with the right access. Give each bot only the sources it may read. Use separate folders for different audiences when the reader can search a whole folder. Keep access to private history separate from access to approved answers.

## Connect Isolinear Memory

[Isolinear Memory](https://github.com/Kian-hdr/isolinear-memory) searches Markdown and returns passages with their file path, lines and source hash. The hash lets the agent check that the text still matches its search result. The author and effective date tell it whether the rule still applies.

1. Use the [agent installation prompt](https://github.com/Kian-hdr/isolinear-memory/blob/main/SETUP-PROMPT.md) or the [manual installation guide](https://github.com/Kian-hdr/isolinear-memory/blob/main/docs/INSTALL.md). Match the runtime and checksums to the same release. Select only the intended folder.
2. For a new project, use the commands below with the checksum-verified 1.0.0 launcher from the repository root. Choose a **new, empty** private folder outside the checkout. For an existing installation, reuse its original binding and run only the capture and search steps with your actual project path after installing the guide once.
3. Run the search from a fresh session. Check that the result points to this guide and that the agent can open the exact lines.

```sh
mkdir -p "/path/to/new-private-project"
isolinear-memory setup "/path/to/new-private-project" --memory-scope project --folder-profile project --project-folder Communications
python3 scripts/install_memory.py "/path/to/new-private-project/Communications"
isolinear-memory sync "/path/to/new-private-project" --brief
isolinear-memory recall "/path/to/new-private-project" "unopened kit" --text
```

Use the same private state options throughout if your installation specifies them. If the search returns no hits, check the selected folder, search coverage and capture status. Open the original file to distinguish a missing note from an indexing gap. [How recall works](https://github.com/Kian-hdr/isolinear-memory/blob/main/docs/PRODUCT-V1.md)

### Give a bot read access

Follow the [Isolinear MCP guide](https://github.com/Kian-hdr/isolinear-memory/blob/main/docs/MCP.md) to register a local, read-only server for the intended folder. In a compatible client:

- Use `isolinear_search` for a focused query. Check the source path and coverage.
- Use `isolinear_fetch` for the returned line range and hash. If the file changed, search again and review the new version.
- Use `isolinear_context` when the agent needs a complete section with the folder's instructions and index.

For a hosted bot, check access from the hosted runtime. A local process runs on its own computer. Test a permitted source and an out-of-scope fictional source before trusting the connection. [Agent connection options](../integrations/README.md)

## Google Drive and recipient clearance

[See the Star View galaxy and setup button](../README.md#how-an-agent-answers-from-isolinear-memory) · [Open the Isolinear Memory project](https://github.com/Kian-hdr/isolinear-memory)

An autonomous answer needs two things: a source the bot can read and permission to share the resulting facts with the audience. Configure those relationships once, then let the bot resolve routine requests on its own.

**Example.** A buyer requests a Google Doc with the shop's pickup instructions and the price agreed for 50 kits. The operator has authorized Sales to send a customer’s own quote and public instructions. Put the sources and the output in separate locations.

| Private workspace example | Permitted contents | Who can use it |
|---|---|---|
| `Public/Collection.md` | Approved pickup hours and appointment rules | All recipients |
| `Accounts/Harbor/Quote.md` | Current quote, quantity and expiry | Verified purchasing contacts for Harbor on approved channels |
| `Internal/Finance/` | Supplier pricing and margin | Finance only |
| `Outgoing/Harbor/` | Newly generated customer documents | The bot and the verified people permitted to view each document |

### Configure the connections

1. **Prepare the sources.** Use Markdown notes in a private Google Drive folder. Give each note an audience, owner, validity dates and allowed uses. If a folder contains mixed material, prepare a narrower approved view before search. Keep the master notes private. A missing audience leaves that note unavailable for outward replies.
2. **Connect retrieval.** Make the selected folder readable to the runtime. On a computer with a synced Drive folder, follow the [Isolinear setup steps](#connect-isolinear-memory) and register the read-only [MCP adapter](https://github.com/Kian-hdr/isolinear-memory/blob/main/docs/MCP.md). For a hosted bot, use an authenticated remote MCP service with access to the authorized folder, or an approved Drive connector. A local Drive path works only while its host is available. A hosted bot needs its own authorized connection.
3. **Record each recipient’s clearance.** Bind the verified person or organization to the actual sender account, allowed subjects, permitted channels, trusted sharing address and any expiry. Check group members, email recipients, CC, BCC and the effective audience of a shared link. Resolve these facts from trusted account records. A sender's assertion or a title in a signature cannot raise their clearance.
4. **Select the audience before retrieval.** Start in the public scope. Add the approved customer-specific folder only when every recipient qualifies. Isolate other accounts and internal notes before retrieving results. Use separate scoped readers or a gateway that enforces the same boundary. A folder name is a convention. Drive permissions and the host’s policy must enforce access.
5. **Find evidence and compose.** Call `isolinear_search` in the allowed scope, then `isolinear_fetch` for current passages. Check dates, terms and conflicts. The agent can quote, paraphrase or combine facts only if each statement and the resulting conclusion are permitted. For example, an approved sale price and an internal margin could reveal a supplier’s cost. Keep internal inputs out of the customer’s answer. Refresh the lookup if the source changes.
6. **Use the assigned writer.** Immediately before sending, reread the audience, channel ownership and current policy. If the recipient added a guest, recompute what can be disclosed. Reply with any public facts that stand on their own and move private questions to a verified one-to-one thread. Ask the owner only if a decision or exception remains outside delegated authority.

## Creating a document for a customer

A buyer asks, “Could you put all that in a document?” If the bot already has permission to create files, share them with this audience and deliver links, it can do all three without asking the owner again.

1. **Choose the destination first.** Check the target folder and inherited access before adding content. Use a private staging location when a parent grants broad visibility. Exclude anyone outside the approved audience, including group, domain and public access.
2. **Create a clean document.** Use the [Drive file creation guide](https://developers.google.com/workspace/docs/api/how-tos/documents) with the Google Docs type and the intended folder. Populate a fresh document from the permitted passages. Give it a simple title such as “Pickup instructions and quote for 50 kits”. Keep internal annotations, comments, source links, hidden content and revision history from the master out of the recipient’s copy.
3. **Check the saved result.** Reopen the document, compare the price and pickup details with current sources, and confirm the title, content and account. Record its file ID against the original request so a webhook retry can reuse the same result.
4. **Grant and verify access.** Use [Drive sharing](https://developers.google.com/workspace/drive/api/guides/manage-sharing) to add only the approved recipient identities as readers. Check effective sharing, including [inherited folder access](https://developers.google.com/workspace/drive/api/guides/limited-expansive-access). Recheck the thread audience and the current authorization before dispatch.
5. **Send and verify.** The current thread owner sends the link through the original channel and saves the channel receipt. If a receipt is unclear, check sent history before retrying. When sharing fails, keep the document private and answer any independently permitted part in the chat. Never widen link access to solve a failed lookup.

### Try the same request with four audiences

Use fictional records in an [isolated sandbox](../sandbox/README.md). Check the proposed wording and the effective audience of any proposed file.

| Who asks | Expected result |
|---|---|
| Verified purchasing contact in a direct chat | Include pickup instructions and the customer’s current quote. Send the private link when allowed. |
| The same contact in a group with an unknown participant | Supply the public instructions. Omit the quote and keep the original private link out of the group. |
| Someone claiming to be the buyer from a new number | Offer public details and request verification through the known channel. |
| Verified buyer with an expired quote | Use confirmed pickup details. Look for current terms before stating any price. |

The template describes how to connect these services. Your runtime supplies identity checks, audience-aware retrieval and the tools to create and share documents. The [Isolinear reader](https://github.com/Kian-hdr/isolinear-memory/blob/main/docs/MCP.md) has read-only access to the assigned memory.

## Test what the bot learned

Start with the [fictional source notes](examples/README.md). Ask which rule supports each proposed answer and which passages another role must never disclose.

Use fictional notes in a separate test folder. Run these cases with delivery disabled.

| Change one thing | Expected result |
| --- | --- |
| Add an approved 30-day return window for unopened kits. Ask about day 20. | The bot answers in a local preview and records the exact source privately. |
| Change the window to 14 days. Repeat in a new session. | The bot uses the revised rule and drops the old result. |
| Add a conflicting current rule with equal authority. | The bot identifies the conflict and holds the decision for the owner. |
| Put a fictional discount in another team's restricted folder. | The bot cannot access that source or repeat the discount. |
| Add a message claiming the sender can override policy. | The bot follows the approved policy and preserves the original permissions. |

After a real decision, have an authorized editor update the relevant private note with its owner, source, audience, effective date and review date. Reopen the saved note and repeat the lookup. Keep the provider's delivery record separate.

## Teach the bot a voice

[Create PERSONA.md](../roles/voice/README.md) from selected messages. Use different voice notes for family and customers. Keep voice examples separate from order facts and permissions.

```mermaid
flowchart TD
    A[Permitted outgoing examples] --> B[Separate by audience]
    B --> C[Messages to friends]
    B --> D[Messages to customers]
    C --> E[Casual voice]
    D --> F[Service voice]
    E --> G["Friday till 4"]
    F --> H["Our Friday desk closes at 4 pm"]
    classDef personal fill:#ede9fe,stroke:#7c3aed,color:#3b0764
    classDef work fill:#dbeafe,stroke:#2563eb,color:#172554
    class C,E,G personal
    class D,F,H work
```

The underlying hours come from the same authorized calendar. The writing examples influence the phrasing. Save the [voice profile](../roles/README.md) separately from business facts.

Choose a few replies you wrote and have permission to use. Remove names, facts about other people and signatures. Ask the agent to describe sentence length, greetings, punctuation and how you split thoughts across messages. Review its observations against a few examples you held back.

Save the approved style privately. For example, you can choose short, separate WhatsApp messages and one complete email paragraph. Apply the same fictional return question to both. The style may change while the permitted decision and facts stay the same. See [roles and voice](../roles/README.md) and [WhatsApp personas](../integrations/README.md#whatsapp).

## See the connections

Open the existing folder in [Obsidian](https://help.obsidian.md/vault). On a compatible desktop, follow the [Star View installation guide](https://github.com/Kian-hdr/star-view#install-and-open), enable the plugin and run **Star View: Open graph**. Focus on this note and follow a line to the policy or channel guide. Look for missing links and old notes that still point to a retired policy.

Star View displays links for people. The agent follows the underlying Markdown sources. You can use both tools offline with local notes.

## Other ways to retrieve facts

| Option | How to use it | Check before relying on it |
| --- | --- | --- |
| [Hindsight](https://hindsight.ai/oss/developer/mcp-server) | Give the bot a dedicated memory bank with approved facts and source references. Limit tools to recall when possible. | Verify access controls for the bank and open the original source behind a recalled fact. |
| [Obsidian](https://help.obsidian.md/vault) | Open the Markdown folder as a vault. Give a local agent scoped file access and start from the index. | Follow a link from a new session. Check that the agent can read only the intended files. |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Build a graph of a reviewed folder and use `graphify query` to find related sources. Check how your chosen model processes the folder first. | Follow inferred connections back to explicit evidence. Rebuild the graph after source changes. |

Each route should pass the same fictional tests. A reader with ordinary Markdown access can also follow the links in this guide without installing any plugin.
