# Sources

Primary lines, quoted as published on 26 November 2026, plus the call ids from this repo. Prices on treg move. The receipt is the record of what this run paid.

## Treg

Source: [superdesigndev/treg README](https://github.com/superdesigndev/treg/blob/main/README.md), raw file read on 2026-11-26.

> **OpenRouter, but for agent tools instead of models.** Point an agent at one base URL with one token and it can do the job: a curated catalog of thousands of endpoints across many providers — SEO and backlinks, social and trends, people and company enrichment, ads, scraping, image and video generation — priced per call, from a cent.

> **Ask for the task, not the tool.** You do not need to know which vendor sells backlink data, or to hold an account with them. Search for what you want to do, read the price, call it.

> The tools an agent needs for real work sit behind subscriptions nobody buys for a single run — Semrush $139/mo, Moz $99/mo, Crunchbase $99/mo, Apollo $59/seat — behind signup walls, or behind no public API at all (invite-only, partner-only, app-review-only). treg carries those accounts and bills fractions of a cent per call.

Operating guide: [treg.to/llms.txt](https://treg.to/llms.txt). Install, money, and retries: [treg.to/skill.md](https://treg.to/skill.md).

## This repo

Six calls, team `cobusgreyling`, 2026-11-26. Amounts are `X-Treg-Cost-Micro`.

| Call id | Job | Outcome | Micro-USD |
| --- | --- | --- | ---: |
| `e0be44977b424674b0489bf85de8d8e0` | weekly-seo `treg.to` | miss | 1790 |
| `e3e12d740f6848db9cc2a590b903e36f` | weekly-seo `openrouter` | hit | 1790 |
| `77eb69b8f8e04969a0e64dd15168b5fd` | serp-snapshot | hit | 380 |
| `bcf9dbaef1fa49c4a5475d236044cfbc` | backlinks | hit | 895 |
| `38a26c61dfc34fa094fcfce1ede12ab6` | competitor-ads | hit | 1880 |
| `1f02855521264234a6030e3220634a24` | work-email | hit | 950 |

Total 7685 micro-USD, which is $0.007685. The work-email address is omitted. See [COSTS.md](../COSTS.md).
