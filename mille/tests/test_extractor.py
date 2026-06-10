import os
from decimal import Decimal

from app.extractor import MockExtractor, get_extractor
from app.vat import assess


def test_mock_extractor_returns_valid_invoice():
    inv = MockExtractor().extract(data=b"ignored", media_type="application/pdf")
    assert inv.invoice_number
    assert inv.line_items
    # The mock is an Italy→Germany B2B supply: should be reverse charge.
    a = assess(inv)
    assert a.treatment == "reverse_charge"
    assert a.net == Decimal("695.00")


def test_get_extractor_falls_back_to_mock_without_key(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    assert isinstance(get_extractor(), MockExtractor)
