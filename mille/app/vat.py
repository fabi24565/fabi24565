"""European VAT treatment.

Illustrative but grounded: standard rates per member state, and the three
treatments that cover the overwhelming majority of SMB supplier invoices:

  1. Domestic        — supplier and buyer in the same country → local VAT rate.
  2. Reverse charge  — cross-border B2B within the EU (both have VAT IDs) →
                       0% charged by supplier; buyer self-accounts. (Art. 196.)
  3. Out of scope    — supplier outside the EU → no EU VAT on the invoice.

Real production logic must also handle reduced rates per line, OSS/IOSS,
distance selling thresholds, and validate VAT IDs against VIES. This module is
deliberately the simplest thing that is *correct for the common case*.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

from .models import Country, Invoice

# Standard VAT rates by member state (illustrative; verify against current law).
STANDARD_RATES: dict[Country, Decimal] = {
    Country.AT: Decimal("0.20"),
    Country.BE: Decimal("0.21"),
    Country.DE: Decimal("0.19"),
    Country.ES: Decimal("0.21"),
    Country.FR: Decimal("0.20"),
    Country.IT: Decimal("0.22"),
    Country.NL: Decimal("0.21"),
    Country.PL: Decimal("0.23"),
    Country.PT: Decimal("0.23"),
    Country.SE: Decimal("0.25"),
}

_EU = set(STANDARD_RATES)


def _money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


@dataclass
class VatAssessment:
    treatment: str          # "domestic" | "reverse_charge" | "out_of_scope"
    rate: Decimal           # VAT rate applied by the supplier (0 for the latter two)
    net: Decimal
    vat: Decimal
    gross: Decimal
    reverse_charge: bool     # buyer must self-account
    note: str
    reconciles: bool         # does our math match the printed totals?


def assess(invoice: Invoice) -> VatAssessment:
    """Determine the VAT treatment and compute net/VAT/gross from line items."""
    net = _money(sum((li.net_total for li in invoice.line_items), Decimal(0)))

    supplier_in_eu = invoice.supplier_country in _EU
    buyer_in_eu = invoice.buyer_country in _EU
    cross_border = invoice.supplier_country != invoice.buyer_country
    both_have_vat_id = bool(invoice.supplier_vat_id and invoice.buyer_vat_id)

    if not supplier_in_eu:
        treatment, rate, reverse, note = (
            "out_of_scope",
            Decimal(0),
            False,
            "Supplier outside the EU — no EU VAT charged on this invoice.",
        )
    elif cross_border and buyer_in_eu and both_have_vat_id:
        treatment, rate, reverse, note = (
            "reverse_charge",
            Decimal(0),
            True,
            "Intra-community B2B supply — reverse charge (Art. 196). "
            "Buyer self-accounts for VAT at its local rate.",
        )
    else:
        rate = STANDARD_RATES[invoice.supplier_country]
        treatment, reverse, note = (
            "domestic",
            False,
            f"Domestic supply in {invoice.supplier_country.value} at "
            f"{rate * 100:.0f}% standard rate.",
        )

    vat = _money(net * rate)
    gross = _money(net + vat)

    reconciles = True
    if invoice.stated_gross is not None:
        reconciles = abs(_money(invoice.stated_gross) - gross) <= Decimal("0.02")

    return VatAssessment(
        treatment=treatment,
        rate=rate,
        net=net,
        vat=vat,
        gross=gross,
        reverse_charge=reverse,
        note=note,
        reconciles=reconciles,
    )
