# treg jobs

[![treg.to](https://img.shields.io/badge/treg.to-catalog-111111?style=for-the-badge)](https://treg.to) [![stars](https://img.shields.io/github/stars/cobusgreyling/treg-jobs?style=social)](https://github.com/cobusgreyling/treg-jobs/stargazers) [![license](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

> **Stop renting a seat for one agent run. Call the job. Keep the receipt.**

Six calls on 26 November 2026 cost **$0.007685**. Each one has a call id. The keyword `treg.to` came back empty and was still billed.

```bash
curl -fsSL https://treg.to/install.sh | sh
treg login
treg call treg.google.serp.organic \
  --method POST \
  --header 'X-Treg-Route-Max-Cost: 0.02' \
  --data '{"q":"treg.to","country":"us","limit":5}'
```

The server and the catalog are [superdesigndev/treg](https://github.com/superdesigndev/treg). This repo is the receipt.

## The six calls

| # | Job | What came back | USD |
| --- | --- | --- | ---: |
| 1 | [weekly-seo](jobs/weekly-seo/SKILL.md) | `treg.to` had no volume row. DataForSEO at $0.09 was skipped by a $0.02 ceiling. SE Ranking billed the miss. | 0.001790 |
| 2 | [weekly-seo](jobs/weekly-seo/SKILL.md) | `openrouter`: volume 96,200, CPC $0.15, difficulty 95. | 0.001790 |
| 3 | [serp-snapshot](jobs/serp-snapshot/SKILL.md) | Position 1 for `treg.to` was https://treg.to/. Five results. | 0.000380 |
| 4 | [backlinks](jobs/backlinks/SKILL.md) | Five links, all nofollow, all from gptdemo.net. | 0.000895 |
| 5 | [competitor-ads](jobs/competitor-ads/SKILL.md) | OpenRouter, Inc. About 300 US ads. Domain openrouter.ai. | 0.001880 |
| 6 | [work-email](jobs/work-email/SKILL.md) | Hit. Mailbox domain matched. Provider said verified. The address is not in the repo. | 0.000950 |

Call ids, timestamps, and the 7685 micro-USD total are in [COSTS.md](COSTS.md). A per-call ceiling does not add up across a loop. That total is the loop.

## Jobs

| I want to… | Start here |
| --- | --- |
| Monthly volume for a short keyword list | [weekly-seo](jobs/weekly-seo/SKILL.md) |
| Five Google results for one query | [serp-snapshot](jobs/serp-snapshot/SKILL.md) |
| One page of backlinks for a domain | [backlinks](jobs/backlinks/SKILL.md) |
| The Google Ads advertiser for a brand | [competitor-ads](jobs/competitor-ads/SKILL.md) |
| A work email from a name and a domain | [work-email](jobs/work-email/SKILL.md) |

`treg --json call` prints `charged_micro` and `call_id` next to the provider body. Copy those into `receipt.json`. A new idempotency key is a new call. The same key returns the stored answer and charges nothing.

```bash
python3 scripts/check_receipts.py
```

The check reads the files. It does not call treg.

## Quoted references

> **OpenRouter, but for agent tools instead of models.**
>
> — Treg README, [superdesigndev/treg](https://github.com/superdesigndev/treg/blob/main/README.md)

> **Ask for the task, not the tool.** You do not need to know which vendor sells backlink data, or to hold an account with them. Search for what you want to do, read the price, call it.
>
> — Treg README

> The tools an agent needs for real work sit behind subscriptions nobody buys for a single run — Semrush $139/mo, Moz $99/mo, Crunchbase $99/mo, Apollo $59/seat — behind signup walls, or behind no public API at all (invite-only, partner-only, app-review-only). treg carries those accounts and bills fractions of a cent per call.
>
> — Treg README, “Why it exists”

> Six calls on 2026-11-26 cost 7685 micro-USD. Call `e0be44977b424674b0489bf85de8d8e0` is the miss that was still billed.
>
> — This repo, [COSTS.md](COSTS.md)

Full quotations and the call-id list: [resources/sources.md](resources/sources.md).

## License

Apache 2.0
