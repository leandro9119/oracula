# 13 · National launch rehearsal

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — Which launch claims and response plans need revision before wider distribution?

## Research plan

**Working hypothesis** — A visible demonstration of user control will remain understandable through reposts, including after a critical question about privacy.

**Evidence against it** — The control explanation disappears in retellings, or product usefulness dominates the conversation regardless of the announcement.

Start with **A vs C**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Launch alone](A.txt) | No additional event accompanies the announcement. |
| [B · Creator review](B.txt) | Nina publishes a favorable review of the demo and describes the combined overview. |
| [C · Privacy challenge](C.txt) | Rui asks what data is shared and whether the rule can move money without confirmation. |
| [D · Savings anecdote](D.txt) | A fictional user claims to have saved BRL 500 in one month. The claim is unverified and cannot be generalized. |
| [E · Competitor news](E.txt) | Banco Horizonte announces a free multi-bank overview in this fictional market. |
| [F · Automation announcement](F.txt) | Julia previews a separate proposed option for preauthorized rules with a weekly limit. It is not available in the demo. |
| [G · Service delay](G.txt) | A fictional bank feed shows yesterday's balance. The reason and resolution time are unknown. |
| [H · Combined rehearsal](H.txt) | At launch, Nina praises the overview, Rui questions permissions and a bank feed still shows yesterday’s 18:00 balance. Julia confirms the timestamp and the approval requirement without speculating about the cause. Treat this as a combined stress test and make no single-event attribution. |

## What to check

Trace each claim from speaker to retelling to rebuttal. Record unsupported inferences, the first actor to challenge them, unanswered questions and differences between the fast feed and topic community.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. Which claim would you repeat and who made it?
2. What information would change your view of the launch?

**Follow-up after recording the primary result** — In a separate follow-up interview, describe a correction from Julia clarifying the demo requires approval. Ask which claim still needs evidence.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Draft a response for every material misunderstanding that survives a correction. Retest the revised message in a fresh baseline and challenge pair before planning distribution.

Run a closed launch rehearsal with participants assigned to communications, product, support and observer roles. Randomize the briefing version across groups. Keep invented claims out of public channels.

| Measurement | Definition |
|---|---|
| Primary outcome | Teams accurately relaying all three demo features and the approval boundary after two handoffs divided by teams briefed in a session |
| Guardrail | Uncorrected material claims, time to first accurate response and conflicting replies across teams |
| Proposed events | `briefing_assigned`, `handoff_recorded`, `claim_flagged`, `correction_recorded` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
