# ClearFeed Data — Zero-Proxy Public Data Starters (Python, n8n, Make & MCP)

Fast, predictable public data feeds for **company career sites (5 ATS platforms)** and **Shopify competitor catalogs** — running natively on Apify with **zero headless browsers, zero proxy costs, and `$0` Actor start fees**.

> **Apify Free Plan Ready:** Every Apify account includes `$5/mo` free credit — enough for **5,000–12,500 rows/month** with zero credit card required.

## Live Apify Store Tools

| Tool | What It Pulls | Free Plan Price | Apify Store |
| :--- | :--- | :--- | :--- |
| **Multi-ATS Jobs Scraper (5 ATS)** | Workday, Greenhouse (US/EU), Ashby, Lever (US/EU), SmartRecruiters in one schema | `$0.75 / 1K` | https://apify.com/clearfeeddata/multi-ats-public-jobs-feed?fpr=dy207t |
| **Workday Jobs & Multi-Location** | Resolves Workday `"N Locations"` into real cities + posted dates & salaries | `$1.00 / 1K` | https://apify.com/clearfeeddata/workday-public-jobs-feed?fpr=dy207t |
| **Greenhouse Jobs & Salaries** | US & EU Greenhouse boards by slug or URL with `first_published` & salary bands | `$0.80 / 1K` | https://apify.com/clearfeeddata/greenhouse-public-jobs-feed?fpr=dy207t |
| **Ashby Startup Jobs & Salaries** | AI & startup boards (OpenAI, Ramp, Notion, etc.) with structured compensation | `$0.80 / 1K` | https://apify.com/clearfeeddata/ashby-public-jobs-feed?fpr=dy207t |
| **Shopify Price & Stock Monitor** | Competitor prices, sales (`discountPct`), collections, SKUs & `CATALOG_DIFF` | `$0.40 / 1K` | https://apify.com/clearfeeddata/shopify-public-catalog-tracker?fpr=dy207t |

## Quickstart 1: Python (`apify-client`)
```bash
pip install apify-client
export APIFY_TOKEN="your_token_here"
python3 examples/python_multi_ats.py
python3 examples/python_shopify_diff.py
```

## Quickstart 2: Claude Desktop, Cursor & AI Agents (MCP)
Drop [`examples/mcp_config.json`](examples/mcp_config.json) into your MCP client config to give Claude or Cursor live access to all 5 ClearFeed Data tools via `mcp.apify.com`.

## Quickstart 3: Ready-to-Import n8n Templates
Import any workflow from [`n8n-templates/`](n8n-templates/) directly into n8n with `@apify/n8n-nodes-apify`:
- [`n8n-templates/multi-ats-competitor-hiring-alerts.json`](n8n-templates/multi-ats-competitor-hiring-alerts.json) — Daily 5-ATS hiring signals → Google Sheets
- [`n8n-templates/shopify-competitor-price-drop-alerts.json`](n8n-templates/shopify-competitor-price-drop-alerts.json) — Daily competitor sale & discount monitor → Google Sheets
- [`n8n-templates/ai-startup-salary-job-digest.json`](n8n-templates/ai-startup-salary-job-digest.json) — Weekly Ashby AI startup disclosed-salary digest → Google Sheets

## License
MIT — ClearFeed Data (`https://apify.com/clearfeeddata?fpr=dy207t`). Independent public-data tools; not affiliated with any listed ATS or e-commerce platform.
