[Overview](../../README.md) · [Roles and voice](../README.md) · [WhatsApp setup](../../channels/whatsapp/README.md)

# Write in your own voice with PERSONA.md

Name your private writing guide **`PERSONA.md`**. Give each audience its own version. A bot can learn that you answer the question first, send short follow-ups on WhatsApp and use longer sentences in email. The guide shapes the wording. Current facts and the role policy determine what the bot can say.

![A writing agent turns the account owner’s own outgoing messages into private style rules. The bot uses those rules to phrase verified facts.](../../assets/voice_profile.svg)

## 1. Pick your own WhatsApp replies

Choose messages you personally wrote for one audience, such as customers or friends. Copy a small set of approved examples into a private workspace. Skip forwarded text, other participants’ writing, previous automated replies, names and identifying details. Save a few examples to test the result.

The template uses [WasenderAPI for WhatsApp](../../channels/whatsapp/README.md). If you already have a WasenderAPI message ID, [Get Message Info](https://wasenderapi.com/api-docs/messages/get-message-info) can help recover the details of that specific message. Its [message logs](https://wasenderapi.com/api-docs/sessions/get-message-logs) list messages sent through the API. For your own replies from before setup, select examples in WhatsApp. Check authorship even when a message was sent from your account.

| Look for | Turn it into an instruction |
|---|---|
| How you start an ongoing chat | Skip a fresh greeting on each follow-up |
| How you respond to a time change | Give the available time first |
| Which language you choose | Match the current conversation and level of formality |
| How you decline | Give the answer in one line and offer an alternative when one exists |

## 2. Generate the file

Give the writing agent approved examples in a private location. Keep the source messages local if you want to share only the derived voice with a hosted bot. Paste this prompt with the selected examples or their location.

```text
Build my private PERSONA.md.
Use only these examples of my writing.
Ask which audience they are for.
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

## 3. Bind it to the assigned bot

Give the bot the approved Markdown through its private workspace or a [Grok Bot skill](https://docs.grok.com/grok-bot/skills-routines-and-automations). Put the profile’s path and intended audience in the role instructions. Keep each version separate.

> For customer WhatsApp messages, read my private customer PERSONA.md at the start of the routine. Use its rules to phrase the reply. Check the current conversation, sources and policy before stating facts or making commitments. Use the authorized sender identity and follow the channel’s disclosure rules.

Ask the bot in a fresh session to name the audience, describe one style rule and draft a fictional reply to “Can we do four?” with an open slot and again with a confirmed booking. Update the profile if the wording feels wrong. Correct the data or role policy if the reply makes an unsupported promise. The [inbox connection](../../channels/whatsapp/README.md) handles live messages and sends. Profile access alone grants no sending authority.

Try the same prompt with [Grok Bot, ChatGPT and Claude](../../README.md#why-i-chose-grok-bot). If someone asks who is writing, answer honestly.
