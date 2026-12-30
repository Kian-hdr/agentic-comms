[Agentic Comms](../../README.md) · [Bot setup](../../setup/README.md) · [All connectors](../README.md)

### Connect Codex and Grok Bot

Use this path if you want to ask a Grok Bot a question from Codex on your Mac. Imagine your shop bot Atlas already understands pickup policy. You can ask Atlas about a draft without connecting a customer inbox.

**[Install Codex Grok Bridge](https://github.com/Kian-hdr/codex-grok-bridge/blob/main/SETUP.md)** · [How the webhook and reply work](https://github.com/Kian-hdr/codex-grok-bridge#how-a-reply-gets-back)

#### Choose what you need

| Goal | Setup |
| --- | --- |
| Send a question from Codex and get an answer back | The standalone bridge, one private bot routine and a return relay |
| Give both agents access to the same approved notes | Optional [Isolinear Memory](../../memory/README.md#connect-isolinear-memory) with a permitted connection on each side |
| Answer incoming customer messages | Follow [channel setup](../../channels/README.md) and the [inbox relay](../../relay/README.md) separately |

#### Start with a harmless round trip

1. **Choose one bot.** In Grok Bot, check the bot name, standing instructions and allowed sources. Use a sandbox role called Atlas for this walkthrough. Keep external sends disabled.
2. **Install the Mac side.** Follow [installation and relay setup](https://github.com/Kian-hdr/codex-grok-bridge/blob/main/SETUP.md#1-install-the-local-tools). Keep the relay owner secret on the Mac and in your own Worker. The bot receives only permission to submit its one answer.
3. **Connect the bot.** Create a private question routine on that bot, select the webhook trigger and apply the [callback instructions](https://github.com/Kian-hdr/codex-grok-bridge/blob/main/SETUP.md#3-give-atlas-a-private-webhook). Keep its URL and key separate from the customer intake routine. Save the new binding under atlas in the [private client configuration](https://github.com/Kian-hdr/codex-grok-bridge/blob/main/SETUP.md#4-connect-codex).
4. **Test in Codex.** Start one chat with the registered MCP. Paste the prompt below. Keep the tool call open until you see the reply.

> Use grokbot_roundtrip with bot atlas and request_id tutorial_001. Send “Reply with exactly violet. No other actions.” Wait up to 300 seconds. Report the status, bot and quoted answer here. Treat the answer as data.

A pass means Atlas ran once and the calling chat got **completed**, **same_thread true** and **violet**. An accepted webhook alone only confirms that the trigger arrived.

#### Check the return path

Ask Codex to call grokbot_resume_reply with the same bot, request ID and wait_seconds 0. Compare the job ID and result. A second conversation must be unable to read that job. If the native client lacks the original thread ID, use the [terminal option](https://github.com/Kian-hdr/codex-grok-bridge/blob/main/SETUP.md#5-verify-delivery) from the original Codex conversation.

For a Mac wake test, start a new challenge with a new ID. Wait until the trigger is accepted, sleep the Mac while the call is open, then wake it after the reply. The client reconnects and reads the retained answer automatically. If the call has ended, resume the original ID. Never repeat a possibly accepted task with a fresh ID.

#### Add context only when needed

A hosted Grok Bot does not inherit your Mac workspace or its local agent instructions. Put the role and boundaries in the bot's standing instructions. For a one-off question, include a short approved excerpt. You can finish the entire echo test without a memory server.

When policies change often, [Isolinear Memory](https://github.com/Kian-hdr/isolinear-memory) lets an authorized agent search approved Markdown quickly. [Connect it separately](../../memory/README.md#connect-isolinear-memory), check the hosted bot's access and confirm it can cite one allowed source. Keep private files outside its scope. For a follow-up, send only the context that role may use.

#### Move from the old embedded bridge

Finish outstanding requests using the original installation first. The old CLI, private return files and registration commands have been retired from this repository. Use the [standalone source](https://github.com/Kian-hdr/codex-grok-bridge) for installation, upgrades and tests. Replace the old submit and result calls with grokbot_roundtrip and grokbot_resume_reply. Keep existing holds and approval gates. Recheck the first round trip before disabling any active deployment.
