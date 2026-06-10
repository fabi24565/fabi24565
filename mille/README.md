# Mille — AI invoice & VAT processing for European SMBs

> **Mille** (Italian/French for *thousand* — and a nod to `m€`). We turn the
> messy, manual chore of processing supplier invoices into a 5-second,
> AI-powered step: drop in a PDF or photo, get clean structured data, correct
> EU VAT treatment, and a booking-ready record.

This repo is a working **MVP**, not a slide deck. It contains:

- A FastAPI service that extracts invoice fields with Claude (`app/`)
- Real European VAT logic — rates, reverse-charge, intra-community supply (`app/vat.py`)
- A minimal upload UI (`static/index.html`)
- A financial model you can run (`finance/model.py`)
- The business plan and the strategy it descends from (`BUSINESS_PLAN.md`,
  `../TRILLION_DOLLAR_STRATEGY.md`)

## Why this business

From the strategy doc's value equation — **reach × revenue/customer × margin ×
moat × growth** — invoice processing for EU SMBs scores well on every lever:

| Lever | Mille |
|---|---|
| Reach | ~24M SMBs in the EU, all legally required to process & archive invoices |
| Revenue/customer | Recurring SaaS, €29–€199/mo by volume |
| Margin | Software + per-invoice LLM cost; ~85%+ gross at scale |
| Moat | Accounting-system integrations + accumulated correction data |
| Growth | E-invoicing mandates (ViDA, country rollouts) force digitization *now* |

## Quick start

```bash
cd mille
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Runs with a deterministic mock extractor if no API key is set —
# so it works out of the box. Set a key to use the real Claude pipeline.
export ANTHROPIC_API_KEY=sk-ant-...   # optional

uvicorn app.main:app --reload
# open http://127.0.0.1:8000
```

Run the financial model:

```bash
python finance/model.py
```

Run the tests:

```bash
pip install pytest
pytest
```

## Architecture

```
PDF/image ──▶ /api/extract ──▶ extractor.py ──┬─▶ Claude (messages.parse, Pydantic schema)
                                              └─▶ MockExtractor (no key / offline / tests)
                                   │
                                   ▼
                            Invoice (validated) ──▶ vat.py (EU VAT treatment) ──▶ JSON result
```

The LLM is the *application layer* riding the AI wave; the VAT engine and
integrations are the *moat*. See `BUSINESS_PLAN.md` for the full plan.

---

*MVP for demonstration. Not tax advice — VAT logic is illustrative and must be
validated against current law and a qualified advisor before production use.*
