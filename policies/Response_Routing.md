[Company operating policy](Company_Communications_Template.md) · [Policy guide](README.md) · [Raw decision table](Response_Decision_Table.json) · [Policy skill](../skills/communication-policy/SKILL.md) · [Offline examples](../sandbox/README.md)

### How should the agent respond?

“Do you have a role for me?” and “Where do I file my expenses?” can reach the same inbox. The first question needs evidence about hiring. The second needs an authenticated employee and an applicable staff policy. Someone who is both an employee and a customer might instead be asking about a personal order. Route the **request in this thread** using the relationship relevant to that request.

This is a public starter policy for companies to adapt. The questions and replies are fictional. Recruiting branches describe choices a company can make based on its actual needs. The employee examples are suggested workflows.

The replies below are fictional. Fill placeholders such as `{{role_title}}` from a verified source before sending. Private records such as the hiring plan determine which reply applies.

First check stops, duplicates, delivery and ownership. Route applications to recruiting, employee matters to the people team, investment to investor relations and purchases to the customer team.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart:
    nodeSpacing: 10
    rankSpacing: 20
    htmlLabels: false
    padding: 18
---
flowchart TD
    G["Read the current thread"] --> B{"Stop signal?"}
    B -->|"Yes"| S["Respect the pause,<br/>opt-out or takeover"]
    B -->|"No"| D{"Duplicate or<br/>uncertain send?"}
    D -->|"Yes"| R["Reconcile"]
    D -->|"No"| W["Verify the owner"]
    W --> X["Route by the question<br/>Jobs → Recruiting<br/>Staff → People team<br/>Capital → Investor relations<br/>Orders → Customer team<br/>Other → Assigned owner"]
```

[Editable source](../diagrams/request_and_responsible_team.mmd)

The functions in the diagram supply evidence or accept a handoff. The current thread writer stays responsible until another owner accepts. A specialist can advise privately while the original writer sends the answer. Where two questions are genuinely separate, assess each obligation and its audience. Recheck the latest thread before sending one coordinated reply.

---

### Read the raw table as an agent

Load [Response_Decision_Table.json](Response_Decision_Table.json). Run the global `controls` first. Then match the verified `audience`, `intent` and **all** facts in a row’s `when` object. The `evidence` field states what supports those facts. The row supplies a stable ID, responsible function, action, instruction and example reply. A `null` reply means there is no outward-facing text for that step.

For example, “Can I read the full deck?” identifies a request. The sender’s words cannot establish release or access. After checking those privately, the verified context can be `investor / materials / requested=deck / release_access=verified`. This selects `investor.deck`. If access remains unresolved, `investor.release_pending` holds the reply while the writer checks. An unlisted combination, conflicting evidence or missing required value also keeps the affected action pending.

Use approved sources to fill only the placeholders the exact recipient may see. Adapt the example to the question and thread language. A transfer requires acceptance, an exception requires the designated decision, and a claim that a file was delivered requires delivery evidence.

---

### Recruiting and internships

Clarify an unspecified role. Check current and future fit separately, then share an application path, decline for now, decline firmly or verify missing evidence.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart:
    nodeSpacing: 10
    rankSpacing: 20
    htmlLabels: false
    padding: 18
---
flowchart TD
    A["If the role is unclear,<br/>ask which role"] --> C{"Opening fits?"}
    C -->|"Yes"| O["Application<br/>route"]
    C -->|"Unknown"| U["Check with<br/>recruiting"]
    C -->|"No"| F{"Planned<br/>need fits?"}
    F -->|"Yes"| W["Decline<br/>for now"]
    F -->|"Verified no"| N["Firm<br/>decline"]
    F -->|"Unknown"| V["Verify<br/>the plan"]
```

[Editable source](../diagrams/hiring_need_and_evidence.mmd)

| What the applicant asks and what recruiting verifies | Decision and example |
|---|---|
| “Can I apply?” An approved opening fits the work they described. | **Route to recruiting.** “We have an opening for {{role_title}}. You can apply at {{application_link}}.” |
| “Do you need someone with my background?” There is a documented future need and no suitable opening today. | **Soft decline.** “We don’t have an opening in that area right now. Thanks for telling us about your work.” Keep the internal plan private. |
| “Could I join in this role?” The hiring owner has checked both current and planned roles and found no foreseeable match. | **Firm decline.** “We won’t be taking this application further. Thank you for considering us, and I wish you well with your search.” This decision applies to the application at hand. |
| “Can I work for you?” The type of work is missing and changes the answer. | **Clarify.** “What kind of role are you looking for?” If the missing fact is the company’s plan, ask the hiring owner privately. |
| “Is this internship paid?” An approved posting contains the compensation terms. | **Answer from the posting.** Route a matched applicant through the paid placement process. When someone explicitly asks for an unpaid placement, route it to the designated owner to check requirements and supervision. |
| “Can you promise me an offer?” The writer has no offer authority. | **Escalate privately.** A verified match grants access to the application process. An offer requires its own decision. |

Base hiring fit on the role requirements and the applicant’s relevant experience. Retaining an application, promising to follow up or sharing an unpublished opening each needs its own basis.

---

### Current employees

These examples let operators configure ordinary internal support and confidential employee cases separately from recruiting.

