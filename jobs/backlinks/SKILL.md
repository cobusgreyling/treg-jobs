---
name: backlinks
description: List backlinks pointing at a domain through treg, with a small page size. Use when you need source URLs, nofollow, and rank for one target.
---

# Backlinks

Call the routed backlink list. `limit` is the page size and the price dial on a per-row provider. Start at 5.

```bash
treg call treg.web.backlinks.list \
  --method POST \
  --header 'X-Treg-Route-Max-Cost: 0.02' \
  --header "Idempotency-Key: backlinks-$(date -u +%F)-<target>" \
  --data '{"target":"treg.to","limit":5}'
```

Read `_treg.served_by` and `charged_micro`. Copy `url_from`, `url_to`, `nofollow`, `inlink_rank`, `domain_inlink_rank`, `first_seen`, and `last_visited` into `public_sample`.

The first page can be several URLs on one referring domain. That is the page you paid for. To continue, send `output.next_cursor` back as `cursor` with the same body. A new page is a new charge.

The 2026-11-26 page for `treg.to` is five nofollow URLs on gptdemo.net. That page is the receipt.
