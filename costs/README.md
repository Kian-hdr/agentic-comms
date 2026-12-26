[← System overview](../README.md)

# What it costs to run

**Budget $46 per month on average, or $552 for the first year**, for one Grok Bot account, one WhatsApp number, one LinkedIn account and an existing Gmail inbox. Allow **$156 in the first month** because the example pays for a year of LinkedIn access up front.

These are public USD prices checked December 26, 2026. The examples assume a light workload, existing internet and phone service, no trials, no tax and no paid AI overages. Check local checkout prices before subscribing. The template has no license fee.

## Pick a starting point

| Configuration | First month | Monthly equivalent | 12 months |
| --- | ---: | ---: | ---: |
| Explore the guides and run fictional examples locally with an existing agent | $0 | $0 | $0 |
| Grok Bot with an existing Gmail account | $30 | $30 | $360 |
| Grok Bot with WhatsApp and Gmail | $36 | $36 | $432 |
| Grok Bot with LinkedIn and Gmail | $150 | $40 | $480 |
| All three channels | $156 | $46 | $552 |
| All three with Workers Paid | $161 | $51 | $612 |

For all three channels, month one costs $30 + $6 + $120. Months 2 through 12 cost $36 each. If you already pay for the qualifying Grok plan, the two extra connectors together add **$192 per year**. If all services are already covered and have capacity, adding the template costs $0 extra.

## What to buy and why

