[Fundraising MCP directory](Fundraising_MCPs.md) · [Fundraising](Fundraising.md) · [Connect the scout](Fundraising_Setup.md#3-connect-the-research-sources) · [Investor scoring](Fundraising.md#how-to-calculate-fit-and-conviction)

### Find the right investor

At Exlumina we work backward from comparable companies. We start with the stage and thesis in our private round brief, then look for the people who actually funded similar teams. The [fictional shortlist](Fundraising.md#2-research-qualify-and-route) includes three angels, a seed fund, a family office and a corporate venture team. The underlying investor list and board values stay private.

[Compare an individual check with a fund investment.](Fundraising.md#2-research-qualify-and-route)

---

### Choose an investor data connector

[Install the starter MCPs](Fundraising_Setup.md#connect-the-fundraising-mcps) first. Add one source when you can name the field you still need.

#### Optional discovery and verification

| Need | Connection and first check |
|---|---|
| Fund thesis and application route | Follow [OpenVC’s beta MCP setup](https://www.openvc.app/ai-startup-fundraising). Prefer its direct connector for supported queries. Check the current mandate on the fund website. |
| VC coverage | Compare [Capital Atlas](https://capitalatlas.ai/vc-mcp) and [VCsift](https://www.vcsift.com/api/). Check transport and available search fields before choosing. |
| Family offices | Use [Yedabase](https://yedabase.com/mcp) to research mandate and geography. |
| Warm introductions | Connect [CTD](https://ctd.ai/integrations-mcp) at `https://app.ctd.ai/mcp`. Confirm the relationship privately. |
| Additional evidence | Use [Parallel](https://parallel.ai/mcp) for source research or [Apollo](https://docs.apollo.io/docs/apollo-mcp) for permitted contact verification. Keep messaging disabled. |
| Existing fund operations | [AngelList](https://claude.com/marketplace/connectors/angellist) supports administration of existing funds and vehicles. Use the discovery sources above for broad prospect searches. |

#### Paid alternatives and account limits

| Provider | How to connect and what to verify |
|---|---|
| [Crunchbase](https://data.crunchbase.com/docs/mcp-overview) | Follow the provider’s client setup with licensed access. Retrieve a comparable company’s round history and match the investing entity to the entry round. |
| [Dealroom](https://dealroom.co/mcp/) | Register `https://mcp.dealroom.app/mcp`. For Codex configure the provider’s API key through its documented private authentication settings. Check the earliest verified round for VC 1. |
| [8Raise](https://8raise.com/api-docs) | Add `https://mcp.8raise.com/mcp`. Inspect `find_company_investors` and the run price before authorizing a paid lookup. |
| [Angels Partners](https://angelspartners.com/ai-assistant) | Connect `https://angelspartners.com/mcp-app` with Prime or Managed access. Keep outreach confirmation enabled. |
| [Tracxn](https://help.tracxn.com/en/articles/15131870-available-data-tools-with-tracxn-mcp) | Inspect the data tools available under your subscription and confirm round coverage. |

Use the same [qualification checks](#turn-a-batch-into-a-shortlist) across providers. A repeated announcement counts once.

---

### Which scraper or source should I use?

MCP is how the agent calls a service. Apify runs individual scrapers called Actors. Crunchbase provides investment data. AngelList primarily serves fund administration. A licensed data connector can supply the same fields as a scraper. Use only a route permitted by the source, the subscription and the research mandate. Check coverage, pricing and export rights before each paid run.

| Source or research tool | Best question to ask | Evidence to bring back |
|---|---|---|
| [Attio MCP](https://attio.com/help/reference/attio-ai/attio-mcp) | Who has already spoken to this investor? | Relationship owner, open opportunity, last contact and holds |
| [Crunchbase](https://data.crunchbase.com/) · [Apify search example](https://apify.com/curious_coder/crunchbase-scraper) | Who participated in early rounds of comparable companies? | Announced round, date, fund and co-investors |
| [AngelList](https://www.angellist.com/) | Who leads a relevant syndicate or vehicle? | Named lead and investment vehicle where available to your account |
| [OpenVC beta MCP](https://www.openvc.app/ai-startup-fundraising) | Which funds accept submissions at the right stage? | Published criteria and intake route |
| [Signal by NFX](https://signal.nfx.com/) · [Investor discovery Actor](https://apify.com/redoy49/signal-nfx-investor-scraper) | Which partners focus on this stage and industry? | Partner, focus and a lead to a possible introduction |
| [Dealroom](https://dealroom.co/) · [Portfolio Actor](https://apify.com/silentflow/dealroom-scraper-ppe) | Which funds repeatedly back similar companies? | Portfolio links and activity by region |
| [Shizune](https://shizune.co/) · [Investor directory Actor](https://apify.com/normdata/shizune-scraper) | Which investors have relevant patterns in a specific market? | Candidate names and comparable investments |
| [Angel Match](https://angelmatch.io/) · [Directory Actor](https://apify.com/normdata/angelmatch-scraper) | Which personal angels have operating experience? | Names and public profile references to verify |
| [PitchBook](https://pitchbook.com/) or [Tracxn](https://tracxn.com/) | Which firms have a relevant investment history? | Licensed records within your data rights |
| [MAGNiTT](https://magnitt.com/) | Who invests in the Middle East and other covered markets? | Regional rounds and named participants |
| [LinkedIn](https://www.linkedin.com/) and authorized professional tools | Is this person still the right partner? | Current position, responsibilities and existing relationship |
| [SEC EDGAR](https://www.sec.gov/edgar/search/) | Is there a filing to corroborate a US offering or fund identity? | Entity name, filing date and what the filing actually states |
| [Apify Website Content Crawler](https://apify.com/apify/website-content-crawler) | What does the fund say on its own website? | Mandate, team, excluded sectors and application process |
| [Apify Web Scraper](https://apify.com/apify/web-scraper) | Can I extract a permitted, consistently formatted portfolio table? | Company, round, partner, source URL and date |
| [Apify Store](https://apify.com/store) or an approved search API | What did a company announce about its lead investor? | A dated primary announcement and named participants |

Third-party Actors are candidate tools. Validate the maintained version, date, cost, permitted data and sample output before relying on one. Prefer a provider’s authorized API or export for gated data. Never bypass sign-in, privacy settings, rate limits or restrictions on collection. No service in this list is required for every round.

---

### Build a search in three passes

1. **Start with comparable companies.** Search for satellite manufacturers and suppliers of orbital infrastructure. Compare what each company was building when it raised. Separate manufacturing businesses from software companies serving the same customers.
2. **Trace the decision maker.** Open the primary thesis and the partner biography. Ask who signed off on a relevant check and in what capacity. A corporate advisor can be helpful without controlling an investment budget.
3. **Look for a route.** Check Attio and authorized introductions for an existing relationship. Record a named introduction, invitation to apply, permitted message channel or no permitted path. A listed address does not itself authorize a campaign.

---

### Turn a batch into a shortlist

**Trace Angel 1 back to the original investment.** An investor directory gives us a lead. The agent checks what that person funded and when.

Round records and permitted public evidence establish who invested. Personal and fund mandates are assessed separately, with ambiguous cases held for research.

```mermaid
---
config:
  theme: dark
  htmlLabels: false
  themeCSS: '& { background-color: #191a1d; }'
  flowchart: {htmlLabels: false, padding: 18, diagramPadding: 16}
---
flowchart TD
    A[Exlumina round brief] --> B[Crunchbase funding rounds]
    B --> C[Match investor to round and company]
    C --> D[Apify MCP reads permitted public sources]
    D --> E{Who invested?}
    E -->|Individual| F[Angel 1]
    E -->|Fund| G[Check fund mandate and partner]
    E -->|Unclear| H[Keep in research]
    F --> I[Compare entry stage and thesis]
    G --> I
    I --> J{Current mandate fits?}
    J -->|Yes| K[Check founder fit and contact route]
    J -->|Unclear| H
    J -->|No| L[Save exclusion in Attio]
```

[Editable source](../diagrams/investing_entity_research.mmd)

| Step | What we look up | What goes on the board |
|---|---|---|
| **1. Search Crunchbase** | Use licensed access to find comparable organizations. Read funding rounds in date order. Join each round to its participating investors and keep the earliest **verified** participation for each pair. | Company, round reference, date, stage and source. Mark earlier participation unknown when coverage is incomplete. |
| **2. Check the original announcement** | Through Apify MCP, run an approved scraper on permitted company newsrooms, investor websites and portfolio pages. Extract the named investing entity and the relevant passage. | Original URL, date, role and evidence. A partner quoted on behalf of a fund gets fund credit only. |
| **3. Compare the businesses** | What did each company sell, who bought it and what had the founders demonstrated at entry? A satellite manufacturer building its first production line and a mature imagery reseller can both carry the same space tag. | Record the shared technical or commercial challenge and the most important difference. |
| **4. Check stage** | Compare the first verified check with our current round. If Angel 1 only joined a later growth round, the portfolio match alone leaves early-stage fit unproven. | Entry stage, follow-on history, geography and check range. Keep undisclosed amounts unknown. |
| **5. Check founder fit** | Look for a stated preference for technical founders or evidence of backing teams taking hardware from prototype to production. Compare that evidence with the approved founder brief. | Save the specific connection and source. Leave unsupported preferences blank. |
| **6. Check the current thesis** | Read the latest mandate, exclusions and recent activity. Resolve conflicting sources before outreach. | Write the [fit rationale](Fundraising.md#how-to-calculate-fit-and-conviction), evidence gaps and permitted introduction route. |

**Angel 1 on the private board**

| Field | Public view |
|---|---|
| Comparable company and investment announcement | `{{comparable_round}}` |
| Investing entity and stage at entry | `{{investing_entity}}` |
| Founder fit and thesis evidence | `{{thesis_evidence}}` |
| Fit score and latest investor signal | `{{fit_and_signal}}` |

The scout checks Attio again before handing over the record. A duplicate source strengthens the record only if it supplies independent evidence. A missing contact route keeps the Deal in research.

[Crunchbase organization cards](https://data.crunchbase.com/reference/getorganizationcard-2) · [Apify MCP](https://docs.apify.com/platform/integrations/mcp)

---

### What changes the research decision?

| Observation | Result |
|---|---|
| A directory says seed. The current fund page explicitly excludes pre-seed. | Hold for this round. Record the exclusion and the review date. |
| A fund discloses its check range. The partner’s personal range is unknown. | Keep the institutional opportunity separate. Leave the individual check size unknown. |
| An old CRM record matches a person now working at a different fund. | Preserve the person and history. Check the new firm and its decision process separately. |
| Two sources repeat the same announcement. | Keep one underlying piece of evidence. A syndicated copy adds no independent confirmation. |
| A portfolio company introduces the investor in an existing conversation. | Resume the relationship through its current writer. Cancel competing outreach. |

[Build the Attio card](Fundraising.md#3-build-the-investor-record-in-attio) · [Walk through the call](Investor_Call.md)
