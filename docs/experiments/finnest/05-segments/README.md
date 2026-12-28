# 05 · Customer segments and product fit

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — Which group should the next discovery interviews prioritize?

## Research plan

**Working hypothesis** — People reconciling multiple income sources will describe a more frequent and costly workaround than people checking a single salary account.

**Evidence against it** — Urgency follows family coordination or an existing budgeting habit more closely than income type.

Start with **A vs B**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Stable salary](A.txt) | Focus the discussion on employees with predictable pay and one main account. |
| [B · Variable income](B.txt) | Focus on independent workers reconciling variable receipts across banks. |
| [C · Shared household](C.txt) | Focus on partners coordinating shared bills while keeping separate accounts. |
| [D · Active budgeters](D.txt) | Focus on people already maintaining a spreadsheet or paid budgeting app. |

## What to check

Identify the trigger, workaround, frequency, cost of switching and reason to return. Describe overlapping traits and avoid attributing every difference to employment.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. Tell me about the last time you reconciled your accounts.
2. What part of your current routine would you keep?

**Follow-up after recording the primary result** — Repeat the exercise at mid-month instead of month close to test whether the need recurs.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Recruit first where agents describe a repeated task, a specific workaround and an unmet need. Do not infer market size from the number of simulated voices.

Recruit comparable numbers in each group through the same channel. Record overlapping traits and observe four weeks of voluntary prototype use. This is an observational comparison.

| Measurement | Definition |
|---|---|
| Primary outcome | Participants completing a reconciliation in at least three distinct weeks divided by all enrolled participants in each group |
| Guardrail | Recruitment imbalance, missing follow-up and minutes of manual setup by group |
| Proposed events | `segment_self_reported`, `study_enrolled`, `reconciliation_completed`, `followup_completed` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
