"""Shared test fixtures. Use these rather than your own setup.

| Fixture | Gives |
|---|---|
| ``db`` | The test database, emptied and re-seeded for each test |
| ``client`` | An ``httpx.AsyncClient`` on the app (uses ``db``) |
| ``seed_orders`` | Seed orders from ``seed/orders.json``, keyed by order id |
| ``seed_codes`` | Discount codes from ``seed/discount_codes.json``, keyed by code |
| ``gateway`` | A ``StubGateway`` signing with the test webhook secret |
"""

import json
import os
from pathlib import Path

# Default to the in-memory Mongo; set MONGO_URL to run against a real one.
os.environ.setdefault("MONGO_URL", "mongomock://localhost")
os.environ.setdefault("MONGO_DB", "rayy_exercise_test")
os.environ.setdefault("GATEWAY_WEBHOOK_SECRET", "whsec_test")

import pytest  # noqa: E402
from httpx import ASGITransport, AsyncClient  # noqa: E402

from app.db import get_db  # noqa: E402
from app.gateway import StubGateway  # noqa: E402
from app.main import app  # noqa: E402
from app.seed import seed  # noqa: E402

SEED_DIR = Path(__file__).resolve().parents[1] / "seed"


@pytest.fixture
async def db():
    database = get_db()
    for name in await database.list_collection_names():
        await database[name].delete_many({})
    await seed(database)
    yield database


@pytest.fixture
async def client(db):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c


@pytest.fixture
def seed_orders() -> dict[str, dict]:
    raw = json.loads((SEED_DIR / "orders.json").read_text())
    return {o["order_id"]: o for o in raw["orders"]}


@pytest.fixture
def seed_codes() -> dict[str, dict]:
    raw = json.loads((SEED_DIR / "discount_codes.json").read_text())
    return {c["code"]: c for c in raw["codes"]}


@pytest.fixture
def gateway() -> StubGateway:
    return StubGateway(webhook_secret=os.environ["GATEWAY_WEBHOOK_SECRET"])
