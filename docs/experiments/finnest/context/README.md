# Brazilian market evidence for Finnest simulations

Reviewed on **2026-12-28**. This is a dated research library shared across the [13 experiments](../README.md). Each observation has a stable ID, a reference period and a source below it. The review date indicates when the evidence was checked. Reporting periods differ.

## Start a run

For the Brazilian positioning pilot, upload **only** [FIN-02-pt-BR-2026-12-28.md](../02-positioning/pt-BR/FIN-02-pt-BR-2026-12-28.md) in Reality Seed. Paste [C](../02-positioning/pt-BR/C.txt) or [D](../02-positioning/pt-BR/D.txt) into Simulation Prompt with the first line intact. Use a separate project for each and keep the same file and 10-round cap. The file already includes the fictional seed. A synthetic-only baseline remains available in each case directory.

For any case, build the files locally from the repository root. The first command writes all 13 English seeds and one Brazilian Portuguese seed. The second illustrates a separate exploratory run adding insurance context to a launch scenario. Use the latter only when the launch discussion concerns insurance. This example does not change the fictional product.

```sh
python3 scripts/finnest_context.py /tmp/finnest-20261228
python3 scripts/finnest_context.py /tmp/finnest-insurance --case 13 --ids DB1 HH3 OF1 OI1 OI4 OI5 OI6
```

Choose one generated file. Keep guides, raw research, hypotheses, source URLs and other variants outside the upload. In the run record, save the exact input, the Git revision, review date, selected IDs, prompt, model and observed agent mix. Custom selections replace the default list. Portuguese translations cover the default positioning set. Additional IDs use English when no translation is available.

## Evidence index

| Module | Measures and boundaries |
|---|---|
| [Open Finance](open-finance.md) | OF1–OF2 active permissions and customers per institution. OF3–OF4 two authorization funnels. OF5 payments. OF6 technical reliability. OF7–OF8 permissions and automation. |
| [Open Insurance](open-insurance.md) | OI1–OI4 permissions, distinct IDs, requests and active production providers. OI5 wider insurance market. OI6 scope and withdrawal. |
| [Digital banking](digital-banking.md) | DB1 population access. DB2 channel mix. DB3 Pix use. DB4 recurring payments. |
| [Households](households.md) | HH1–HH3 financial health, obligations and emergency buffers. HH4–HH5 saving and investing. |
| [AI and trust](ai-trust.md) | AI1–AI2 decision control and trust. AI3 investor information sources. AI4 general use, privacy and barriers. |
| [Alternatives and feedback](alternatives.md) | CX1–CX5 bank tools, posted prices, refresh limits, chat and payment controls. RV1–RV2 selected public accounts. |

### Direct competitors and adjacent services

The [competitor comparison](competitors.md) covers Visor Finance, Pierre, Pluma Finance and Dinzo (CX6–CX9 and PR1–PR4), plus Minhas Economias, Planner Finance, SmartBunny and Magie (CX10–CX13). Compare automation after the first positioning run. For a separate price-aware experiment use a new directory and the same inputs for each variant.

```sh
python3 scripts/finnest_context.py /tmp/finnest-price-comparison --case 01 --ids HH2 HH3 DB2 OF1 PR1 PR2 PR3 PR4
```

### Reading the evidence

* A data-sharing authorization can coexist with reluctance to delegate a payment. Keep data sharing, payment initiation, settlement and recurring instructions separate. Do not add both sides of a consent or treat institution-level unique customers as national reach.
* The Open Finance portal reports 99.69% success among classified API calls in November. The data-sharing funnel reports 62.3% for an entirely different unit, a valid request reaching the specified authorization or use stage. Neither estimates Finnest conversion or the probability of a fresh balance.
* OPIN's daily permission stock, limited-window unique IDs and provider directory have distinct coverage. Sector receipts include products sold through many channels. They cannot size the addressable market for a connected app.
* An advertised feature can establish a plausible alternative. Public reviews can identify questions worth asking. Neither source establishes what a randomly chosen visitor would buy. No source here measures Finnest-specific price elasticity, referral conversion, retention or launch demand.
* Reserve AI1 and AI2 for interpreting the positioning and delegation pilots. A survey about preference for guidance could supply the answer to the very question under study. Compare against it only after recording the spontaneous posts. An agreement is weak evidence because models may have seen public surveys before.

