# Costs

Six calls on 2026-11-26, team `cobusgreyling`, against [treg.to](https://treg.to). Each amount is `X-Treg-Cost-Micro`, an integer count of micro-USD.

| Job | Ran at (UTC) | Call | Tool | Outcome | Micro-USD | USD |
| --- | --- | --- | --- | --- | ---: | ---: |
| weekly-seo | 2026-11-26T11:58:27Z | `e0be44977b424674b0489bf85de8d8e0` | `treg.google.keywords.volume` | miss | 1790 | 0.001790 |
| serp-snapshot | 2026-11-26T11:58:31Z | `77eb69b8f8e04969a0e64dd15168b5fd` | `treg.google.serp.organic` | hit | 380 | 0.000380 |
| backlinks | 2026-11-26T11:58:35Z | `bcf9dbaef1fa49c4a5475d236044cfbc` | `treg.web.backlinks.list` | hit | 895 | 0.000895 |
| competitor-ads | 2026-11-26T11:58:38Z | `38a26c61dfc34fa094fcfce1ede12ab6` | `scrapecreators.x.v1-google-adlibrary-advertisers-search` | hit | 1880 | 0.001880 |
| work-email | 2026-11-26T11:58:40Z | `1f02855521264234a6030e3220634a24` | `treg.people.email.find` | hit | 950 | 0.000950 |
| weekly-seo | 2026-11-26T11:59:34Z | `e3e12d740f6848db9cc2a590b903e36f` | `treg.google.keywords.volume` | hit | 1790 | 0.001790 |
| **Total** | | | | | **7685** | **0.007685** |

<!-- total-micro: 7685 -->

`weekly-seo` ran twice. `treg.to` came back with no volume row and was still billed. `openrouter` returned a row on the second call. Both sent `X-Treg-Route-Max-Cost: 0.02`, and DataForSEO at $0.09 was skipped before the request.

A per-call ceiling does not add up across a loop. The running sum above is the loop. `scripts/check_receipts.py` refuses a commit when this table, the README amounts, or [resources/sources.md](resources/sources.md) disagree with the receipts.
