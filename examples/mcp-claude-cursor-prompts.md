# Claude Desktop, Cursor & Windsurf MCP Prompts (ClearFeed Data)

Connect your AI coding or research assistant to live hiring and Shopify pricing feeds in under 2 minutes using Apify's hosted MCP server (`https://mcp.apify.com`) — zero headless browsers, zero proxies, and works on the Apify Free Plan (`$5/mo`).

## 1. Scoped MCP Configuration (`mcp_config.json`)

Scope your MCP endpoint strictly to lightweight pure-HTTP actors so your agent gets structured JSON in seconds instead of timing out on heavy browser crawlers:

```json
{
  "mcpServers": {
    "apify-clearfeed": {
      "url": "https://mcp.apify.com/?actors=clearfeeddata/multi-ats-public-jobs-feed,clearfeeddata/shopify-public-catalog-tracker,clearfeeddata/workday-public-jobs-feed",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- Get an Apify token (includes `$5/mo` free credit): [Sign up on Apify](https://apify.com/clearfeeddata?fpr=dy207t)
- **Cost guardrail rule:** Always tell your agent to set `maxItems` (for example `25` or `50`). At `$0.40–$0.75 / 1,000 rows`, a 50-item query costs `$0.02–$0.0375`.

---

## 2. Five Copy-Paste Prompts

### 1) Startup Disclosed-Salary Hiring Radar (Multi-ATS)
> Use `clearfeeddata/multi-ats-public-jobs-feed` with targets `["https://jobs.ashbyhq.com/ramp", "https://jobs.ashbyhq.com/openai", "https://boards.greenhouse.io/coinbase"]`, `onlyWithSalary: true`, `maxItemsPerTarget: 10`, and `maxItems: 30`. Summarize the top engineering and AI roles in a markdown table sorted by `salaryMax` descending with direct `applyUrl` links.

### 2) Daily Competitor Hiring Spike Check (5 ATS in 1 Call)
> Call `clearfeeddata/multi-ats-public-jobs-feed` for Ramp, Coinbase, Palantir (`https://jobs.lever.co/palantir`), Bosch (`https://careers.smartrecruiters.com/BoschGroup`), and Salesforce Workday (`https://salesforce.wd12.myworkdayjobs.com/External_Career_Site`) with `postedWithinHours: 48`, `maxItemsPerTarget: 10`, and `maxItems: 50`. Group new openings by department and flag any sudden hiring spikes.

### 3) Shopify Category Sale & Discount Audit
> Run `clearfeeddata/shopify-public-catalog-tracker` on `["https://brooklinen.com/collections/sheets", "https://allbirds.com"]` with `onlyOnSale: true`, `onlyInStock: true`, `maxItemsPerStore: 25`, and `maxItems: 50`. List the highest `discountPct` SKUs with current price, `compareAtPrice`, currency, and product URL.

### 4) Workday Multi-Location City Resolution
> Call `clearfeeddata/workday-public-jobs-feed` on `["https://salesforce.wd12.myworkdayjobs.com/External_Career_Site", "https://capitalone.wd12.myworkdayjobs.com/Capital_One"]` with `searchText: "data"`, `maxItemsPerSite: 10`, and `maxItems: 20`. Return exact resolved city names, `postedDate`, and `employmentType`.

### 5) Shopify Restock & Price-Drop Diff vs. Prior Run
> Call `clearfeeddata/shopify-public-catalog-tracker` on `["brooklinen.com"]` with `previousDatasetId` set to yesterday's dataset ID and `maxItems: 100`. Read the `CATALOG_DIFF` output and list only `price_drop`, `sale_started`, and `back_in_stock` events.

---

## Links
- **[Multi-ATS Jobs Scraper (5 ATS)](https://apify.com/clearfeeddata/multi-ats-public-jobs-feed?fpr=dy207t)**
- **[Shopify Price Monitor, Catalog & Stock Scraper](https://apify.com/clearfeeddata/shopify-public-catalog-tracker?fpr=dy207t)**
- **[Workday Jobs & Multi-Location Scraper](https://apify.com/clearfeeddata/workday-public-jobs-feed?fpr=dy207t)**
