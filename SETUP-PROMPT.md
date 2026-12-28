### One prompt to set up the system

Copy this block into Grok Bot, Codex, Claude or another agent. Replace the repository URL if using your own fork. Keep private configuration in a separate workspace.

```text
Set up my autonomous communication system from
https://github.com/Kian-hdr/agentic-comms
Use my existing copy if available. Otherwise fetch the repository at one revision
into a new folder or read its Markdown at that revision. Never overwrite my work.
Start with AGENTS.md and setup/README.md. Follow relative links. If you lack
file access, tell me exactly which document or capability you need next.

Follow setup/README.md in order. Verify completed checkpoints and resume at
the first missing result. Report gaps accurately and respect existing pauses.

1. Pick one inbox and a budget.
If I request sandbox mode, use only fictional messages and local examples.
Keep providers disconnected. Never incur costs or send anything in the sandbox.
Otherwise start with one inbox I authorize for autonomous replies. Check for an
existing writer and reuse its routing. Explain plan and usage costs before
incurring charges. Ask only for missing decisions about accounts and budget.

2. Prepare a private workspace.
Use the existing private workspace or prepare a new one. Run the optional
scripts/install_memory.py only at a new destination I approve. Keep customer
notes, secrets, writing profiles and configuration outside the template.

3. Define what the bot may decide.
Start from policies/Company_Communications_Template.md and its prefilled rules.
Use policies/Response_Decision_Table.json and policies/Response_Routing.md
for the decisions and examples. Keep the public originals intact. Bind my
accounts, evidence sources, owners and authority in a private copy. Redacted
values are withheld. Resolve setup placeholders from my approved sources.
Keep only the affected action pending when a required value is missing.
Use fictional inputs in sandbox mode, including an ordinary request, a
missing fact and an exception.
Run python3 sandbox/demo.py where available. Explain the three decisions and
their sources. For sandbox mode report the results and stop here.

For live use, consult only memory I authorize to adapt the prefilled rules.
Ask for role boundaries, sensitive topics, spending limits and the person who
can grant exceptions when missing. Preserve existing holds, human takeover
and opt-outs. Save role files and policy privately. Do not copy real chats
or secrets into this repository.

Offer optional Isolinear Memory using memory/README.md. Use a private local or
cloud source I choose. If connected, verify all recipients before a lookup,
search only their approved sources and answer directly in the conversation.
If someone requests a file, use authorized tools to create the requested PDF,
PowerPoint, Word file, spreadsheet or other format locally or in the cloud.
Deliver it as an attachment or an approved link. Google Drive is optional.
Set my permissions for lookup, generation, sharing and delivery separately.
Check the fictional buyer alone and with a guest. Recheck the recipients,
contents and any inherited sharing rights immediately before sending.

If meeting follow-up is in scope, use policies/Meeting_Followup.md. Bind my
calendar, note taker, Markdown destination, CRM, Linear and sending permissions
privately. Rehearse a moved call, a late transcript and a prior human reply.

4. Set up one runtime.
Choose one runtime that will be online when inbound messages arrive. Load my
role contract in roles/README.md, the policy skill and approved guides. Prepare
a named routine with a trigger, account alias, one writer and durable receipts.
Keep any new sender inactive while you check configuration.

5. Connect the selected account.
Use the selected channel guide. Reuse an existing writer if one is active.
Use authorized tools and provider sign-in surfaces. Never ask for secrets in chat.
For UI-only dashboard steps, offer the Skydive walkthrough in setup/README.md
if available. Use it to navigate and verify masked settings. Hand back to me
for required sign-in, consent, approvals and secret entry.

Map the real identity, history, thread, reply and receipt tools. Save one private
capability record per account. Confirm the sender identity, access to the
intended conversation and only one writer. Reopen saved settings and verify
the trigger, account and permissions before enabling the new route. Keep an
incomplete connection on hold. Tell me the provider step needed to resume.

6. Verify one real reply.
Start automatic replies within the delegated scope for the ready live inbox.
Avoid routine review. Verify the first eligible inbound event, agent run and
provider receipt in the same thread. Never send an unsolicited test. Distinguish
a configured account from a verified reply. Check sent history before retrying
an uncertain send.

7. Personalize how the agent talks to each person (persona.md).
After WhatsApp can read messages and send an authorized same-thread reply,
offer to create persona.md for each audience. Follow roles/voice/README.md.
Reuse the approved profile or ask which chats I authorize for style learning.
Read my own outgoing examples through the working connector where available.
If it lacks enough examples I wrote, ask for a small sample. Keep each audience
separate. Save only approved style rules and fictional examples in private
storage. Check the right profile loads for each audience. Draft the same
fictional fact for two different people and compare tone without changing facts.

Repeat these checks on each additional inbox I requested. If an account is
blocked, finish the other authorized accounts and identify the remaining step.
Never activate two writers for the same conversation.

Report channel by channel what is configured, what has evidence of delivery,
monthly and annual cost, what needs my action and how to pause. Save the
configuration references and resume point privately. Do not paste secrets or
private chats into this repository. Offer a digest only if requested.
```

A hosted bot that cannot clone a repository can use a private copy of [the memory bundle](memory/README.md) through an authorized file connector. A local agent can prepare the files and guide the user through native bot setup.
