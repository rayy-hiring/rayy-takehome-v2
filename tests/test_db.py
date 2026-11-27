import pytest

from app.db import ORDERS, VersionConflict, update_order_guarded


async def test_seeded_orders_start_at_version_0(db, seed_orders):
    for order_id in seed_orders:
        doc = await db[ORDERS].find_one({"_id": order_id})
        assert doc["version"] == 0


async def test_guarded_update_writes_and_bumps_version(db, seed_orders):
    order_id = next(iter(seed_orders))
    doc = await update_order_guarded(order_id, 0, set_fields={"note": "hello"}, db=db)
    assert doc["version"] == 1
    assert doc["note"] == "hello"
    stored = await db[ORDERS].find_one({"_id": order_id})
    assert stored["version"] == 1 and stored["note"] == "hello"


async def test_guarded_update_can_push(db, seed_orders):
    order_id = next(iter(seed_orders))
    doc = await update_order_guarded(order_id, 0, push_fields={"events": {"kind": "x"}}, db=db)
    assert doc["events"] == [{"kind": "x"}]


async def test_stale_version_is_refused_and_nothing_changes(db, seed_orders):
    order_id = next(iter(seed_orders))
    await update_order_guarded(order_id, 0, set_fields={"note": "first"}, db=db)
    with pytest.raises(VersionConflict):
        await update_order_guarded(order_id, 0, set_fields={"note": "later"}, db=db)
    stored = await db[ORDERS].find_one({"_id": order_id})
    assert stored["note"] == "first" and stored["version"] == 1


async def test_unknown_order_is_a_conflict(db):
    with pytest.raises(VersionConflict):
        await update_order_guarded("ord_does_not_exist", 0, set_fields={"note": "x"}, db=db)


@pytest.mark.parametrize("fields", [{}, {"version": 5}, {"_id": "other"}])
async def test_bad_updates_are_refused(db, seed_orders, fields):
    with pytest.raises(ValueError):
        await update_order_guarded(next(iter(seed_orders)), 0, set_fields=fields, db=db)
