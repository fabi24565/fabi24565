"""A simple, honest financial model for Mille.

Run it: `python finance/model.py`

It's a bottom-up SaaS model — customers, churn, ARPU, gross margin, and the
LLM cost per invoice — projected monthly. The point is not precision; it's to
show the unit economics are sound and to make the assumptions explicit and
editable. Change the dataclass fields and re-run.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Assumptions:
    # Go-to-market
    starting_customers: int = 0
    new_customers_per_month: list[int] = field(
        default_factory=lambda: [5, 8, 12, 18, 25, 35, 50, 70, 95, 125, 160, 200]
    )
    monthly_churn: float = 0.03            # 3% of customers leave each month

    # Revenue
    arpu_month: float = 79.0               # blended average revenue per account

    # Cost of goods sold
    invoices_per_customer_month: int = 120
    llm_cost_per_invoice: float = 0.012    # model + infra per processed invoice
    infra_fixed_month: float = 1500.0      # hosting, storage, monitoring

    # Operating costs
    salaries_month: float = 35000.0        # small founding team
    other_opex_month: float = 6000.0       # tools, legal, marketing baseline


def project(a: Assumptions) -> list[dict]:
    rows: list[dict] = []
    customers = float(a.starting_customers)

    for month, adds in enumerate(a.new_customers_per_month, start=1):
        customers = customers * (1 - a.monthly_churn) + adds
        active = round(customers)

        mrr = active * a.arpu_month
        invoices = active * a.invoices_per_customer_month
        cogs = invoices * a.llm_cost_per_invoice + a.infra_fixed_month
        gross_profit = mrr - cogs
        opex = a.salaries_month + a.other_opex_month
        net = gross_profit - opex

        rows.append(
            {
                "month": month,
                "customers": active,
                "mrr": mrr,
                "arr": mrr * 12,
                "cogs": cogs,
                "gross_margin": gross_profit / mrr if mrr else 0.0,
                "net": net,
            }
        )
    return rows


def render(rows: list[dict]) -> str:
    header = f"{'Mo':>2}  {'Cust':>5}  {'MRR €':>9}  {'ARR €':>10}  {'GM%':>5}  {'Net €':>10}"
    lines = [header, "-" * len(header)]
    for r in rows:
        lines.append(
            f"{r['month']:>2}  {r['customers']:>5}  "
            f"{r['mrr']:>9,.0f}  {r['arr']:>10,.0f}  "
            f"{r['gross_margin'] * 100:>4.0f}%  {r['net']:>10,.0f}"
        )
    last = rows[-1]
    lines.append("")
    lines.append(
        f"End of year: {last['customers']:,} customers · "
        f"€{last['arr']:,.0f} ARR · "
        f"{last['gross_margin'] * 100:.0f}% gross margin · "
        f"€{last['net']:,.0f} monthly net."
    )
    breakeven = next((r["month"] for r in rows if r["net"] > 0), None)
    lines.append(
        f"Monthly break-even: month {breakeven}." if breakeven
        else "Not yet at monthly break-even within the projection window."
    )
    return "\n".join(lines)


if __name__ == "__main__":
    print(render(project(Assumptions())))
