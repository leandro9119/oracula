# 11 · Referral incentives

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — Which referral offer feels helpful to both sides?

## Research plan

**Working hypothesis** — A benefit shared equally will reduce embarrassment about inviting a friend relative to a sender-only reward.

**Evidence against it** — People distrust any paid recommendation, or the recipient-only offer feels more credible.

Start with **B vs C**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · No incentive](A.txt) | Neither person receives credit. |
| [B · Sender only](B.txt) | The sender receives BRL 20 in subscription credit. |
| [C · Both people](C.txt) | Each person receives BRL 10 in subscription credit. |
| [D · Recipient only](D.txt) | The recipient receives BRL 20 in subscription credit. |

## What to check

Separate the sender's willingness to share from the recipient's willingness to try. Capture perceived obligation, disclosure, incentive fairness and unwanted solicitation.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. How would you explain the offer to a friend?
2. What would make you ignore an invitation like this?

**Follow-up after recording the primary result** — Imagine the recipient learns of the reward only after opening the link. Ask how this changes trust.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Prioritize a design only when both roles understand the benefit. Compare B, C and D at equal nominal cost. Treat A as a separate baseline.

Randomize eligible senders and keep their assigned terms fixed. Define activation as the recipient's first completed personal summary. Deduplicate recipients and predefine attribution for multiple invites.

| Measurement | Definition |
|---|---|
| Primary outcome | Unique referred activations within 14 days divided by eligible assigned senders, including those who never share |
| Guardrail | Reports of unwanted invites, reward cost per incremental activation and duplicate claims |
| Proposed events | `referral_offer_assigned`, `invite_link_created`, `invite_redeemed`, `referred_user_activated` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
