# 06 · Onboarding order

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — Should a visitor see the first insight before being asked to link a bank?

## Research plan

**Working hypothesis** — A clearly labeled sample insight before linking will help visitors understand the payoff and continue to their first real summary.

**Evidence against it** — The extra step delays motivated visitors, or sample data creates confusion and reduces trust.

Start with **A vs B**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Connection first](A.txt) | Show the connection request first. Present the sample while the initial sync is pending, then the personal summary. |
| [B · Preview first](B.txt) | Show the same sample, then the connection request, then the personal summary as soon as sync completes. |

## What to check

Trace the sequence from initial expectation to the first meaningful insight. Distinguish objections to extra steps from sync delays and permission concerns.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. At what point did the service become useful?
2. Whose data did you think the first chart showed?

**Follow-up after recording the primary result** — Assume the first sync takes ten minutes. Ask where the visitor would expect to find progress.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Test a preview if people understand the example and can name a reason to continue. If both flows fail during the wait, prioritize sync feedback.

Assign first-time users before onboarding. Keep permissions, bank mix, entry channel and sample constant. Report results separately for delayed syncs.

| Measurement | Definition |
|---|---|
| Primary outcome | Users who view a personal summary within 24 hours divided by all assigned new users |
| Guardrail | Time to first personal summary and share of users mistaking a sample for live data |
| Proposed events | `onboarding_assigned`, `sample_viewed`, `linking_started`, `sync_completed`, `personal_summary_viewed` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
