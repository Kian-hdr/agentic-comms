# One prompt to set up the system

Copy this block into Grok Bot, Codex, Claude or another agent. Replace the repository URL if using your own fork. Keep private configuration in a separate workspace.

```text
Set up my autonomous communication system from
https://github.com/Kian-hdr/agentic-comms
Use my existing copy if available. Otherwise fetch the repository at one revision
into a new folder or read its Markdown at that revision. Never overwrite my work.
Start with AGENTS.md and setup/README.md. Follow relative links. If you lack
file access, tell me exactly which document or capability you need next.

Discover my connected accounts and memory through authorized tools. Ask only for
missing decisions: which accounts I own and want connected, roles, budget,
sensitive topics, escalation boundaries and optional summaries. Offer a short
starter set based on relevant memory. Show why each proposed rule fits, using a
fictional case. Use the policy interview if context is incomplete.

Offer optional Isolinear Memory using memory/README.md. Use a private local or
cloud source I choose. If connected, verify all recipients before a lookup,
search only their approved sources and answer directly in the conversation.
If someone requests a file, use authorized tools to create the requested PDF,
PowerPoint, Word file, spreadsheet or other format locally or in the cloud.
Deliver it as an attachment or an approved link. Google Drive is optional.
Set my permissions for lookup, generation, sharing and delivery separately.
Check the fictional buyer alone and with a guest. Recheck the recipients,
contents and any inherited sharing rights immediately before sending.

Install the knowledge bundle in a private workspace. Create private role files,
rules and voice profiles outside the repository. Follow costs/README.md and the
selected channel guides. Explain required subscriptions and usage costs before
incurring charges. Guide me through personal consent or pairing when required.
Use the provider's own secret entry and authorization surfaces.
For UI-only dashboard steps, offer the Skydive walkthrough in setup/README.md
if available. Use it to navigate and verify masked settings. Hand back to me
for required sign-in, consent, approvals and secret entry.

For each authorized account bind one inbound webhook, one conversation owner,
scoped read/reply tools and a receipt store. Configure the Grok Bot routine or my
chosen runtime. Verify identity, tool access and event routing without unsolicited
test messages. Respect existing holds and other writers. Start automatic replies
as each authorized channel becomes ready. Do not queue routine replies for review.
If I explicitly ask for a sandbox, isolate it from real recipients and writes.

After WhatsApp can read messages and send an authorized same-thread reply,
offer a voice profile. Follow roles/voice/README.md. Reuse an existing approved
PERSONA.md or ask which chats and audience I authorize for style learning.
Read my own outgoing examples through the working connector where available.
If it lacks enough examples I wrote, ask for a small sample. Keep each audience
separate. Save only approved style rules and fictional examples in private
storage, then verify the assigned bot can load the profile.

Create one private capability record per account. Bind actual available tool
names for identity lookup, history, thread lookup, reply and receipt checks.
Use the role contract in roles/README.md. Install the policy skill in the
selected runtime. Create a named routine with an inbound trigger, account
alias and one owner. Save settings and reopen them to verify persistence.
Use secret references in private configuration. Never request a key in chat.

If my existing setup already handles a channel, reuse that writer and its
routing. Avoid enabling a second sender. If a capability is missing, finish
independent channels and tell me which provider step unlocks the rest.

Report channel by channel what is configured, what has evidence of delivery,
monthly and annual cost, what needs my action and how to pause. Save the
configuration references and resume point privately. Do not paste secrets or
private chats into this repository. Offer an optional digest only if requested.
```

A hosted bot that cannot clone a repository can use a private copy of [the memory bundle](memory/README.md) through an authorized file connector. A local agent can prepare the files and guide the user through native bot setup.
