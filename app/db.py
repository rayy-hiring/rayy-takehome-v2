"""MongoDB access.

The client is created lazily on first use so that tests can set the
environment before anything connects. Collections are reached through
``get_db()``; repositories own the queries.

Every order carries an integer ``version``. Writes that change money on an
order go through ``update_order_guarded`` (see
``docs/ENGINEERING_RULES.md``).
"""

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from app.config import settings

ORDERS = "orders"

_client = None


def get_client():
    global _client
    if _client is None:
        if settings.mongo_url.startswith("mongomock://"):
            from mongomock_motor import AsyncMongoMockClient

            _client = AsyncMongoMockClient()
        else:
            _client = AsyncIOMotorClient(settings.mongo_url, tz_aware=True)
    return _client


def get_db() -> AsyncIOMotorDatabase:
    return get_client()[settings.mongo_db]


class VersionConflict(Exception):
    """The order was not at ``expected_version``, or does not exist."""

    def __init__(self, order_id: str, expected_version: int):
        super().__init__(f"order {order_id!r} is not at version {expected_version}")
        self.order_id = order_id
        self.expected_version = expected_version


async def update_order_guarded(
    order_id: str,
    expected_version: int,
    set_fields: dict | None = None,
    push_fields: dict | None = None,
    db: AsyncIOMotorDatabase | None = None,
) -> dict:
    """Apply one write to an order only if it is still at ``expected_version``.

    The filter and the update are a single Mongo operation, so the check and
    the write cannot be split by another writer. On success ``version`` goes
    up by one and the updated document is returned (``_id`` as stored).

    ``set_fields`` go to ``$set`` and ``push_fields`` to ``$push``; at least
    one is needed, and neither may touch ``_id`` or ``version``.

    Raises ``VersionConflict`` when no order with that id is at that version,
    so the caller can re-read the order and decide what to do.
    """
    set_fields = dict(set_fields or {})
    push_fields = dict(push_fields or {})
    if not set_fields and not push_fields:
        raise ValueError("nothing to update")
    for field in (*set_fields, *push_fields):
        if field in ("_id", "version") or field.startswith(("_id.", "version.")):
            raise ValueError(f"{field!r} cannot be updated here")

    update: dict = {"$inc": {"version": 1}}
    if set_fields:
        update["$set"] = set_fields
    if push_fields:
        update["$push"] = push_fields

    from pymongo import ReturnDocument

    database = db if db is not None else get_db()
    doc = await database[ORDERS].find_one_and_update(
        {"_id": order_id, "version": expected_version},
        update,
        return_document=ReturnDocument.AFTER,
    )
    if doc is None:
        raise VersionConflict(order_id, expected_version)
    return doc
