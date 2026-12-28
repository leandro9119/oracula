# 01 · Pricing and willingness to pay

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — Which monthly price deserves a checkout test?

## Research plan

**Working hypothesis** — At BRL 19.90, people will discuss whether Finnest saves time. At BRL 49.90, they will ask for evidence of recurring monetary value.

**Evidence against it** — Objections stay focused on account access at every price, or people already paying for another app find the higher price easier to justify.

Start with **B vs D**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Monthly BRL 9.90](A.txt) | The plan costs BRL 9.90 per month. |
| [B · Monthly BRL 19.90](B.txt) | The plan costs BRL 19.90 per month. |
| [C · Monthly BRL 29.90](C.txt) | The plan costs BRL 29.90 per month. |
| [D · Monthly BRL 49.90](D.txt) | The plan costs BRL 49.90 per month. |
| [E · Annual](E.txt) | The plan costs BRL 199.90 paid upfront for one year. |
| [F · Free tier](F.txt) | The overview is free. Categories and the monthly summary cost BRL 19.90 per month. |
| [G · Variable fee](G.txt) | The fictional offer charges 10% of mutually verified reductions in recurring bills for the first month, capped at BRL 29.90. No reduction means no fee. |

## What to check

Separate affordability, value, perceived fairness and commitment. Record what the user compares the price with and whether the proposed alternative is free.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. What would this replace in your budget?
2. What would you need to see before the next renewal?

**Follow-up after recording the primary result** — Revisit the scenario just before renewal after a month with no new insights. Keep the price unchanged.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Prioritize two monthly offers for a real test only if different segments can explain the difference in value. Treat annual billing, freemium and performance fees as separate business models.

Randomize eligible new visitors between two clearly disclosed monthly offers with identical features. Keep the offer consistent across devices. Compare cohorts after 60 days.

| Measurement | Definition |
|---|---|
| Primary outcome | Net receipts after refunds by day 60 divided by unique assigned visitors, including non-buyers |
| Guardrail | Refunds per paying customer and billing complaints per assigned visitor |
| Proposed events | `pricing_offer_viewed`, `subscription_started`, `renewal_paid`, `refund_issued` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
