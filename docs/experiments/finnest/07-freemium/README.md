# 07 · Free access and subscription design

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — Which free experience makes the upgrade understandable?

## Research plan

**Working hypothesis** — A useful permanent overview will encourage repeat visits, but some users may see little incremental value in paid insights.

**Evidence against it** — A time-limited trial gives users enough experience to understand the upgrade and return more often.

Start with **A vs B**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Permanent overview](A.txt) | Keep consolidated balances free. Require an upgrade for categories, insights and rule previews. |
| [B · Full trial](B.txt) | Offer 14 days of the complete plan. Afterwards keep a sample demo only unless the user opts in. |
| [C · Limited insights](C.txt) | Keep balances, categories and one monthly insight free. Weekly insights and rule previews require payment. |

## What to check

Separate the reason to return from the reason to upgrade. Record confusion about expiry, loss of access and whether the free tier solves the entire job.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. Which feature would bring you back next week?
2. What would change for you if the free period ended today?

**Follow-up after recording the primary result** — Move the discussion to day 15. Ask what participants expect to retain and whether they would start paying.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Advance a model only if users understand what remains free and can describe incremental paid value. Treat the trial as a bundled policy change.

Randomize new eligible users across fully disclosed offers, hold price fixed and follow each cohort through day 45. Compare retained non-payers separately.

| Measurement | Definition |
|---|---|
| Primary outcome | Unique assigned users with an active paid plan on day 45 divided by all assigned users |
| Guardrail | Billing confusion contacts per assigned user, cancellations and service cost per active free user |
| Proposed events | `access_policy_assigned`, `free_feature_used`, `upgrade_viewed`, `subscription_started`, `subscription_cancelled` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
