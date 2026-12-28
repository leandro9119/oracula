# 10 · Launch storytelling

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — Which creative earns qualified interest with the same product promise?

## Research plan

**Working hypothesis** — A concrete month-end story will produce more specific reasons to try Finnest than a generic feature list.

**Evidence against it** — The story is memorable but the feature demonstration generates clearer intent to try the product.

Start with **A vs B**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Feature tour](A.txt) | Show balances, categories and monthly totals in three successive screens. |
| [B · Day-in-the-life story](B.txt) | Show a fictional freelancer reconciling two accounts at month end, then opening the same three screens. |
| [C · Question and reveal](C.txt) | Ask where the month changed most, then reveal the category breakdown across the same screens. |

## What to check

Track what people quote, who they would share it with, what they expect after the click and whether the story creates a misleading promise.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. What part of this would you repeat to someone else?
2. What would you expect to do after clicking the button?

**Follow-up after recording the primary result** — Imagine a viewer asks whether the example reflects a real customer. Assess whether the fictional label travels with reposts.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Shortlist a creative if its spontaneous retellings preserve the actual use case. Reject a concept whose appeal depends on a false claim.

Randomize eligible viewers in one channel with matched budget and frequency. Hold the landing page and CTA constant. Deduplicate repeat impressions at viewer level.

| Measurement | Definition |
|---|---|
| Primary outcome | Unique viewers who finish the demo within 48 hours divided by unique viewers assigned and served a creative |
| Guardrail | Misleading interpretations in recall interviews, negative feedback and cost per completed demo |
| Proposed events | `creative_served`, `landing_opened`, `demo_completed`, `creative_feedback_submitted` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
