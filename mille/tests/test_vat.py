from datetime import date
from decimal import Decimal

from app.models import Country, Invoice, LineItem
from app.vat import assess


def _invoice(supplier, buyer, *, supplier_vat="X", buyer_vat="Y", net="100.00"):
    return Invoice(
        invoice_number="1",
        issue_date=date(2026, 1, 1),
        supplier_name="S",
        supplier_country=supplier,
        supplier_vat_id=supplier_vat,
        buyer_name="B",
        buyer_country=buyer,
        buyer_vat_id=buyer_vat,
        line_items=[LineItem(description="x", quantity=Decimal(1), unit_price=Decimal(net))],
    )


def test_domestic_applies_local_rate():
    a = assess(_invoice(Country.DE, Country.DE))
    assert a.treatment == "domestic"
    assert a.rate == Decimal("0.19")
    assert a.vat == Decimal("19.00")
    assert a.gross == Decimal("119.00")
    assert not a.reverse_charge


def test_intra_community_b2b_is_reverse_charge():
    a = assess(_invoice(Country.IT, Country.DE))
    assert a.treatment == "reverse_charge"
    assert a.rate == Decimal("0")
    assert a.vat == Decimal("0.00")
    assert a.gross == Decimal("100.00")
    assert a.reverse_charge


def test_cross_border_without_buyer_vat_is_domestic():
    # No buyer VAT ID → cannot apply reverse charge → supplier's domestic VAT.
    a = assess(_invoice(Country.IT, Country.DE, buyer_vat=None))
    assert a.treatment == "domestic"
    assert a.rate == Decimal("0.22")


def test_non_eu_supplier_is_out_of_scope():
    a = assess(_invoice(Country.OTHER, Country.DE))
    assert a.treatment == "out_of_scope"
    assert a.vat == Decimal("0.00")


def test_reconciliation_flag():
    inv = _invoice(Country.DE, Country.DE)
    inv.stated_gross = Decimal("119.00")
    assert assess(inv).reconciles

    inv.stated_gross = Decimal("130.00")
    assert not assess(inv).reconciles
