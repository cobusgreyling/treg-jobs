---
name: competitor-ads
description: Find the Google Ads advertiser behind a public brand name. Use when you need the advertiser id, region, and an ad-count estimate before opening a creative.
---

# Competitor ads

This job is a direct catalog call. The routed organic and volume tools pick a provider. Advertiser search has one measured cheap route, so the skill names it.

```bash
treg catalog get scrapecreators.x.v1-google-adlibrary-advertisers-search
treg call scrapecreators.x.v1-google-adlibrary-advertisers-search \
  --query 'query=openrouter' \
  --header "Idempotency-Key: ads-$(date -u +%F)-<query>"
```

Run `catalog get` first and read the price. On 2026-11-26 the listed price was $0.00188 per call. If that id is gone, `treg catalog search "google ads transparency"` is the next step. A provider 4xx means the query was rejected. Try the next provider after a 429 or a 5xx.

Copy advertiser name, advertiser id, region, ad-count estimate, and website domain into `public_sample`. Leave `credits_remaining` out. The charge is `X-Treg-Cost-Micro`, in integer micro-USD.

The 2026-11-26 lookup for `openrouter` is in `receipt.json`.
