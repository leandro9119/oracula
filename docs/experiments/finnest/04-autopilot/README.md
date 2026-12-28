# 04 · Autopilot and delegation

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — How much discretion would people give a savings assistant?

## Research plan

**Working hypothesis** — A user-defined rule with a cap will be easier to accept than a model choosing when and how much to save under the same cap.

**Evidence against it** — Participants reject every automatic option or prefer discretion if the reasoning is visible.

Start with **D vs E**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Analysis](A.txt) | Show a cash-flow summary only. |
| [B · Recommendation](B.txt) | Suggest saving BRL 50. The person would arrange the transfer independently. |
| [C · Approval](C.txt) | Prepare a simulated BRL 50 transfer. Require explicit approval each time. |
| [D · Fixed rule](D.txt) | After opt-in, model a fixed BRL 50 weekly transfer only if bills and the buffer remain covered. |
| [E · Bounded discretion](E.txt) | After opt-in, let the fictional assistant choose BRL 0–50 and timing within the week, respecting the same bills and buffer. |

## What to check

Identify who sets the amount, who authorizes the action, when users would pause and what evidence would restore control. Separate advice from authorization.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. What can happen while you are away from the app?
2. What should happen if another bill appears?

**Follow-up after recording the primary result** — Add an unexpected BRL 100 bill before execution. Ask what each person expects the feature to do and why.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Keep per-action approval as the prototype default if anyone misunderstands automatic execution. Explore capped rules only after people can explain and stop them.

Use a clickable sandbox with no payment rails. Randomize prototype versions and ask users to configure, explain and pause a rule unaided.

| Measurement | Definition |
|---|---|
| Primary outcome | Participants who correctly explain the rule and pause it unaided in one session divided by assigned participants |
| Guardrail | Count of critical misunderstandings about execution, caps or control. Any critical misunderstanding triggers redesign |
| Proposed events | `autopilot_variant_seen`, `rule_previewed`, `rule_explained`, `pause_task_completed` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
