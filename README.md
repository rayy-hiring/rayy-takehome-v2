# RAYY take-home: partner discounts

Thanks for doing this. It is about three hours; if you reach three and a half
hours, stop and write in `NOTES.md` what is left. You have 72 hours from
our email.

Use the AI coding tool you normally use, on your own account, in a fresh
folder holding only this repo. We are hiring people who build with AI the
way a good engineer would: plan first, give the tool the right context, ask
precisely, and check everything it gives you. We read how you worked as
closely as what you shipped.

## What you have

Create your own private repo from our template ("Use this template" on
GitHub). It holds a small FastAPI service with one MongoDB
collection, `orders`, a stub payment-gateway client, seed data, and a test
suite that currently passes. Run it with `docker compose up`, or without
Docker (Python 3.11+) `make test` uses an in-memory Mongo (it does not support
transactions; if you use them, say so in `NOTES.md` and we will run your
tests against a real replica set).

Read `docs/ENGINEERING_RULES.md` before you start. Every engineer here
follows it, and your work is checked against it.

## What to build

1. Customers can apply a partner discount code to an order:
   `POST /orders/{order_id}/apply-discount` with body `{ "code": "..." }`.
   Codes have a percentage, a cap, an expiry, and a funding split between the
   partner and RAYY (for example 70/30). Record what was applied.
2. The payment gateway tells us when a payment succeeds:
   `POST /webhooks/payment`, with a payment id, an order id and the amount
   charged. Mark the order paid and record the payment. The gateway is
   documented in `app/gateway.py`. This is a production payment path: build
   it as if real money depends on it.
3. Tests for both, in the existing suite.
4. A small client, in Flutter or React: pick one, and say in `NOTES.md` which.
   Starters are in `client/flutter/` and `client/web/`, each with one passing
   test (`npm ci && npm test` in `client/web/`, `flutter pub get && flutter
   test` in `client/flutter/`). Given an order (the shape is in the starter):
   - write `formatPaise`, which turns integer paise into rupees with Indian
     digit grouping and exactly two decimals: 199999 is `₹1,999.99`,
     12345678 is `₹1,23,456.78`. It throws on input it cannot format;
   - show the subtotal, the discount code and amount when there is one, and
     the total;
   - a "Pay" button. While a payment is in progress it is disabled. When the
     order is paid it reads "Paid". If the payment fails, show an error
     (React: an element with `role="alert"`; Flutter: text containing
     "Payment failed") and let the customer try again.

   Add tests in the starter's test setup. Keep the starter's file names,
   exports and the contract in its doc comments.

Two things are deliberately not specified. Decide, and say in `NOTES.md`
what you decided and why: how you round when a percentage produces a
fraction of a paisa, and what happens when a second discount code is applied
to an order that already has one.

## How to work (we score this)

- **Plan first.** Commit `PLAN.md` before any code: what you will build, the
  edge cases you expect, your two decisions, and the tests you will write.
  Short is fine. If the plan changes, update it and say why.
- **Tests before code.** Commit failing tests before the code that makes
  them pass.
- **Small commits** with clear messages, on `main`. Please do not squash or
  rewrite history.
- **Keep your AI history (required).** Put your tool's session export in `prompts/`,
  as complete as the tool gives it; steps for each tool are in
  `docs/EXPORTING.md`. Several sessions are fine. You may replace secrets or
  personal details with `[REDACTED]`. If you wrote a part by hand, say which
  in `NOTES.md`; that is accepted.

## NOTES.md (short bullets are fine)

- Partners are settled monthly for their share of discounts, and a partner's
  split can change next month. What do you store per order so this month's
  settlement is correct, and what does the settlement query read?
- Your two decisions.
- Where your AI tool was wrong or weak, if anywhere, and how you noticed
  (point to the place in your session); if nowhere, how you checked.
- How you gave the tool context.
- Anything you would not yet trust in production.
- Roughly how long this took and where the time went.

## Submitting

Within 72 hours of our email, push your last commit, give read access to the
account named in our email and reply with the link. We review `main` as it
is when you reply. Every item is needed:
`PLAN.md`, the code with tests, the client, `NOTES.md` and `prompts/`. If
time is short, do a smaller version of each rather than skipping one. The
minimum client is `formatPaise` and the order summary. Keep the repo private.
Have it running for our 30-minute call: you will make a small change in it
with your own tool.
