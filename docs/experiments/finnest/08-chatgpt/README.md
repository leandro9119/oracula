# 08 · Finnest in ChatGPT

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — Would a conversational entry point help people answer a financial question?

## Research plan

**Working hypothesis** — People who already use chat assistants will value asking a follow-up question without navigating filters, while others may question the data source.

**Evidence against it** — Users prefer the native screen even for follow-ups, or the explanation of sources matters more than the interface.

Start with **B vs C**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Native screen](A.txt) | Show the comparison in a Finnest dashboard with a transaction drill-down. |
| [B · In-app chat](B.txt) | Show the comparison through a conversational assistant inside Finnest with the same source links. |
| [C · ChatGPT concept](C.txt) | Show the same conversational exchange in a hypothetical Finnest connection inside ChatGPT. The user reviews the scope before using it. |

## What to check

Distinguish the value of conversation from the value of the external channel. Note confusion over who can see data, where it came from and how to verify the BRL 90 increase.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. How would you check the answer yourself?
2. What would you expect to be shared outside Finnest?

**Follow-up after recording the primary result** — Introduce a fictional BRL 30 refund posted in May and ask whether it changes the March–April comparison.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Prioritize a connected prototype only if people identify a distinct channel benefit and can trace the result to the ledger. Use A vs B to isolate conversation itself.

Give each participant one randomly assigned mock interface. Ask for the difference and supporting entries. Use an identical fictional ledger and record completion without hints.

| Measurement | Definition |
|---|---|
| Primary outcome | Participants finding the BRL 90 increase and opening the correct source entries within five minutes divided by assigned participants |
| Guardrail | Incorrect answers accepted, sharing misconceptions and time to disconnect in the mock flow |
| Proposed events | `assistant_surface_assigned`, `comparison_requested`, `source_opened`, `answer_verified` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