| Component | Selection and limits | Price used |
| --- | --- | ---: |
| [Grok Bot](https://docs.grok.com/grok-bot/faq) | [Premium](https://grok.com/pricing) is the entry plan with Grok Bot for new individual accounts. Check that your account exposes routine webhook triggers and the required MCP tools before buying. Bots share the account's usage pool. | $30/month |
| [WhatsApp](../channels/whatsapp/README.md) | [WasenderAPI Basic](https://wasenderapi.com/pricing) includes one number, API access, MCP and webhooks. The provider lists no per-message fee. | $6/month |
| [LinkedIn](../channels/linkedin/README.md) | [ConnectSafely API](https://connectsafely.ai/pricing/api) includes MCP and REST. The account receiving [message webhooks](https://connectsafely.ai/docs/webhooks) needs an API seat. Check the provider’s monthly toggle if you want to avoid annual prepayment. | $120/year per account |
| Gmail | [Gmail API Standard](https://developers.google.com/workspace/gmail/api/reference/quota) within quota on an existing mailbox. A [native Gmail trigger](https://docs.grok.com/grok-bot/routine-triggers) can use the bot’s connected app. | $0 extra |
| Custom Gmail push | [Gmail watch](https://developers.google.com/workspace/gmail/api/guides/push) uses [Google Cloud Pub/Sub](https://cloud.google.com/pubsub/pricing). Basic message delivery includes the first 10 GiB per billing account per calendar month, then $40/TiB. Count both publishing and delivery. | $0 within allowance |
| Event receiver | [Cloudflare Workers Free](https://developers.cloudflare.com/workers/platform/pricing/) allows 100,000 requests/day and 10 ms of CPU per invocation. Check CPU use even with a quiet inbox. | $0 within limits |

Before paying for a full year, check account eligibility, channel permissions and the availability of the exact webhook and reply tools in your region. A connector subscription covers that provider’s tools. It cannot grant permissions that the underlying network withholds.

## Optional upgrades

- **Setup agent.** Use one agent you already have. [Codex Free](https://developers.openai.com/codex/pricing/) has limited usage. ChatGPT Plus is $20/month ($240 for 12 months). [Claude Pro](https://claude.com/pricing) includes Claude Code at $20 monthly or $200 prepaid annually. An agent used only for installation can stop after setup. A separate always-on runtime needs its own hosting and model budget.
- **Company mailbox.** If you need a custom address, [Google Workspace Starter](https://workspace.google.com/pricing.html) lists $7/user/month on an annual commitment, or $84 per year before promotions. That takes the three-channel estimate to $636/year plus any domain fee.
- **Memory.** [Isolinear Memory](https://github.com/Kian-hdr/isolinear-memory) can use local Markdown at no license cost. [Obsidian](https://obsidian.md/pricing) is free to use. Sync starts at $4/month billed yearly. Add remote storage, indexing, embeddings and model calls only if your chosen memory setup needs them.
- **Hosting.** Workers Paid starts at $5/month per account. Standard includes 10 million requests and 30 million CPU milliseconds per month, then $0.30 per extra million requests and $0.02 per extra million CPU milliseconds. Track [D1](https://developers.cloudflare.com/d1/platform/pricing/), [Durable Objects](https://developers.cloudflare.com/durable-objects/platform/pricing/) and [Queues](https://developers.cloudflare.com/queues/platform/pricing/) separately if used. A queue write, read and delete usually consume three operations.

## Why a webhook can save credits

Consider the same five-minute inbox check implemented three ways. The first loads the model on every tick. The second uses a small program to check for changes. The third waits for the provider to announce a change.


```mermaid
flowchart TB
    A["An hour with zero messages"] --> B["Timer calls AI"]
    A --> C["Timer checks IDs"]
    A --> D["Webhook waits"]
    B --> E["12 inbox prompts"]
    C --> F["12 API checks"]
    D --> G["0 notifications"]
    E --> X["12 model starts"]
    F --> Y["0 model starts"]
    G --> Z["0 model starts"]
    classDef idle fill:#ccfbf1,stroke:#0d9488,color:#134e4a
    classDef busy fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef check fill:#dbeafe,stroke:#2563eb,color:#172554
    class B,E,X busy
    class C,F check
    class Y,Z,D,G idle
```

The two right-hand paths both avoid idle model usage. A webhook can act before the next timer tick. A low-frequency code check can recover missed notifications. Give the check a saved cursor so it reads only the changes.

### One month with messages

A five-minute schedule runs **8,640 checks** per inbox in 30 days. A webhook can wait for activity and let a small program discard duplicate events and your own outbound echoes before waking a model. It also avoids an average 2½-minute wait for the next check when arrivals are uniformly distributed.

| Example for one inbox over 30 days | Agent starts | Input tokens at 500 per start |
| --- | ---: | ---: |
| Ask the agent to check every five minutes | 8,640 | 4,320,000 |
| Wake it for 20 distinct messages a day | 600 | 300,000 |

This example cuts starts by **93.1%**. It counts only the work of starting a check. Both routes still pay for conversation context, memory retrieval, decisions, replies and retries. A cheap script that polls without waking AI also avoids idle model charges. A busy inbox can trigger more runs than a schedule that batches messages. A fixed subscription bill can stay the same even as usage falls.

[Grok Bot routine limits](https://docs.grok.com/grok-bot/routine-triggers) currently allow 200 runs/hour per routine and 300 across routines per hour. Check those limits as well as weekly usage. Keep events pending when a trigger hits a cap and reconcile before replay. Enable usage alerts and budget for bursts.

## Recalculate with your own traffic

Paste this into Python 3 or run it in a local notebook. Amounts are in USD. Replace the sample counts with the totals from your own usage dashboard.

```python
grok_monthly = 30
whatsapp_monthly = 6
linkedin_annual = 120
worker_monthly = 0
other_monthly = 0  # Hosting, mailbox, memory, paid usage above plan
fixed = grok_monthly + whatsapp_monthly + worker_monthly + other_monthly

days = 30
interval_minutes = 5
eligible_per_day = 20
scheduled = days * 24 * 60 / interval_minutes
events = days * eligible_per_day

# Optional direct API calls only. Leave counts at zero for subscription-only use.
uncached_input = 0
output = 0
api = (uncached_input * 2 + output * 6) / 1_000_000

monthly = fixed + linkedin_annual / 12 + api
print(f"First month: {fixed + linkedin_annual + api:.2f}")
print(f"Monthly equivalent: {monthly:.2f} | Year at this volume: {12 * monthly:.2f}")
print(f"Scheduled: {scheduled:.0f} | Events: {events} | Reduction: {1 - events / scheduled:.1%}")
```

The optional example uses [Grok 4.7 API rates](https://docs.grok.com/developers/models) of $2 per million input tokens and $6 per million output tokens. For 1,000 calls using 2,000 uncached input and 300 output tokens each, this adds $5.80/month, or $69.60/year. Add billable tools separately. For [Grok Bot subscription usage](https://docs.grok.com/grok-bot/faq), use your actual extra credit spend in `other_monthly`. Counting those same runs again as API calls would double the estimate.
