# 12 · Trust during a service interruption

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — Which update helps users interpret stale balances and decide what to do?

## Research plan

**Working hypothesis** — Showing the last successful sync and a specific next update will reduce uncertainty more than a generic delay message.

**Evidence against it** — Users understand that the balance is stale but still abandon the app because the interruption itself is intolerable.

Start with **A vs B**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Generic](A.txt) | “Updates from one bank are delayed. We are investigating.” |
| [B · Specific](B.txt) | “One bank feed is delayed. Last refresh at 08:55. We are investigating and will update you at 10:30.” |
| [C · Specific with guidance](C.txt) | “One bank feed is delayed. Last refresh at 08:55. We are investigating and will update you at 10:30. Check the bank app for a current balance before relying on this figure.” |

## What to check

Separate confusion about data freshness from concern about money, rumors and frustration about timing. Track whether the update time is misread as a restoration guarantee.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. How current do you believe this balance is?
2. What exactly do you expect to happen at 10:30?

**Follow-up after recording the primary result** — At 10:30 the delay persists. A second notice confirms investigation continues. Ask what remains unclear.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Reject wording that causes a stale balance to be treated as current. Compare B and C separately to isolate the extra instruction.

Run a closed tabletop exercise using screenshots only. Show each participant one notice and ask for the last sync, current status and next expected communication. Never withhold operational notices during a real incident.

| Measurement | Definition |
|---|---|
| Primary outcome | Participants identifying all three facts correctly within two minutes divided by assigned participants |
| Guardrail | Count of participants treating the balance as live or the next update as a repair deadline |
| Proposed events | `notice_variant_shown`, `freshness_question_answered`, `update_question_answered`, `tabletop_completed` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
