import hashlib
import hmac
import json

import pytest

from app.gateway import SIGNATURE_HEADER, StubGateway, verify
from app.repositories import discount_codes


def test_webhook_is_signed_and_delivered_twice():
    gateway = StubGateway(webhook_secret="whsec_test")
    payment = gateway.create_payment("ord_x", 12345)
    deliveries = gateway.deliveries(payment)
    assert len(deliveries) == 2
    headers, body = deliveries[0]
    expected = hmac.new(b"whsec_test", body, hashlib.sha256).hexdigest()
    assert headers[SIGNATURE_HEADER] == expected
    assert json.loads(body) == {
        "event": "payment.succeeded",
        "payment_id": payment["payment_id"],
        "order_id": "ord_x",
        "amount_paise": 12345,
    }
    assert deliveries[0][1] == deliveries[1][1]


def test_gateway_refuses_non_integer_amount():
    with pytest.raises(TypeError):
        StubGateway().create_payment("ord_x", 123.45)


def test_discount_codes_load():
    codes = discount_codes.all_codes()
    assert codes
    for code in codes:
        assert code.partner_share_bps + code.rayy_share_bps == 10000
    assert discount_codes.get_by_code("NOT_A_CODE") is None


def test_verify_accepts_the_gateways_signature(gateway):
    payment = gateway.create_payment("ord_x", 500)
    headers, body = gateway.deliveries(payment)[0]
    assert verify(body, headers[SIGNATURE_HEADER])


def test_verify_refuses_a_wrong_or_missing_signature(gateway):
    body = gateway.webhook_body(gateway.create_payment("ord_x", 500))
    good = gateway.sign(body)
    assert not verify(body, None)
    assert not verify(body, "")
    assert not verify(body, "0" * len(good))
    assert not verify(body + b" ", good)
    assert not verify(body, StubGateway(webhook_secret="other").sign(body))


def test_verify_uses_constant_time_compare(monkeypatch, gateway):
    calls = []
    real = hmac.compare_digest
    monkeypatch.setattr(hmac, "compare_digest", lambda a, b: calls.append(1) or real(a, b))
    body = gateway.webhook_body(gateway.create_payment("ord_x", 500))
    assert verify(body, gateway.sign(body))
    assert calls
