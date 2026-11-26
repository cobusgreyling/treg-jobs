---
name: work-email
description: Find a work email from a name and a company domain through treg, under a hard cost ceiling. Use when you hold a name and a domain. The receipt stores the cost and the match flags, and omits the address.
---

# Work email

Call the routed finder with the inputs you hold. A name plus a domain skips providers that require a LinkedIn URL. The catalog default for `X-Treg-Route-Max-Cost` is $1.00, and a miss walks the next provider up to that dollar. Cap the call. `X-Treg-Route-Waterfall: 0` stops at the first provider.

```bash
treg call treg.people.email.find \
  --method POST \
  --header 'X-Treg-Route-Max-Cost: 0.02' \
  --header 'X-Treg-Route-Waterfall: 0' \
  --header "Idempotency-Key: email-$(date -u +%F)-<domain>" \
  --data '{"domain":"stripe.com","full_name":"Patrick Collison"}'
```

Read `_treg.domain_match`, `_treg.served_by`, and `output.verified`. `domain_match: true` means the mailbox domain matched the domain you sent. `output.verified` is the provider's own flag. This skill does not send `X-Treg-Route-Verify`.

Write the receipt with `call_id`, `charged_micro`, `outcome`, `served_by`, `domain_match`, `provider_verified`, and `address_omitted: true`. The address stays out of the file. A found address is the provider's match. Verify it before anyone sends to it, and keep that second call's charge in the receipt too.

The 2026-11-26 run is in `receipt.json`.
