[Overview](../../README.md) · [Setup](../../setup/README.md) · [Troubleshooting](../../troubleshooting/README.md)

### Email with Gmail

For a connected Gmail account, use its incoming-mail trigger when it binds the right mailbox. For a custom webhook use Gmail’s mailbox watch and Google Cloud Pub/Sub. Both wake a bot that reads the thread, applies policy and replies through an authorized Gmail tool.

A Gmail history notification wakes the receiver, which lists changes since its cursor and wakes the bot only for new inbound messages.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  themeVariables: {noteBkgColor: "#312c40", noteTextColor: "#edf1f5", noteBorderColor: "#b6a2dd"}
  sequence: {wrap: true, width: 190, height: 52, actorMargin: 46, messageMargin: 48, noteMargin: 18, wrapPadding: 12, mirrorActors: false}
---
sequenceDiagram
    participant G as Gmail
    participant P as Pub/Sub
    participant W as Receiver
    participant B as Bot
    G->>P: Mailbox history changed
    P->>W: Push with history ID
    W->>G: List changes since saved cursor
    W->>B: Wake for new inbound IDs
    B->>G: Read thread and reply
    G-->>B: Sent message ID
```

[Editable source](../../diagrams/gmail_history_push.mmd)

---

### Native routine

Connect Gmail to the bot through the account’s own consent screen. Confirm the exact inbox and available read and reply actions. Select the [Gmail trigger](https://docs.grok.com/grok-bot/routine-triggers) for incoming mail and narrow it to the authorized scope. Use the [routine instructions](../../setup/README.md). Read back the mailbox identity before processing. A bot’s own mail address and your connected mailbox are separate destinations. Choose one wake path for each inbox.

---

### Gmail API to a webhook

1. In a Google Cloud project enable Gmail API and Cloud Pub/Sub. Configure OAuth for the intended mailbox. Grant only the scopes necessary for [reading](https://developers.google.com/workspace/gmail/api/auth/scopes) and sending. A common combination is gmail.readonly and gmail.send. Keep the renewable grant in the private service.
2. Create a Pub/Sub topic. Grant the Gmail publisher `gmail-api-push@system.gserviceaccount.com` publish access to this topic. Create an authenticated push subscription to your HTTPS adapter. Validate the [push identity and audience](https://cloud.google.com/pubsub/docs/authenticate-push-subscriptions) using Google's supported library before accepting a delivery.
3. Call [users.watch](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users/watch) as that mailbox. Use the same Google project as the topic. Store the returned history ID and expiration separately for each mailbox. A successful watch also sends an initial notification. Treat it as a synchronization signal.

```json
{
  "topicName": "projects/example-project/topics/mail-events",
  "labelIds": ["INBOX"],
  "labelFilterBehavior": "INCLUDE"
}
```

4. Decode the Pub/Sub envelope’s base64url message data. It contains the email address and a history ID. Compare the address to the expected account. **The notification is a cursor, not an email.** Use [history.list](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.history/list) from the previous saved cursor. Follow all pages and extract messages added to the inbox. Fetch metadata to exclude sent items, drafts, bounces, automated loops and irrelevant labels.
5. Persist each unique message ID and its thread ID before advancing the cursor. Acknowledge the push after durable acceptance. With concurrent notifications, serialize cursor updates per mailbox. Renew the watch daily, before its seven-day limit, retaining any unprocessed history. On an expired history cursor, [resynchronize](https://developers.google.com/workspace/gmail/api/guides/sync) against the last confirmed state without replaying historical mail.
6. Forward each eligible message reference to the [relay](../../relay/README.md) through its private service binding, or invoke the routine directly from your adapter. The recipient bot retrieves the message and full thread via Gmail MCP or an authorized Gmail API wrapper. Check aliases, Reply-To, prior sent mail, drafts and any later human reply before acting.
7. Use the connector’s reply operation. With the API, construct a [threaded reply](https://developers.google.com/workspace/gmail/api/guides/threads) with matching subject, threadId, References and In-Reply-To, then [send](https://developers.google.com/workspace/gmail/api/guides/sending) the encoded MIME message. Record the returned ID and verify the sent message in the intended thread. A sent item proves submission. Delivery and a human reading the message are separate outcomes.

---

### Diagnose a quiet inbox

Inspect watch expiration, Pub/Sub subscription backlog and the last saved history ID. If the hook fires but the bot has no content, compare the authorized mailbox and cursor with the thread lookup. For a burst, combine changes by thread, read the latest history and cover every unanswered question in one reply. See [Google’s push guide](https://developers.google.com/workspace/gmail/api/guides/push) for renewal, delayed notifications and limits.
