# 03 · Trust in Open Finance

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — What explanation should precede the first bank connection?

## Research plan

**Working hypothesis** — A concrete explanation of data scope and how to disconnect will address more hesitation than an abstract reassurance.

**Evidence against it** — People understand the data request yet still see no reason to connect, or the main obstacle is switching to the bank app.

Start with **A vs B**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Short invitation](A.txt) | Show “Connect a bank to see your accounts together.” |
| [B · Scope and control](B.txt) | Show “Review which balances and transactions you share. This step cannot move money. Disconnect in Settings.” |
| [C · Benefit preview](C.txt) | Show a sample combined balance clearly labeled as fictional before the invitation “Connect a bank to see your accounts together.” |

## What to check

Locate the moment of hesitation. Distinguish sharing data, transferring money, app switching and lack of benefit. Track who resolves or reinforces confusion.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. What exactly would you be allowing?
2. Where would you go if you changed your mind?

**Follow-up after recording the primary result** — Imagine a second bank asks for a separate review. Ask what needs explaining again.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

If confusion concerns permissions, test scope copy. If people understand the request but question its value, test the preview separately.

Run a moderated mock linking flow first. Have the product team verify the wording against the actual permissions before any live randomized test.

| Measurement | Definition |
|---|---|
| Primary outcome | First successful connection within 24 hours divided by unique eligible users assigned an invitation |
| Guardrail | Incorrect permission descriptions in follow-up interviews and disconnections within seven days per connected user |
| Proposed events | `link_invitation_viewed`, `consent_reviewed`, `connection_completed`, `connection_revoked` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
