"""Pydantic schemas for invoice extraction.

These double as (1) the structured-output schema handed to Claude via
`messages.parse`, and (2) the validated internal representation the VAT engine
and API operate on.
"""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, Field


class Country(str, Enum):
    """ISO-3166 alpha-2 for the EU/EEA countries we handle, plus a catch-all."""

    AT = "AT"
    BE = "BE"
    DE = "DE"
    ES = "ES"
    FR = "FR"
    IT = "IT"
    NL = "NL"
    PL = "PL"
    PT = "PT"
    SE = "SE"
    OTHER = "OTHER"


class LineItem(BaseModel):
    description: str = Field(description="What was sold/charged for")
    quantity: Decimal = Field(default=Decimal(1), description="Units")
    unit_price: Decimal = Field(description="Net price per unit, before VAT")

    @property
    def net_total(self) -> Decimal:
        return (self.quantity * self.unit_price).quantize(Decimal("0.01"))


class Invoice(BaseModel):
    """Structured invoice. This is the schema Claude extracts into."""

    invoice_number: str = Field(description="The supplier's invoice number/ID")
    issue_date: date = Field(description="Date the invoice was issued")

    supplier_name: str = Field(description="Legal name of the issuing party")
    supplier_country: Country = Field(description="Supplier's country of establishment")
    supplier_vat_id: str | None = Field(
        default=None, description="Supplier VAT identification number, if present"
    )

    buyer_name: str = Field(description="Legal name of the recipient")
    buyer_country: Country = Field(description="Buyer's country of establishment")
    buyer_vat_id: str | None = Field(
        default=None, description="Buyer VAT identification number, if present"
    )

    currency: str = Field(default="EUR", description="ISO-4217 currency code")
    line_items: list[LineItem] = Field(description="Itemised charges, net of VAT")

    # The figures as printed on the document, used for cross-checking our math.
    stated_net: Decimal | None = Field(
        default=None, description="Net total as printed on the invoice"
    )
    stated_vat: Decimal | None = Field(
        default=None, description="VAT amount as printed on the invoice"
    )
    stated_gross: Decimal | None = Field(
        default=None, description="Gross/total as printed on the invoice"
    )
