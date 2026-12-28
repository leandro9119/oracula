# 02 · Product positioning

[All cases](../README.md) · [Run protocol](../protocol.md) · [Record a run](../run-record.md)

**Decision** — Which promise should lead the landing page?

## Research plan

**Working hypothesis** — Organization will make the product easiest to explain. Autonomy will draw curiosity but create more mistaken expectations about who moves money.

**Evidence against it** — People accurately describe the controls under the autonomy message, or the organization message sounds indistinguishable from a bank dashboard.

Start with **A vs D**. Create one new project per variant. Upload only [seed.md](seed.md) and paste the contents of the chosen text file into Simulation Prompt. Keep this guide out of the simulation.

| Prompt | What the audience sees |
|---|---|
| [A · Organization](A.txt) | Headline in Brazilian Portuguese — “Todas as suas contas bancárias em um só lugar.” |
| [B · Savings](B.txt) | Headline in Brazilian Portuguese — “Descubra para onde seu dinheiro está indo e economize mais.” |
| [C · AI assistant](C.txt) | Headline in Brazilian Portuguese — “Tenha um assistente financeiro pessoal disponível 24 horas.” |
| [D · Autonomy](D.txt) | Headline in Brazilian Portuguese — “Coloque sua vida financeira no piloto automático.” |

## What to check

Compare spontaneous paraphrases with the demo. Flag assumed bank transfers, guaranteed savings, interest in the demo and words people repeat to friends.

Inspect the opening posts for the assigned treatment before comparing runs. Record one supporting example, one counterexample and any missing evidence. Use the same interview questions across variants.

1. How would you describe this to a friend?
2. What do you think would happen without your approval?

**Follow-up after recording the primary result** — Show the same demo again after a week. Ask what the visitor remembers without repeating the headline.

Record that response separately. An interview cannot establish how an event would spread through the original simulation.

## Decision and external validation

Advance a message only when people can explain the benefit and the approval boundary. Rewrite exciting but misleading copy.

Randomize landing-page visitors by headline with identical channel, layout and CTA. Ask a separate random sample to paraphrase the promise before showing the demo.

| Measurement | Definition |
|---|---|
| Primary outcome | Unique visitors completing the demo within 24 hours divided by assigned visitors |
| Guardrail | Share of surveyed visitors who expect an unapproved transfer or guaranteed savings |
| Proposed events | `headline_assigned`, `demo_started`, `demo_completed`, `comprehension_answered` |

These event names are a proposed measurement plan. Confirm available instrumentation before recruiting. Use the [comparison worksheet](../comparison.md) to separate simulated evidence from real outcomes.
