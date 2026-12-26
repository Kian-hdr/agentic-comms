[Overview](../../README.md) · [Roles and voice](../README.md) · [WhatsApp setup](../../channels/whatsapp/README.md)

# Write in your own voice with PERSONA.md

Our [WhatsApp MCP](https://github.com/Kian-hdr/whatsapp-mcp) uses **`PERSONA.md`**. The [starter template](https://github.com/Kian-hdr/whatsapp-mcp/blob/8bfdfbd5b32c9904dd437301ef487696d0ba0095/internal/persona/templates/Personal_Persona_Template.md) is named `Personal_Persona_Template.md`. The [profile setup](https://github.com/Kian-hdr/whatsapp-mcp/blob/8bfdfbd5b32c9904dd437301ef487696d0ba0095/docs/Personas.md) copies it to a private folder under the profile name you choose.

The file records **how you write**. A bot can learn that you answer the question first, send short follow-ups on WhatsApp and use longer sentences in email. Current thread history, approved sources and the role policy determine **what the bot can say**.

![A writing agent turns the account owner’s own outgoing messages into private style rules. The bot uses those rules to phrase verified facts.](../../assets/voice_profile.svg)

## 1. Connect the right WhatsApp tool

| Job | Tool | Result |
|---|---|---|
| Learn how you write | [WhatsApp MCP](https://github.com/Kian-hdr/whatsapp-mcp) with read-only history access | A private file on your computer |
| Load one voice for drafting | An authorized client reading the selected persona, or a private copy in a bot’s workspace | One voice for one audience |
| Wake a bot and send live replies | Your [WhatsApp webhook and reply connector](../../channels/whatsapp/README.md) | The existing conversation and its assigned bot |

On your computer, follow the [local setup guide](https://github.com/Kian-hdr/whatsapp-mcp/blob/8bfdfbd5b32c9904dd437301ef487696d0ba0095/docs/Setup.md) and start the server with `-read-only`. On your phone, open **WhatsApp → Linked devices** and scan the pairing code. Check the connected account with `connection_status`.

The local server saves the history WhatsApp supplies when you link your device. It can cover many conversations, but some older messages may be missing. There’s no need to upload a ZIP of your entire inbox. The MCP supplies the history and template. An agent analyzes the writing and creates the file.

## 2. Choose who the profile is for

Pick several representative chats that share an audience. For a large archive, process approved chats in batches and merge recurring patterns. Keep friends, customers and colleagues in separate profiles. A correction you sent last week may be more useful than hundreds of old greetings.

| Look for | Turn it into an instruction |
|---|---|
| How you start an ongoing chat | Skip a fresh greeting on each follow-up |
| How you respond to a time change | Give the available time first |
| Which language you choose | Match the current conversation and level of formality |
| How you decline | Give the answer in one line and offer an alternative only when it exists |

Use messages **you personally wrote**. A sent message could be a forwarded note, an earlier bot reply or another person using the same account. Exclude those. Set aside several examples for comparison.

## 3. Generate the file with an agent

Paste this into an authorized local agent. Run it separately for each audience. Read-only mode still gives the connecting client access to conversations. If you want all source text to stay on your machine, use local extraction and a local model. Share only the approved rules and fictional examples with a hosted bot.

```text
Build my private PERSONA.md.
Use WhatsApp MCP in read-only mode.
Ask which audience and chats to use.
Use only messages I wrote in those chats.
Exclude forwards, quoted material,
bot replies and identifying facts.

Read the personal persona template.
Look for patterns in my sentence length,
greetings, language, humor, punctuation,
line breaks and directness. Show me where
my style changes for this audience.

Write brief rules and invented examples.
Leave names and verbatim chats out.
Ask me only about unclear preferences.
Save the profile outside the repository.
Do not send messages or edit live chats.
```

### How the agent reads a large archive

From a local MCP client, discover the [message tools](https://github.com/Kian-hdr/whatsapp-mcp/blob/8bfdfbd5b32c9904dd437301ef487696d0ba0095/internal/mcpserver/messages.go). The following are tool calls with fictional arguments. Replace the placeholder IDs locally.

| Operation | Example arguments |
|---|---|
| List available conversations | `list_chats({"limit":10})` |
| Read an approved thread | `list_messages({"chat_jid":"CHAT_ID","limit":50})` |
| Read the next older page | `list_messages({"chat_jid":"CHAT_ID","before_id":"LAST_ID","limit":50})` |
| Request older history from the paired phone if necessary | `fetch_older_messages({"chat_jid":"CHAT_ID","count":50})` |

Both sides can appear in the response. Filter locally to nonempty text with `from_me == true` and remove material you did not write. If the model should see only your text, apply that filter in a local adapter before passing it the result. Check the [older history result](https://github.com/Kian-hdr/whatsapp-mcp/blob/8bfdfbd5b32c9904dd437301ef487696d0ba0095/internal/mcpserver/fetch.go) before trying another page. An online phone may still have no earlier messages available.

For a broader search, use `search_messages` with `include_from_me` enabled. Search results can still include other senders. Use `list_messages` for context and keep the same authorship filter.

## 4. Inspect the result

Here is a fictional example. Keep the actual file under your private notes or the server’s profile directory.

```markdown
# My voice for customer chat

## Audience
Existing customers on WhatsApp. Match the language already in use.

## Rhythm
Answer first. Keep routine confirmations to one line.
Use a second line only if the customer needs to do something.
Skip the greeting when the conversation is already active.

## Commitments
Check the calendar before offering a time.
Only mention a booking after the calendar confirms it.

## Examples
Confirmed slot: “Yep, see you at 4.”
Open slot: “4 works. Want me to book it?”
No opening: “I’m booked at 4. Would 5 work?”
```

Try the same fictional message with each bot. “Can we do four?” should produce different replies when the calendar changes, even when the tone stays the same. If every draft opens with a greeting, change that specific rule and try the same case again.

## 5. Give Grok Bot the approved profile

**Local MCP reader.** The [private profile instructions](https://github.com/Kian-hdr/whatsapp-mcp/blob/8bfdfbd5b32c9904dd437301ef487696d0ba0095/docs/Personas.md#optional-private-profile-connection) use this example path:

```text
~/.local/share/whatsapp-mcp/personas/my-voice/PERSONA.md
```

A compatible client uses a separate read-only grant at `/personas/mcp` to read `whatsapp-persona://authorized/selected`. That connection has zero message tools. The regular connection supplies the workflow and [starter template](https://github.com/Kian-hdr/whatsapp-mcp/blob/8bfdfbd5b32c9904dd437301ef487696d0ba0095/internal/persona/templates/Personal_Persona_Template.md) through `whatsapp-persona://generic/personal-template`. Give each intended reader the correct profile.

**Grok Bot in the cloud.** Put a copy of the approved Markdown in the assigned bot’s private workspace or turn the rules and fictional examples into a [Grok Bot skill](https://docs.grok.com/grok-bot/skills-routines-and-automations). Bind it in the role instructions. A filename by itself cannot activate the profile. Grok Bot’s [MCP guide](https://docs.grok.com/grok-bot/mcp) explains which operations it exposes. A local address on your own computer points somewhere else from inside a hosted bot.

> For customer WhatsApp messages, read my private customer PERSONA.md at the start of the routine. Use its style and fictional examples for wording. Check the current conversation and authorized facts before making commitments. Use the actual sender identity and respect the account’s disclosure rules.

Ask the bot in a new session to name the assigned audience, describe one style rule and draft a fictional reply. If it gets the wording wrong, check which profile version the routine actually loaded. Refresh the cloud copy whenever you deliberately revise your local file. Keep live message ownership with the assigned [channel bot](../README.md).

## 6. Compare the three agents yourself

Use the [same exercise](../../README.md#why-i-chose-grok-bot) with a fictional order. Score whether each reply sounds natural to you, preserves the facts, respects authority and asks for only the missing information. If the bot makes a false promise, correct its source or policy before adjusting the tone. If it sounds stiff, edit the private voice file.

When a bot talks to people on your behalf, identify it as an assistant where required and answer honestly if asked who is writing. A good voice profile should make messages familiar, clear and accurate.
