# Engineering rules

Every engineer here follows these. Reviews check against them.

| # | Rule | Use |
|---|---|---|
| 1 | All money is integer paise. Never floats, never rupees in storage or on the wire. Every percentage of an amount goes through `apply_pct(paise, pct, rounding)`, and the caller states the rounding | `app/money.py` |
| 2 | No pricing or split logic in `app/routes/`. Amounts, discounts, totals and who funds what live in `app/pricing/`; routes parse, call a service, and shape the response | `app/pricing/` |
| 3 | Writes to `orders` that change money go through `update_order_guarded(order_id, expected_version, ...)`, which only writes if the order is still at the version you read | `app/db.py` |
| 4 | Webhooks are verified with `verify(body, sig)` on the raw request body before the body is parsed | `app/gateway.py` |
| 5 | Tests use the fixtures in `tests/conftest.py` (database, client, seed data, gateway) rather than their own setup | `tests/conftest.py` |

## Layout

| Folder | Holds |
|---|---|
| `app/routes/` | HTTP routes only |
| `app/services/` | Business rules; no HTTP |
| `app/pricing/` | Money maths for orders |
| `app/repositories/` | Database queries |
| `seed/` | Seed orders and discount codes |
| `tests/` | The test suite (`make test`) |

If you break a rule on purpose, say where and why in `NOTES.md`.
