---
name: weekly-seo
description: Pull monthly Google search volume, CPC, and difficulty for a short keyword list through treg. Use for a weekly SEO check when you have the keywords and a spend ceiling.
---

# Weekly SEO

Call the routed volume tool with the keywords you hold. Set a ceiling. A provider priced above it is skipped and the next one is asked.

```bash
treg call treg.google.keywords.volume \
  --method POST \
  --header 'X-Treg-Route-Max-Cost: 0.02' \
  --header "Idempotency-Key: weekly-seo-$(date -u +%F)-<keyword>" \
  --data '{"keywords":["openrouter"],"country":"us","language":"en"}'
```

Read `charged_micro` from `treg --json call`, plus `_treg.outcome`, `_treg.served_by`, and `_treg.tried`. One keyword is one unit on a per-result price. Keep the list short, run it, then read the charge before the next list.

`language` is best-effort. When `_treg.tried` names it under `ignored_filters`, the row was not filtered by that language.

An empty `rows` array is a miss and can still be billed. Record it. A new idempotency key is a new call.

Write one object per call into `receipt.json`: `ran_at`, `call_id`, `charged_micro`, `outcome`, `served_by`, `request`, and `route`. Copy volume, CPC, difficulty, and competition into `public_sample`. Leave `history_trend` out.

The 2026-11-26 runs are in `receipt.json`. DataForSEO at $0.09 was skipped by the $0.02 ceiling on both calls.
