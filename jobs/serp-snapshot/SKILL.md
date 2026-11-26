---
name: serp-snapshot
description: Take a five-result Google organic snapshot for one keyword through treg. Use when you need the current top results, titles, and URLs for a query.
---

# SERP snapshot

Call the routed organic tool. `limit` is the depth and the price dial. Five results is enough for a snapshot.

```bash
treg call treg.google.serp.organic \
  --method POST \
  --header 'X-Treg-Route-Max-Cost: 0.02' \
  --header "Idempotency-Key: serp-$(date -u +%F)-<query>" \
  --data '{"q":"treg.to","country":"us","language":"en","limit":5}'
```

Read `_treg.served_by` and `charged_micro`. Copy position, title, url, and domain into `public_sample`. Leave snippets out of the receipt; they are long and the URL is the record.

A 200 with `results: []` is a miss and can still be billed. Record the call id before you ask again.

The 2026-11-26 snapshot for `treg.to` is in `receipt.json`.
