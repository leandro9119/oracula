# Running comparable Finnest simulations

[Experiment directory](README.md) · [Run record](run-record.md) · [Comparison worksheet](comparison.md)

## Before generation

The [shared market library](context/README.md) supports a separate market-informed pilot. For that design, substitute one generated file for the synthetic seed throughout the protocol. Record its snapshot and evidence IDs. Keep synthetic and enriched runs in separate comparisons.

1. Select one case and one comparison. Write the decision, working hypothesis and a plausible counterexample in a private worksheet. Record the maximum number of projects and a spend ceiling before starting. Check actual usage after each pilot.
2. Use a fresh project for each version. Use an ID such as `FIN-02-A-r01` in your notes. Record the app revision, model, optional secondary model, source revision, date and language. Record names only for models, never API keys.
3. Upload only the case's `seed.md` in **Reality Seed**. Paste the entire chosen lettered file in **Simulation Prompt**. Do not upload the directory, worksheets, prior reports or competing prompts. The seed is a source document, not a deterministic random seed.
4. Use synthetic inputs for the first run. Oracula may send documents, prompts and generated text to the configured language model and Zep Cloud. Keep account records, internal Finnest files, customer conversations, credentials and identifiable data out. Store working copies and reports outside the repository.

## Inspect the generated environment

- **Graph Build** — Check that Finnest, relevant participants, organizations and relationships appear. Confirm the graph has not turned a claim into an established outcome.
- **Env Setup** — Inspect the actual profiles, initial posts, platform configuration and minutes per round. A named participant in the seed may be absent from the generated environment. Note any missing role or added claim. Choose **Custom Mode** and 10 rounds for the pilot, the current slider minimum. Use the same cap across the pair.
- **Simulation** — Follow Info Plaza and Topic Community. Verify that the assigned stimulus appears before interpreting reactions. If no one encounters it, an amount is wrong, or another treatment appears, label the run invalid and record why. A correctly exposed but quiet run is valid sparse evidence. Avoid rerunning just because the response is unfavorable.
- **Report** — Save the first report before doing follow-ups. Check quotations against the action log where possible. Mark claims with no traceable action as unverified. An initial scripted post cannot count as spontaneous demand.
- **Interaction** — Ask the case questions separately of a favorable participant, a skeptic and a quieter participant if available. Use comparable roles across versions. Keep follow-up answers separate from voluntary posts. A question about a later event is a hypothetical interview, not a scheduled intervention.

## Compare evidence

For the first pass run each pilot variant once. If both are valid and budget allows, plan three independent projects per version in total. Alternate order, for example A/D, D/A, A/D. Independent generation changes the graph, actor mix, exposure and behavior. Record these differences. Three runs can reveal instability but cannot estimate statistical confidence.

Assign one row per distinct observation. Tag the evidence source as scripted, spontaneous, interview or analyst inference. Suggested theme codes are benefit, objection, confusion, trust, switching, control and no stated view. Keep speaker IDs stable within the run. Count repeated shares separately from original claims. One speaker posting on two platforms does not become two independent people.

Example with invented evidence for case 02:

| Run | Source | Trace | Observation | Interpretation |
|---|---|---|---|---|
| FIN-02-D-r01 | Spontaneous | Topic Community, round 4, actor 07 | Asks whether money moves during sleep | Possible confusion about authorization |
| FIN-02-D-r01 | Interview | Actor 07, question 2 | Says every transfer requires approval | A question alone did not prove a mistaken belief |

Use **recurring** for a theme observed spontaneously in at least two valid runs of the same variant, **isolated** for one run and **unresolved** for missing or conflicting material. These labels organize review. They supply no estimate of prevalence in Brazil. Keep important one-off misunderstandings visible.

## From simulation to a decision

- Promote a recurring theme to a real study when it changes a decision and has a measurable outcome. If the same theme appears on both sides, investigate the shared product assumption.
- If results reverse with actor mix or exposure, mark the comparison inconclusive. Inspect the cause before extending the run length. If extending, repeat both variants at the same cap.
- Use the case guardrail to flag a rewrite or a safer prototype before public exposure. Keep simulated pricing, referrals, permission screens and incidents inside the exercise.
- Before measuring with people, define eligibility, assignment unit, primary outcome, minimum useful improvement, acceptable guardrail change, stopping rule and follow-up window. Size a quantitative study from observed baselines. For qualitative work, document recruiting gaps and contradictory accounts.
- Suggested event names are planning aids. Verify event delivery and denominator coverage before analysis. In PostHog or an equivalent tool, use a case ID, variant, anonymous assignment ID and a timestamp. Omit raw financial details and message text. Record only aggregated outcomes in the decision memo.
- Compare the real result with the prediction recorded before the study. Mark supported, contradicted or inconclusive. Link a Linear follow-up only after review. A launch, price change or autonomous financial action requires its own product decision.

## Optional public evidence

For a second pass, add a short, dated, de-identified summary of public evidence to both projects. Keep the synthetic-only baseline separate. Record source title, URL, collection date, audience, inclusion criteria, limitations and the exact summary used. Include both favorable and unfavorable examples.

| Cases | Useful material | Bias to check |
|---|---|---|
| 01, 07, 09 | Public plan pages and cancellation terms | Annual discounts, promotions and different entitlements |
| 02, 05, 10, 11 | Public app reviews, campaign examples and survey methodology | Overrepresentation of highly engaged reviewers |
| 03, 04, 06, 08 | Public consent walkthroughs and fictional usability tasks | Confusing technical capability with willingness to use it |
| 12, 13 | Publicly documented timelines and fictional response scripts | Hindsight and differences in incident severity |

For a historical replay, freeze inputs at a documented cutoff and store the outcome separately. The underlying model may already know the outcome. Prefer prospective comparisons for evaluating predictive usefulness.
