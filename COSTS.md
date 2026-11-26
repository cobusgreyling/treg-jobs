# Costs

Six calls on 2026-11-26, team `cobusgreyling`, against [treg.to](https://treg.to). Amounts are `X-Treg-Cost-Micro` (integer micro-USD). The charge is the header, in micro-USD.

| Job | Ran at (UTC) | Tool | Outcome | Micro-USD | USD |
| --- | --- | --- | --- | ---: | ---: |
| weekly-seo | 2026-11-26T11:58:27Z | `treg.google.keywords.volume` | miss | 1790 | 0.001790 |
| serp-snapshot | 2026-11-26T11:58:31Z | `treg.google.serp.organic` | hit | 380 | 0.000380 |
| backlinks | 2026-11-26T11:58:35Z | `treg.web.backlinks.list` | hit | 895 | 0.000895 |
| competitor-ads | 2026-11-26T11:58:38Z | `scrapecreators.x.v1-google-adlibrary-advertisers-search` | hit | 1880 | 0.001880 |
| work-email | 2026-11-26T11:58:40Z | `treg.people.email.find` | hit | 950 | 0.000950 |
| weekly-seo | 2026-11-26T11:59:34Z | `treg.google.keywords.volume` | hit | 1790 | 0.001790 |
| **Total** | | | | **7685** | **0.007685** |

<!-- total-micro: 7685 -->

`weekly-seo` ran twice. `treg.to` came back with no volume row and was still billed. `openrouter` returned a row on the second call. Both sent `X-Treg-Route-Max-Cost: 0.02`, and DataForSEO at $0.09 was skipped before the request.

Per-call ceilings do not add up across a loop. The running sum above is the loop.
