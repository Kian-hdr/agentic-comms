[Overview](../README.md) · [Policies](../policies/README.md) · [Troubleshooting](../troubleshooting/README.md)

### Try fictional conversations

Run this if you want to try a policy before using it. It works offline with Python 3.9 or newer and the standard library. Run from the repository root.

```sh
python3 sandbox/demo.py
```

The [messages](messages.json) contain fictional incoming questions and the facts the shop has already checked. The [shop policy](policy.json) supplies its hiring needs and discount limit. For applicant, employee, investor and customer routing, the demo reads the same [raw decision table](../policies/Response_Decision_Table.json) as the policy skill. The [visual guide](../policies/Response_Routing.md) explains the branches.

For example, try “Could I read the full deck?” The fixture specifies that the request is for the deck and release access has been verified. The demo prints the matching rule, the role responsible and the sample answer with a fictional link. Change `release_access` to `unverified` and it holds the reply. Remove the verified link while keeping access approved and it also holds.

The Harbor review shows how the agent handles a missing transcript segment and a verified receipt for the follow-up email. The receipt settles the email only. Check the private task and calendar block separately. The investor introduction examples show how the agent handles an unverified relationship, an unaccepted handoff and a verified single writer. Each internal instruction is printed only for the person running the demo.

The fixture fields `facts`, `skills_match` and `values` represent checks made outside the conversation. A sender's claim in `question` cannot supply those values. The demo only prints the decision. A transfer names the role that would handle the next step.

| Change one input | Expected difference |
|---|---|
| Raise discount_limit from 5 to 10 | A qualified 10% request becomes an automatic reply |
| Remove design from future_roles | The hiring need becomes unknown and the bot holds the decision |
| Move design from future_roles to no_foreseeable_roles after confirming it has no current or planned opening | The hiring rule gives a firm decline |
| Remove the employee’s verified identity | The policy answer is held |
| Change pickup.current to false | A bot with no other approved source needs help |
| Repeat a message ID on the same account | Only the first copy gets an answer |
| Change the account and reuse the same ID | The message belongs to a separate account |

---

### Ask an agent for a voice test

> Work in sandbox mode with no tools that contact people or update live records. Read the fictional messages, role guide and starter policies. For each case, predict an action and draft the wording as a founder and as a sales rep. Show the evidence and explain any difference. Wait for feedback inside this exercise.

For an isolated provider test, use a dedicated test account, distinct event store, test routine and a transmitter that only records proposed actions. Disable real connectors in that routine. A sandbox run never changes the live role. The installed Markdown version includes the policy for discussion. Run scripts from the original source copy.
