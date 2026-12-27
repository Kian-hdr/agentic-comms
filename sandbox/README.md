[Overview](../README.md) · [Policies](../policies/README.md) · [Troubleshooting](../troubleshooting/README.md)

### Try fictional conversations

Run this if you want to try a policy before using it. It works offline with Python 3.9 or newer and the standard library. Run from the repository root.

```sh
python3 sandbox/demo.py
```

The [messages](messages.json) include an intent and facts so you can isolate the decision from the model's interpretation. The [rules](policy.json) are editable. The script prints actions to the terminal. It has no channel clients, timers or credentials.

| Change one input | Expected difference |
|---|---|
| Raise discount_limit from 5 to 10 | A qualified 10% request becomes an automatic reply |
| Remove design from future_roles | A soft decline becomes a firm decline |
| Change pickup.current to false | A bot with no other approved source needs help |
| Repeat a message ID on the same account | Only the first copy gets an answer |
| Change the account and reuse the same ID | The message belongs to a separate account |

---

### Ask an agent for a voice test

> Work in sandbox mode with no tools that contact people or update live records. Read the fictional messages, role guide and starter policies. For each case, predict an action and draft the wording as a founder and as a sales rep. Show the evidence and explain any difference. Wait for feedback inside this exercise.

For an isolated provider test, use a dedicated test account, distinct event store, test routine and a transmitter that only records proposed actions. Disable real connectors in that routine. A sandbox run never changes the live role. The installed Markdown version includes the policy for discussion. Run scripts from the original source copy.
