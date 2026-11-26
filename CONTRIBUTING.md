# Contributing

Add a job by copying a folder under `jobs/`. The folder name, the skill `name`, and `receipt.job` match.

Run the call yourself. Record `call_id` and `charged_micro` from that response. A receipt without a real call id does not belong here.

Before you commit:

- Drop email addresses, phone numbers, and tokens.
- Drop provider account fields such as `credits_remaining`. The charge is `charged_micro`.
- Keep the public sample short: the fields the next reader needs to see the result.
- Add a row to `COSTS.md` and name the call id once in `resources/sources.md`. Set `<!-- total-micro: N -->` to the sum of every `charged_micro`. Put the same six-decimal amounts in the README calls table.
- Run `python3 scripts/check_receipts.py --self-test`. The check fails when those files disagree with a receipt.

A catalog dump, a provider client, or a second copy of a treg workflow skill belongs in [superdesigndev/treg](https://github.com/superdesigndev/treg).
