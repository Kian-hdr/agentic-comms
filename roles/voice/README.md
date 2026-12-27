[Overview](../../README.md) · [Roles and voice](../README.md) · [WhatsApp setup](../../channels/whatsapp/README.md)

### How your agent talks to each person (persona.md)

Use **`persona.md`** for the agent’s private writing instructions. Choose one profile per audience and give a particular person a separate profile when your tone with them differs. For example, you might send a friend a one-line answer and include pickup hours and directions for a new customer. The facts and the agent’s authority stay the same.

<div align="center">

![A writing agent turns the account owner’s own outgoing messages into private style rules. The bot uses those rules to phrase verified facts.](../../assets/voice_profile.svg)

</div>

---

### 1. Connect and verify WhatsApp

Follow the [WhatsApp setup](../../channels/whatsapp/README.md) in the agent you’ll use for messaging. With a chat you control, verify that it can read the incoming message, send an authorized reply in the same thread and retrieve the result. Set up your voice once both directions work.

---

### 2. Read your own replies through that connection

Tell the agent which conversations and audience it can use. Ask it to read the available history through the working connector and select messages you personally wrote. Skip forwards, copied quotes, automatic replies, names and identifying details. Use separate examples for friends and customers. Save a few examples to test the result.

For WasenderAPI, [Get Message Info](https://wasenderapi.com/api-docs/messages/get-message-info) can retrieve a message when the agent knows its ID. [Message logs](https://wasenderapi.com/api-docs/sessions/get-message-logs) list messages sent through the API. Check what history the connector or its private event store actually exposes. Ask for a few manually selected replies only if there aren’t enough examples you wrote in the accessible history.

| Look for | Turn it into an instruction |
|---|---|
| How you start an ongoing chat | Skip a fresh greeting on each follow-up |
| How you respond to a time change | Give the available time first |
| Which language you choose | Match the current conversation and level of formality |
| How you decline | Give the answer in one line and offer an alternative when one exists |

---

### 3. Generate the file

Paste this after the agent has verified WhatsApp access. Have it store the writing rules and fictional examples privately. If the source messages must stay local, build the profile in a local workspace and share only the approved result with the hosted bot.

```text
Build my private persona.md.
Use my verified WhatsApp connection.
Ask which chats and audience I approve.
Read examples I personally wrote.
Ask for a small sample only if needed.
Ignore identifying facts, quotes,
forwards and automated messages.

Find patterns in how I greet people,
answer questions, switch languages,
use punctuation and break up messages.
Write brief rules and invented examples.

Save it outside the repository.
Keep the source messages private.
Do not send messages or edit live chats.
```

Here is a fictional example.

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

---

### 4. Bind it to the assigned bot

Give the bot the approved Markdown through its private workspace or a [Grok Bot skill](https://docs.grok.com/grok-bot/skills-routines-and-automations). Put the profile’s path and intended audience in the role instructions. Keep each version separate.

> For customer WhatsApp messages, read my private customer persona.md at the start of the routine. Use its rules to phrase the reply. Check the current conversation, sources and policy before stating facts or making commitments. Use the authorized sender identity and follow the channel’s disclosure rules.

Ask the bot in a fresh session to name the audience, describe one style rule and draft a fictional reply to “Can we do four?” with an open slot and again with a confirmed booking. Update the profile if the wording feels wrong. Correct the data or role policy if the reply makes an unsupported promise. The [inbox connection](../../channels/whatsapp/README.md) handles live messages and sends. Profile access alone grants no sending authority.

Try the same prompt with [Grok Bot, ChatGPT and Claude](../../README.md#why-i-chose-grok-bot). If someone asks who is writing, answer honestly.
