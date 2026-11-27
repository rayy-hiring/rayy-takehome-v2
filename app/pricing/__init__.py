"""Pricing: discounts, totals and how a discount is funded.

Everything that works out an amount for an order lives in this package:
what a discount takes off, the order's new total, and how the discount is
split between the partner and RAYY. Route handlers in ``app/routes/`` only
parse the request, call into a service, and shape the response; they hold
no pricing or split logic (see ``docs/ENGINEERING_RULES.md``).

Percentages go through ``app.money.apply_pct``. Amounts are integer paise.

Nothing is implemented here yet; add modules as you need them.
"""