## Default selection by decision

The [generator](../../../../scripts/finnest_context.py) defines the exact IDs. The same selection applies to all variants within a case.

| Cases | Included context | Held for a separate comparison |
|---|---|---|
| 01 pricing, 07 freemium | Household constraints and banking activity | Price anchors, complaints and actual offer tests |
| 02 positioning, 10 storytelling | Reach, household circumstances and sharing scale. Case 02 also includes general AI usage | Competing headlines and preference surveys |
| 03 permission, 06 onboarding | Channels, sharing and observed funnel | Correct answers about revocation and onboarding instructions |
| 04 delegation, 08 external chat | Payment context for 04 and AI usage for 08 | Competitor permission flows and the control survey |
| 05 segments | Access, household spending, saving and investments | Segment rankings or assumed demographic preferences |
| 09 competition | Existing bank features, refresh limits and four app alternatives (CX6–CX9) | Brand names and prices |
| 11 referrals | Digital reach, obligations, payment and sharing context | Incentive response and conversion assumptions |
| 12 incident | Mobile usage, permissions and API outcomes | Unverified complaints and guesses about the incident |
| 13 national launch | Household resilience, reach, channels, sharing funnel and AI access | Insurance metrics unless insurance enters the scenario |

## How the input fits Oracula

1. [Upload](../../../../backend/app/api/graph.py) extracts and normalizes text, then joins files with filename headers. A single Markdown file keeps cast and scenario first. Source URLs remain in this library. [Ontology generation](../../../../backend/app/services/ontology_generator.py) samples long input beyond 50,000 characters and looks for actors. A bibliography can introduce unintended institutions.
2. [Graph ingestion](../../../../backend/app/utils/file_parser.py) uses sentence boundaries where possible. The [defaults](../../../../backend/app/config.py) are 500 characters per block and 50 characters of overlap. Our 380-character record budget leaves room for context and overlap. It is an editorial choice. [Offline tests](../../../../backend/tests/test_market_context.py) check that each default observation survives whole in at least one block.
3. [Profile generation](../../../../backend/app/services/oasis_profile_generator.py) uses entity facts and relationships. [Environment configuration](../../../../backend/app/services/simulation_config_generator.py) reserves room for the prompt and entity summary before including document text in a 50,000-character budget. No ingestion check can guarantee a model will use a fact.
4. Before starting rounds, inspect extracted entities, generated profiles, platform settings and initial posts. Flag source institutions treated as endorsers, population averages assigned to individuals and additional product claims. A survey repeated by an agent is supplied evidence. Record it separately from original reactions and interview answers.

## Refresh before reuse

* Before a new study, check live dashboards, product terms and newer survey releases. Freeze the same snapshot across a comparison. If evidence changes mid-study, start a separate pair.
* For Open Finance capture the period, reporting side, filters and denominator. Prefer a complete reporting month. For OPIN record the day, view and window including partial days. For SUSEP capture the cumulative period and whether growth is nominal or real. For surveys retain fieldwork dates, sample, age range and sponsor. Verify regular and promotional prices separately.
* Update the relevant Markdown paragraph and nearby source. Keep an ID only when the measure has the same definition. Give changed definitions a new ID. Check the [Portuguese input translations](pt-BR.txt) against their English records. Update the snapshot date in the generator after review, regenerate into a fresh folder and copy the new Portuguese pilot file beside its seed. Update the current links and retain earlier run inputs privately.
* Run `cd backend && uv run --extra dev python -m pytest tests/test_market_context.py`. Generation reads local files only. It neither fetches fresh data nor starts a simulation.