| What the employee asks and what the writer checks | Decision and example |
|---|---|
| “Where do I file an expense claim?” Staff identity, policy version and access are verified. | **Reply in the approved staff channel.** “The current policy says {{policy_answer}}. You can find it in {{staff_policy_link}}.” |
| “Can you send the handbook to this address?” The writer cannot verify the account. | **Clarify identity.** “Please make this request through your usual signed-in staff channel.” |
| “My pay looks wrong.” This is an individual case for the designated confidential intake. | **Transfer privately.** The accepted owner may say, “Please use {{private_staff_intake}} so the people team can review this with you privately.” |
| “Can I approve an expense outside the policy?” The writer’s authority excludes the exception. | **Escalate privately.** Give the approver the narrow decision and relevant policy. Keep the exception pending. |

---

### Investors and fundraising advisers

| What comes in and what the writer checks | Decision and example |
|---|---|
| “Could you send a short overview?” The overview is released for everyone on the thread. | **Reply with the overview.** “You can read the one-page overview at {{overview_link}}.” |
| “Can I read the full deck?” The current deck and access are verified. | **Reply with the deck.** “You can read the full deck you asked for at {{deck_link}}.” If an essential file or permission is unresolved, hold this reply internally. |
| “Can our team review the data room?” Named recipients, authorization and usable access are confirmed. | **Share only that access.** “You can open the approved materials at {{room_link}}.” A new guest triggers a new audience check. |
| “Could we talk?” A material fit question remains after research. | **Clarify.** “Would you be investing personally or through a fund?” Once fit, interest and purpose qualify, offer the approved calendar. A shared link alone does not confirm a booking. |
| “We’ll pass.” The notice is generic and asks nothing. | **Record and stop.** No outward reply. Specific, personal feedback warrants a brief thank-you. An explicit invitation to revisit a milestone can be recorded separately. |
| “Can we help you raise?” The adviser’s fees are unclear. | **Ask how fees work.** “Do you charge anything upfront, a retainer or deposit, or only a fee after an investment?” Decline excluded terms. Refer proposed commitments to the authorized decision maker. |

When an investor introduces another investor, link the referral privately. Check each recipient’s permissions, thread and existing owner independently. Investor Relations keeps the fundraising matter through its existing claim or an explicitly accepted transfer. [Referral example](Meeting_Followup.md#when-one-investor-refers-another)

The raw table also covers authorized first contact, official form redirects, courtesy acknowledgments and milestone questions. Research fit alone supplies neither interest nor permission to send private material. [Investor journey](Fundraising.md)

---

### Customers

| What the customer asks and what the writer checks | Decision and example |
|---|---|
| “Can your service handle our use case?” A current public source supports part of the scope. | **Answer and qualify.** “We support {{released_capability}}. What volume do you expect?” |
| “What would this order cost?” Product, quantity, eligible buyer and approved terms are known. | **Give the price and basis.** “For that quantity, the published price is {{price_and_basis}}.” An estimate must say what it covers and what could change it. |
| “Could you quote this project?” The contracting party changes eligibility. | **Clarify.** “Which company would sign the agreement and pay for the project?” |
| “Has my order shipped?” The order, customer and current status match. | **Reply privately.** “Your order is {{order_status}}.” If access is unclear, give the approved verification route first. |
| “Can you guarantee an earlier delivery date and a discount?” This exceeds the writer’s authority. | **Escalate the exception.** Check actual capacity and the standard alternative. Keep the proposed change pending. |
| “What can you do about the damaged item?” A verified order qualifies for a documented remedy. | **Explain the remedy.** “Your order qualifies for {{approved_remedy}}.” Record a refund or replacement as completed only after confirmation. |

---

### Other business requests

| Request | What changes the answer |
|---|---|
| Vendor pitch | Ask about a concrete purchasing requirement when there is a current need. Decline for now when future relevance is plausible. Give a clear decline for a specific offer with no foreseeable fit. Irrelevant bulk mail can be left unanswered. |
| Partner or technical proposal | Verify the counterpart and concrete contribution. Ask “Which part of the pilot would you want us to deliver?” Consult a specialist privately for unresolved technical claims. |
| Sponsorship | When support is offered, ask what the sponsor contributes and expects. When support is requested, check scope, timing and authority. If support is unavailable by the deadline, decline the request. |
| Meeting or event invitation | Check purpose, availability and the owner’s attendance preferences. An authorized writer may accept or decline without disclosing a private itinerary. |
| Formal notice | Verify the represented party and required channel. Preserve the deadline and route it privately to the authorized representative. |
| Public account question | Offer the approved private intake route. Keep order details and personal information out of a public reply. |
| Promised follow-up | Verify the actual agreement and later thread activity. Deliver the permitted item once. If a delivery outcome is unclear, check the provider record before any retry. |

#### How a completed call changes the reply

| Verified situation | Decision |
|---|---|
| A fundraising call or customer meeting produced a useful promised item. | Investor Relations or the assigned sales writer verifies the exact thread, audience and released item, then sends one useful email. Inbox coordinates mixed or unresolved purposes. |
| A required transcript segment or participant identity is missing. | Hold the dependent action. Retry the occurrence within its configured limits, then route the unresolved item for private review. Label notes-only evidence when policy permits it. |
| A person already sent the follow-up. | Suppress the duplicate email. Verify private meeting notes and each outstanding company promise separately. An explicit takeover governs its actual scope. |
| A breakdown was promised by Friday and is still pending. | Resolve the agreed date and owner. Create or reuse the native Linear issue and private calendar work block. Record someone else’s commitment separately. |

[Calendar trigger, source alternatives, effect readback and referral policy](Meeting_Followup.md)

To adapt the table, replace the generic owner roles with private assignments, bind each fact to its authoritative source, and test a positive case, an exclusion and missing evidence for each route. Start with [fictional offline conversations](../sandbox/README.md).
