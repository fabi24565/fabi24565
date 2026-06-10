"""Invoice extraction.

Two backends behind one interface:

  * ClaudeExtractor — sends the document to Claude and uses structured outputs
    (`messages.parse` with our Pydantic `Invoice` schema) to get back validated,
    typed data. This is the real product path.

  * MockExtractor — a deterministic stand-in used when no ANTHROPIC_API_KEY is
    set, or in tests/offline. Keeps the whole app runnable out of the box.

`get_extractor()` picks the right one automatically.
"""

from __future__ import annotations

import base64
import os
from datetime import date
from decimal import Decimal
from typing import Protocol

from .models import Country, Invoice, LineItem

MODEL = "claude-opus-4-8"

_SYSTEM = (
    "You extract structured data from supplier invoices for European SMBs. "
    "Read the document and return every field accurately. Use the exact "
    "supplier and buyer countries and VAT identification numbers as printed. "
    "Line item prices are NET (before VAT). If a value is absent, omit it "
    "rather than guessing."
)


class Extractor(Protocol):
    def extract(self, *, data: bytes, media_type: str) -> Invoice: ...


class ClaudeExtractor:
    """Real extraction via the Anthropic API using structured outputs."""

    def __init__(self, api_key: str, model: str = MODEL) -> None:
        import anthropic  # imported lazily so the app loads without the dep

        self._client = anthropic.Anthropic(api_key=api_key)
        self._model = model

    def extract(self, *, data: bytes, media_type: str) -> Invoice:
        b64 = base64.standard_b64encode(data).decode("utf-8")

        if media_type == "application/pdf":
            source_block = {
                "type": "document",
                "source": {"type": "base64", "media_type": media_type, "data": b64},
            }
        else:  # image/png, image/jpeg, ...
            source_block = {
                "type": "image",
                "source": {"type": "base64", "media_type": media_type, "data": b64},
            }

        # Structured outputs: response is validated against the Invoice schema.
        # Adaptive thinking lets the model reason about ambiguous layouts.
        response = self._client.messages.parse(
            model=self._model,
            max_tokens=4096,
            system=_SYSTEM,
            thinking={"type": "adaptive"},
            messages=[
                {
                    "role": "user",
                    "content": [
                        source_block,
                        {"type": "text", "text": "Extract this invoice."},
                    ],
                }
            ],
            output_format=Invoice,
        )

        invoice = response.parsed_output
        if invoice is None:
            raise ValueError("Extraction failed to produce a valid invoice.")
        return invoice


class MockExtractor:
    """Deterministic sample invoice. Lets the app run with no API key."""

    def extract(self, *, data: bytes, media_type: str) -> Invoice:
        return Invoice(
            invoice_number="2026-0042",
            issue_date=date(2026, 6, 1),
            supplier_name="Bottega Verde S.r.l.",
            supplier_country=Country.IT,
            supplier_vat_id="IT01234567890",
            buyer_name="Scheuer Handels GmbH",
            buyer_country=Country.DE,
            buyer_vat_id="DE123456789",
            currency="EUR",
            line_items=[
                LineItem(
                    description="Olive oil, 5L tin",
                    quantity=Decimal(20),
                    unit_price=Decimal("32.50"),
                ),
                LineItem(
                    description="Shipping",
                    quantity=Decimal(1),
                    unit_price=Decimal("45.00"),
                ),
            ],
            stated_net=Decimal("695.00"),
            stated_vat=Decimal("0.00"),
            stated_gross=Decimal("695.00"),
        )


def get_extractor() -> Extractor:
    """Return the Claude extractor if a key is configured, else the mock."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if api_key:
        try:
            return ClaudeExtractor(api_key)
        except ImportError:
            # anthropic not installed — degrade gracefully to the mock.
            return MockExtractor()
    return MockExtractor()
