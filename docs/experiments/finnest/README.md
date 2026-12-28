# Finnest research experiments

This kit contains 13 research questions and 52 prompts for Oracula. Start with **[positioning](02-positioning/README.md)** to test how people interpret Finnest before asking about trust, delegation or price. All participants and market events are fictional. No research results are included.

## First run in two projects

For a market-informed run, use the [Brazil research library](context/README.md) to build a single enriched seed for any case. The steps below describe the synthetic baseline.

1. Open Oracula following the [repository setup guide](../../../README.md#-quick-start). In **Reality Seed**, upload [the positioning seed](02-positioning/seed.md).
2. Paste [prompt A](02-positioning/A.txt) into **Simulation Prompt**. Start the engine. Check the generated profiles and opening posts, choose **Custom Mode** and set **10 rounds** for the pilot.
3. Save the report and record evidence in a private copy of the [run record](run-record.md). Ask the two [positioning questions](02-positioning/README.md#what-to-check) after recording spontaneous reactions.
4. Start a fresh project with the same seed and [prompt D](02-positioning/D.txt). Keep the settings fixed. Use the [comparison worksheet](comparison.md) to decide which wording to test with people.

A pilot pair checks that the scenario works. Before spending more, check the provider usage for both projects. Each new project may create new graph data and model calls.

## Experiment directory

| Case | Decision | Pilot | Prompts |
|---|---|---|---:|
| [01 · Pricing and willingness to pay](01-pricing/README.md) | Which monthly price deserves a checkout test? | B vs D | 7 |
| [02 · Product positioning](02-positioning/README.md) | Which promise should lead the landing page? | A vs D | 4 |
| [03 · Trust in Open Finance](03-open-finance/README.md) | What explanation should precede the first bank connection? | A vs B | 3 |
| [04 · Autopilot and delegation](04-autopilot/README.md) | How much discretion would people give a savings assistant? | D vs E | 5 |
| [05 · Customer segments and product fit](05-segments/README.md) | Which group should the next discovery interviews prioritize? | A vs B | 4 |
| [06 · Onboarding order](06-onboarding/README.md) | Should a visitor see the first insight before being asked to link a bank? | A vs B | 2 |
| [07 · Free access and subscription design](07-freemium/README.md) | Which free experience makes the upgrade understandable? | A vs B | 3 |
| [08 · Finnest in ChatGPT](08-chatgpt/README.md) | Would a conversational entry point help people answer a financial question? | B vs C | 3 |
| [09 · Competition from a bank](09-competition/README.md) | What would make Finnest worth keeping if a bank offered a free alternative? | A vs B | 3 |
| [10 · Launch storytelling](10-marketing/README.md) | Which creative earns qualified interest with the same product promise? | A vs B | 3 |
| [11 · Referral incentives](11-referrals/README.md) | Which referral offer feels helpful to both sides? | B vs C | 4 |
| [12 · Trust during a service interruption](12-incident/README.md) | Which update helps users interpret stale balances and decide what to do? | A vs B | 3 |
| [13 · National launch rehearsal](13-national-launch/README.md) | Which launch claims and response plans need revision before wider distribution? | A vs C | 8 |

## Suggested sequence

- **Who and why** — Run 02, 05 and 10. Pick a target audience, then test a message and a creative separately.
- **Trust and activation** — Run 03 and 06 before 04 and 08. Someone who will link an account may still reject automatic actions or external chat.
- **Commercial model** — Run 01 and 07 separately. Take a clearly defined offer into 09 and 11.
- **Launch readiness** — Rehearse 12 first, then 13. Reserve variant H for testing the team under overlapping events.

Read the [protocol](protocol.md) for input boundaries, replication and decision rules. Each case directory contains an operator guide, one uploadable seed and a separate plain-text prompt for each variant. The operator guide contains the hypothesis and must stay out of the input.

## Scope

The product context is Finnest's stated focus on Brazilian Open Finance, multi-account management and AI insights. Autopilot, subscription, onboarding and connected-assistant scenarios draw on product themes. Proposed capabilities, billing terms, endorsements and incidents are fictional. Verify the current product before using any copy with customers. The four positioning headlines preserve the original Brazilian Portuguese stimuli. Reports and operator documentation use English.
