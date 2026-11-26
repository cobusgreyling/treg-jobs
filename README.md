# treg jobs

A cookbook of jobs an agent runs through [treg.to](https://treg.to). Each folder under `jobs/` is one job: a skill, and a receipt from a real call.

The server, the CLI, and the catalog live in [superdesigndev/treg](https://github.com/superdesigndev/treg). This repo records what a job cost and what a public result looked like.

| Job | What it does |
| --- | --- |
| [weekly-seo](jobs/weekly-seo/SKILL.md) | Monthly search volume for a short keyword list |
| [serp-snapshot](jobs/serp-snapshot/SKILL.md) | Five Google organic results for one query |
| [backlinks](jobs/backlinks/SKILL.md) | One page of backlinks for a domain |
| [competitor-ads](jobs/competitor-ads/SKILL.md) | The Google Ads advertiser for a brand |
| [work-email](jobs/work-email/SKILL.md) | A work email from a name and a domain |

Six calls on 2026-11-26. The rows, the call ids, and the total are in [COSTS.md](COSTS.md).

## Run one

Sign in, then follow the skill. The ceiling on a routed call is a header:

```bash
treg catalog get treg.google.serp.organic
treg call treg.google.serp.organic \
  --method POST \
  --header 'X-Treg-Route-Max-Cost: 0.02' \
  --data '{"q":"treg.to","country":"us","limit":5}'
```

`treg --json call` prints `charged_micro` and `call_id` beside the provider body. Copy those into `receipt.json`. Use a new idempotency key for a new run. The same key returns the stored answer and charges nothing.

## What a receipt keeps

`tool_id`, `call_id`, `charged_micro`, `outcome`, `served_by`, the request, and a short public sample. Volume, titles, URLs, advertiser ids, and rank are public. An email address is not. The work-email receipt stores `domain_match`, the provider's `verified` flag, and `address_omitted: true`.

## Check

```bash
python3 scripts/check_receipts.py
```

The script checks skill frontmatter, receipt fields, the total in `COSTS.md`, and the absence of addresses and tokens. It does not call treg.
