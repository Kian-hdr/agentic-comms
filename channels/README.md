[Overview](../README.md) · [Setup](../setup/README.md) · [Routing](../architecture/README.md)

# Channel directory

| Channel | Wake signal | Read and reply | Conversation key within the account |
|---|---|---|---|
| [WhatsApp](whatsapp/README.md) | WasenderAPI messages.received | WasenderAPI MCP | Original chat JID |
| [LinkedIn](linkedin/README.md) | ConnectSafely message.received | LinkedIn messaging MCP | Conversation URN |
| [Email](email/README.md) | Gmail push via Pub/Sub or a matching native mail trigger | Gmail connector or API | Gmail thread ID |

The webhook is the doorbell. A transceiver can receive and transmit. A transmitter sends a reply. An MCP server can expose both, or just one direction. Check what the authorized account actually exposes.

## Discover another inbox

1. List authorized connectors and available accounts. Ask the owner which accounts belong in this system. Check the provider’s documented inbound event, eligible plans, scopes and permitted use.
2. Pick an event that represents a new inbound message. Record how to distinguish an echo, edit, deletion, delivery notice, group mention and replay. If there is no push trigger, record the limitation. A manual read tool cannot start a bot.
3. Map the account ID, event ID, provider message ID, conversation ID, sender, direction and time. Use stable provider IDs. A display name can change or collide. Include a mailbox or workspace boundary when one connector covers several identities.
4. Map tool names for reading history, fetching attachments, replying in the same thread, verifying the outcome and pausing. Limit each role to the operations it needs. Confirm the selected sender with a read-only identity check.
5. Connect the provider to a dedicated authenticated receiver. Deliver only the minimum event reference to the [bot](../setup/README.md). Keep its account binding in a trusted local or hosted configuration. Store state using the [ownership rules](../architecture/README.md).
6. Document one fictional input and its expected action. Check duplicate delivery, missing context, a human reply and an uncertain send. Record the first real outcome privately. If a provider supplies only acceptance, report that accurately.

## Fill in one row per account

| Account alias | Inbound type | Thread field | Assigned bot | Read tool | Reply tool | Receipt source |
|---|---|---|---|---|---|---|
| shop-demo | message | thread_id | Shop | read_thread | reply | sent_history |

These names are illustrative. Discover and save the provider names in your private configuration. For another channel, copy this table to its own guide and add a link in the root README.
