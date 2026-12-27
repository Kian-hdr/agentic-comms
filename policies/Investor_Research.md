[Fundraising](Fundraising.md) · [Connect the scout](Fundraising_Setup.md#3-connect-the-research-sources) · [Investor scoring](Fundraising.md#how-to-calculate-fit-and-conviction)

### Find the right investor

Start with the round. Harbor needs a pre-seed investor who understands industrial cameras, invests in the US and can write a $50,000 check. The scout has two jobs. It first checks whether the research is reliable. Then it decides whether the investor is a fit.

![Research starts with a mandate, checks current evidence and separates personal investments from fund investments before updating Attio.](../assets/fundraising_discovery.svg)

---

### Which scraper or source should I use?

MCP is how the agent calls a service. Apify runs individual scrapers called Actors. Crunchbase and AngelList are sources. A licensed data connector can supply the same fields as a scraper. Use only a route permitted by the source, the subscription and the research mandate. Check coverage, pricing and export rights before each paid run.

| Source or research tool | Best question to ask | Evidence to bring back |
|---|---|---|
| [Attio MCP](https://attio.com/help/reference/attio-ai/attio-mcp) | Who has already spoken to this investor? | Relationship owner, open opportunity, last contact and holds |
| [Crunchbase](https://data.crunchbase.com/) · [Apify search example](https://apify.com/curious_coder/crunchbase-scraper) | Who participated in early rounds of comparable companies? | Announced round, date, fund and co-investors |
| [AngelList](https://www.angellist.com/) | Who leads a relevant syndicate or vehicle? | Named lead and investment vehicle where available to your account |
| [OpenVC](https://www.openvc.app/) · [Investor search Actor](https://apify.com/normdata/openvc-investors-scraper) | Which funds accept submissions at the right stage? | Published criteria and intake route |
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

1. **Start with similar companies.** Find three companies solving adjacent factory problems. Search their early announcements. Extract who participated in the first relevant round, separating early checks from later participation.
2. **Trace the decision maker.** Open the primary thesis and the partner biography. Ask who signed off on a relevant check and in what capacity. A corporate advisor can be helpful without controlling an investment budget.
3. **Look for a route.** Check Attio and authorized introductions for an existing relationship. Record a named introduction, invitation to apply, permitted message channel or no permitted path. A listed address does not itself authorize a campaign.

---

### Turn a batch into a shortlist

```mermaid
flowchart TD
    A[40 fictional source entries] --> B[Merge 12 repeated identities]
    B --> C[28 distinct candidates]
    C --> D[4 suppressed contacts]
    C --> E[24 candidates to assess]
    E --> F[9 stage or mandate mismatches]
    E --> G[8 missing evidence]
    E --> H[7 qualified opportunities]
    H --> I[3 approved introductions]
    H --> J[2 eligible direct routes]
    H --> K[2 waiting for a route]
```

**Result:** 40 records yield five possible contact tasks. Both candidates without a route stay in research. A qualified lead can wait in Attio indefinitely if contact is not permitted.

---

### What changes the research decision?

| Observation | Result |
|---|---|
| A directory says seed. The current fund page explicitly excludes pre-seed. | Hold for this round. Record the exclusion and the review date. |
| A profile cites a $2 million fund check. The person’s angel range is missing. | Keep the institutional opportunity separate. Leave the individual check size unknown. |
| An old CRM record matches a person now working at a different fund. | Preserve the person and history. Check the new firm and its decision process separately. |
| Two sources repeat the same announcement. | Keep one underlying piece of evidence. A syndicated copy adds no independent confirmation. |
| A portfolio company introduces the investor in an existing conversation. | Resume the relationship through its current writer. Cancel competing outreach. |

[Build the Attio card](Fundraising.md#3-build-the-investor-record-in-attio) · [Walk through the call](Investor_Call.md)
