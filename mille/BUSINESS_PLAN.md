# Mille — Business Plan

> One-line thesis: **Every European SMB must process and archive supplier
> invoices, the rules are getting more complex and more mandatory, and AI now
> makes 5-second automated processing both possible and cheap. Mille captures
> that with a recurring-revenue SaaS.**

This plan is the concrete instance of the framework in
[`../TRILLION_DOLLAR_STRATEGY.md`](../TRILLION_DOLLAR_STRATEGY.md). It is not a
promise of a trillion dollars — it's a real, fundable business that maxes out
several of the value levers and rides a structural wave.

---

## 1. The problem

A typical European SMB receives dozens to thousands of supplier invoices a
month. For each one, someone today:

1. Opens a PDF or photo, reads off the numbers by hand.
2. Decides the VAT treatment — domestic rate? reverse charge? out of scope? —
   which depends on both parties' countries and VAT IDs.
3. Types it into their accounting system and files it for the legally required
   retention period (often 7–10 years).

It's slow, error-prone, and the VAT rules are exactly the kind of thing humans
get wrong and tax authorities penalize.

## 2. Why now

- **AI made it tractable.** Reliable extraction from arbitrary invoice layouts
  used to need brittle templates. Modern multimodal models read any invoice —
  PDF or phone photo — and return structured data with high accuracy.
- **Regulation forces digitization.** The EU's **VAT in the Digital Age (ViDA)**
  reforms and national e-invoicing mandates (Italy already, France, Germany,
  Poland, Spain rolling out) require structured, digital invoice handling.
  Compliance is becoming non-optional — a powerful tailwind.

## 3. Product

The MVP in this repo already demonstrates the core loop:

- **Extract** — upload PDF/image → Claude returns a validated `Invoice`
  (`app/extractor.py`, `app/models.py`).
- **Assess VAT** — determine domestic / reverse-charge / out-of-scope treatment
  and compute net/VAT/gross, cross-checked against printed totals
  (`app/vat.py`).
- **Surface** — a clean result UI (`static/index.html`).

Roadmap to a sellable product: accounting-system integrations (DATEV, Lexware,
Sage, Xero), VIES VAT-ID validation, reduced-rate handling, batch/email ingest,
approval workflows, and audit-ready archival.

## 4. Business model

Recurring SaaS, priced by invoice volume:

| Plan | €/month | Invoices/mo | Target |
|---|---|---|---|
| Starter | 29 | up to 50 | freelancers, micro-businesses |
| Growth | 79 | up to 250 | small companies |
| Pro | 199 | up to 1,000 | busier SMBs, bookkeepers |

Blended ARPU assumed at **€79/mo**. Per-invoice LLM+infra cost is on the order
of **~€0.01**, so gross margin climbs toward **85%+** at scale — the software
economics the strategy doc calls for.

## 5. Unit economics & projection

Run [`finance/model.py`](finance/model.py) for the live numbers. It's a
bottom-up monthly model (customer adds, 3% churn, ARPU, COGS including
per-invoice LLM cost, team + opex) with every assumption editable in one
dataclass. The model shows healthy gross margins from early on and a clear path
to monthly break-even as the customer base compounds.

## 6. Moat

Per the strategy doc, build the moat *before* competitors arrive:

1. **Integrations** — once Mille is wired into a customer's accounting stack,
   switching cost is high.
2. **Correction data** — every human correction of an extraction trains a
   feedback loop that makes Mille more accurate than a generic model call.
3. **Compliance trust** — being the tool that *gets VAT right* across
   jurisdictions is a brand and a barrier.

## 7. Go-to-market

Start narrow: one country (Germany) and one integration (DATEV/Lexware), where
the e-invoicing mandate creates urgency. Win bookkeepers and tax advisors as a
channel — they each bring many SMB clients. Expand country-by-country, since
each new VAT jurisdiction is incremental work, not a rebuild.

## 8. Risks (honest)

- **Model accuracy on edge-case layouts** — mitigated by the correction loop
  and human-in-the-loop review for low-confidence extractions.
- **Incumbents** (accounting suites adding AI) — mitigated by being faster,
  cross-platform, and VAT-correct across borders where suites are weak.
- **Regulatory complexity** — real, but it's also the moat; treat correctness as
  the core product, validated with tax professionals.

## 9. What's built vs. next

**Built (this repo):** extraction pipeline with Claude structured outputs +
offline fallback, EU VAT engine with reconciliation, upload UI, financial
model, tests.

**Next:** one real accounting integration, VIES validation, confidence scoring
+ review queue, and the first 10 paying design-partner customers.

---

*Illustrative business plan and MVP. VAT logic must be validated against current
law and a qualified advisor before any production use. Not financial advice.*
