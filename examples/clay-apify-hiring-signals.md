# Pull Live Workday, Greenhouse, Ashby, Lever & SmartRecruiters Hiring Signals into Clay (via Apify)

Use Clay's native **"Run Apify Actor"** enrichment column with **[ClearFeed Data's Multi-ATS Jobs Scraper](https://apify.com/clearfeeddata/multi-ats-public-jobs-feed?fpr=dy207t)** to enrich target account lists with live hiring spikes, department growth, and disclosed salaries — **no residential proxies, `$0` start fee, and `$0.75 / 1,000` jobs** (`$5/mo` Apify Free Plan covers ~6,666 jobs).

## Why Native Apify Beats DIY HTTP Columns in Clay
- **Workday breaks simple HTTP columns:** Workday CXS requires `POST` pagination (`limit=20`) and a secondary detail fetch whenever `locationsText` returns `"4 Locations"`.
- **5 ATS platforms, 1 schema:** Paste a column of mixed career URLs (`myworkdayjobs.com`, `boards.greenhouse.io`, `jobs.ashbyhq.com`, `jobs.lever.co`, `careers.smartrecruiters.com`) and get identical output keys (`title`, `department`, `locationText`, `remoteType`, `salaryMin`, `salaryMax`, `postedAt`, `applyUrl`).
- **True recency & budget guardrails:** Set `postedWithinHours: 168` and `maxItems: 25` so you only pay for fresh roles posted in the last 7 days.

## Copy-Paste Clay "Run Apify Actor" Input JSON

1. In your Clay table, click **Add Enrichment -> Apify -> Run Apify Actor**.
2. Connect your Apify API token ([free `$5/mo` Apify account](https://apify.com/clearfeeddata?fpr=dy207t)).
3. Select Actor: **`clearfeeddata/multi-ats-public-jobs-feed`**.
4. Paste this JSON into **Input Data** (replace `{{Career Site URL}}` with your Clay column):

```json
{
  "targets": [
    "{{Career Site URL}}"
  ],
  "departmentFilter": "",
  "postedWithinHours": 168,
  "onlyWithSalary": false,
  "maxItemsPerTarget": 15,
  "maxItems": 25
}
```

### Example: GTM & Sales Expansion Signal
To flag accounts actively hiring Sales / Account Executives in the last 7 days:

```json
{
  "targets": [
    "{{Career Site URL}}"
  ],
  "searchKeyword": "Account Executive",
  "postedWithinHours": 168,
  "maxItemsPerTarget": 10,
  "maxItems": 10
}
```

## Sample Output Row Mapped Back into Clay Columns
```json
{
  "source": "ashby",
  "companySlug": "ramp",
  "title": "Paid Growth Lead, International",
  "department": "Marketing",
  "locationText": "London, UK",
  "remoteType": "On-site",
  "employmentType": "Full-time",
  "salaryMin": 92000,
  "salaryMax": 126000,
  "salaryCurrency": "GBP",
  "salaryInterval": "year",
  "applyUrl": "https://jobs.ashbyhq.com/ramp/a6f959cb-1076-40d5-bfd1-7293cc77826b/application"
}
```

## Links
- **[SmartRecruiters, Lever, Workday, Greenhouse, Ashby Jobs Scraper](https://apify.com/clearfeeddata/multi-ats-public-jobs-feed?fpr=dy207t)**
- **[Workday Jobs & Careers Scraper — Salaries & Real Cities](https://apify.com/clearfeeddata/workday-public-jobs-feed?fpr=dy207t)**
- **[ClearFeed Data GitHub Starter Repo](https://github.com/clearfeeddata/apify-public-data-starters)**
