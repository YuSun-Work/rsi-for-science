# Reading a claim against its evidence

[Survey companion](../README.md) · [Selected readings](README.md) · [Full ARBOR index](atlas-index.md)

A system can produce a useful result, retain the observations that led to it, and still leave open whether its method of learning improved. These cases from the survey follow a single comparison at a time. The questions at the end of each case describe possible follow-up studies.

## Battery search · Which observations reached the next decision?

Attia et al. used a predictor trained on previously completed cell tests to estimate lifetime from the first 100 cycles. Within a 224-protocol search space, those estimates updated a response model that selected later batches. The authors report a 16-day search over four batches, with 185 cells analysed from a budget of 192. The 16 days cover the search phase. Predictor development and the later lifetime validation took place outside it. [Attia et al., main Fig. 4 and Methods](https://doi.org/10.1038/s41586-020-1994-5)

| Evidence in the paper | Claim it bears on |
| --- | --- |
| A trace from a cell’s early cycles to the response model and the next selection | The campaign implemented a route by which measurements could change later choices. |
| Later lifetime tests on nine selected protocols | These tests assess outcomes for selected protocols. Their results became available after selection. |
| Retrospective resampling on those nine protocols | The ablations compare selection strategies within the measured set. Independent physical campaigns would test how the full search behaves across new batches. |

**Question for a new study.** Give two selection procedures the same historical observations and the same cell budget. Which selects protocols with better subsequently measured lifetimes, once failed tests and confirmation time are counted? See §7.2 of the [survey](../paper/survey.pdf).

## A-Lab · What survives a correction?

During A-Lab’s campaign, diffraction-based interpretations of reaction products informed later choices of precursors. A later author correction reanalysed diffraction data from the original samples. These are two different events in the history of the evidence. [Campaign and active-learning methods](https://doi.org/10.1038/s41586-023-06734-w) · [Author correction](https://doi.org/10.1038/s41586-025-09992-y)

| Record | What the count means |
| --- | --- |
| Original report | The authors classified 41 of 58 targets as successfully obtained. |
| Independent critique | Leeman et al. examined 43 reported products, including products outside the original autonomous-success count. They questioned phase identification, disorder and novelty. [PRX Energy perspective](https://doi.org/10.1103/PRXEnergy.3.011002) |
| Author correction | Removing one training-set target left 57. The authors counted the target phase as present in 36 cases, including mixed-phase samples. Four assignments were inconclusive and 17 targets were unobtained. [Corrected results](https://doi.org/10.1038/s41586-025-09992-y) |

**Question for a new study.** Which later recipes or predictors actually consumed a revised assignment? A correction can change the phase label while leaving observations about precursor consumption or competing phases useful. Trace the dependencies and test the affected recommendations on fresh evidence. See §§6.2–6.4 of the [survey](../paper/survey.pdf).

## AIDE² · Did a later agent become a better improver?

The ignition experiment compares an evolved outer improver with a human-engineered one. Both start with the same inner agent, AIDE47. Each arm has three complete outer runs and a 50-step allowance per run. The mean terminal incumbent private grades are 0.780 for the evolved improver and 0.782 for the human-engineered improver. The private grade also informed candidate selection. [AIDE² v1, §3.6 and Fig. 7](https://arxiv.org/html/2609.26457v1)

The comparison asks which improver produces better updates from a common start. Superiority remains unresolved at this replication level. To estimate variation across searches, count each complete outer search as one run. The 50 dependent steps within it describe its trajectory. See §§12–13 of the [survey](../paper/survey.pdf).

**Question for a new study.** If an updated improver does outperform its predecessor, did feedback from its own earlier outputs cause that gain? Vary access to that feedback during the improver’s development. Then compare the resulting methods on compatible starts, matching information and resources and reserving an independent endpoint for confirmation.

## Plan a comparison

The survey project supplies a [fillable evaluation protocol](evaluation-template.json). It records a proposed design. Create a copy for each configuration and specify the effect you want to estimate before filling the outcome fields.

1. Choose the claim and the comparison that could answer it.
2. Identify the inherited artifact, who uses it next, and which components stay fixed.
3. Specify the comparison arms, resource budget, independent unit and transfer conditions.
4. Record who sees the development, selection and confirmation evidence, and when.
5. Preserve whole runs, stopping decisions, failures, costs and incomplete observations.
6. Report the effect and its uncertainty, the scope of the evidence and the consequences of a later correction.

The [worked A-Lab reporting record](alab-report.json) uses the same fields for a retrospective reading of the published correction. It attributes the reassessment to the authors, records which samples they evaluated and explains missing values. The template retains its original 2 November 2026 literature cutoff. The article’s targeted literature update runs through 3 December 2026.
