# 09 · Competition from a bank

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — What would make Finnest worth keeping if a bank offered a free alternative?

The [market-informed version](../context/README.md) includes four anonymized app alternatives alongside the bank context. Keep the same alternatives across all variants. Banco Horizonte remains fictional. Review the [named comparison](../context/competitors.md) separately.

## Research plan

**Working hypothesis** — A cross-bank workflow will be a stronger reason to keep Finnest than an AI summary that a bank can replicate.

**Evidence against it** — Users prefer one familiar banking app even when they lose functionality, or they routinely use both products.

Start with **A vs B**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Baseline](A.txt) | The bank announces a redesigned statement with no new budgeting features. |
| [B · Free aggregation](B.txt) | The bank introduces a free multi-bank dashboard. |
| [C · Feature parity](C.txt) | The bank offers a free dashboard, summaries and equivalent approval-based rule previews. |

## What to check

Track whether participants keep, combine, switch or postpone. Record the feature they would miss, switching effort, institutional trust and any unsupported claims about either product.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. Which task would you move to the bank first?
2. What would make a separate subscription worthwhile?

**Follow-up after recording the primary result** — Suppose the bank also imports a year of transaction history. Revisit switching friction.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Investigate the benefit that survives feature parity. If none does, test a narrower use case before commissioning competitive advertising.

Run a randomized fictional choice exercise with a keep-both option. Separately compare actual retention around any verified competitor launch using comparable cohorts and flag confounding changes.

| Measurement | Definition |
|---|---|
| Primary outcome | Participants choosing to keep Finnest alone or alongside the bank divided by participants shown the choice in one session |
| Guardrail | Share believing the invented announcement is real and share unable to explain the offers |
| Proposed events | `comparison_assigned`, `comparison_viewed`, `product_choice_recorded`, `debrief_completed` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
