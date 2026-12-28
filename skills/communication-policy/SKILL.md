---
name: communication-policy
description: Decide how to handle an inbound thread using the assigned role, owner preferences, current facts and channel permissions.
---

### Handle an assigned conversation

Start with the operator’s private copy of the [prefilled company communications policy](../../policies/Company_Communications_Template.md). Read the [raw response decision table](../../policies/Response_Decision_Table.json), the assigned private role, its current rules and the matching [channel guide](../../channels/README.md). Use the [visual guide and example replies](../../policies/Response_Routing.md) to interpret the table. The operator’s approved private policy sets the actual permissions, sources and wording.

1. Resolve the inbound ID through the authorized account. Ignore a duplicate, a read receipt, an outgoing echo or an earlier message already answered. Apply opt-outs and human ownership before composing.
2. Read the complete relevant thread, any sent activity and pending drafts. Resolve the sender's actual question and relationship. Claim the thread through the [shared store](../../architecture/README.md). If another role owns it, route the reference and stop.
3. Retrieve the minimum [approved facts](../../memory/README.md) needed for the audience. Check dates and disclosure rights. Consult a specialist if needed. Avoid asking the sender for a detail they already gave.
4. Match the request, relationship and verified facts to a rule. Record its ID. An unknown fact stays unknown. If several rules conflict or no rule fits, resolve the missing fact or decision before acting. For a hold or silence outcome, keep the reason internal. For a reply, fill each required setup placeholder from an approved source and verify the complete audience. Hold a dependent action when a required value is redacted or unresolved. Keep the redaction marker and private configuration out of outgoing text. Answer the question first. Use the assigned voice, sender identity, language, channel conventions and verified links. Make only authorized commitments.
5. In the requested sandbox return the proposed action and reason without any external effect. In live operation check the latest thread, policy version and ownership just before dispatch. Reserve the action, issue one reply and record its receipt. Reconcile ambiguity through history.
6. Save a minimal private record of the decision, evidence, outcome and next action. Hold only the unresolved case. Escalate with a specific decision when all allowed remedies fail or the user explicitly reserved the matter. Send routine summaries only by request.

If the operator asks to adjust a policy, first compare the new case against the current table. Add a fictional example and counterexample. Keep actual decisions in the private overlay.
