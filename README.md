# ![Recursive Self-Improvement for Science: A Survey](assets/survey-cover.png)

**[Read the paper](paper/survey.pdf) · [Explore ARBOR](https://sciaporia.github.io/ai4science-atlas/) · [Browse 141 studies](resources/atlas-index.md) · [Compare evidence](docs/evidence-map.md) · [中文](README.zh-CN.md)**

*From Automated Discovery to Learning How to Discover* · Yu Sun and colleagues · 2026

A laboratory uses early measurements to choose which batteries to test next. After longer cycling tests it knows which fast-charging protocols gave those cells a long life. When a fresh batch of cells arrives, **what has the laboratory learned about how to do research?** The lifetime measurements can be right, the search can have been efficient, and that question can still be open. Answering it requires following a change in method from the study that produced it into a later investigation. [Opening example, p. 5](paper/survey.pdf#page=5) · [Battery study](https://doi.org/10.1038/s41586-020-1994-5)

- **Understand the argument.** Choose a path through the paper, from the opening example to a proposed test. [Reading guide](docs/reading-guide.md)
- **Find a comparable study.** Browse what a method retained, where it was tested and how far the result travels. [Field guides](resources/atlas-index.md)
- **Design an evaluation.** Choose a comparator, a unit of replication and an independent endpoint. [Evaluation guide](docs/evaluating-rsi.md)

## What changes across investigations?

The survey distinguishes three things a study can leave behind. **Scientific knowledge (K)** may be a measured lifetime, a structure assignment, or a checked theorem. **Research capability (C)** is what a later investigator can do with an inherited model, tool, or decision rule. **The update procedure (U)** determines how the researcher develops and selects changes to those capabilities. Recursive self-improvement becomes a testable proposition when an earlier change made by the system alters this procedure and affects what it learns next. [Framework, pp. 7–11](paper/survey.pdf#page=7)

![Across three studies, observations add to knowledge. A retained change carries a capability forward. On the recursive path, an earlier change revises the procedure responsible for the next one.](assets/what-changes.png)

### Three findings that matter across fields

1. **A feedback loop can work with a fixed research method.** In the fast-charging study, early lifetime estimates updated a response model and informed the next batch of tests. Later cycling assessed nine selected protocols. Fifty independent cells could sharpen a lifetime estimate while still representing a single search campaign. The unit to repeat depends on whether the claim concerns a battery or the process that found it. [Energy study record](resources/fields/energy.md#study-battery-optimization) · [Worked comparison](resources/evidence.md)
2. **Useful experience travels with conditions.** ASPIRE collected validated repairs in a skill library. On held-out LIBERO-Pro Long tasks in simulation, mean success rose from 4.7% with an empty library to 30.5% with the frozen library. That comparison measures what a particular library contributes. Rebuilding it independently would measure how reliably the system learns useful repairs. [ASPIRE record](resources/fields/robotics.md#study-aspire) · [Original study](https://arxiv.org/abs/2607.00272v2)
3. **Evidence for a better improver is scarce.** AIDE² compared two procedures acting on the same starting agent. Across three runs per arm, their mean terminal grades were 0.780 and 0.782. Organon addressed a different part of the question: a run history traces a revised parent-selection rule into later search, while concurrent changes leave its individual contribution unresolved. A matched comparison can estimate a gain; a traced history can identify a candidate cause. [AIDE² record](resources/fields/agents.md#study-aide-squared) · [Organon record](resources/fields/agents.md#study-organon) · [Four published comparisons](docs/evaluating-rsi.md)

## Five claims and the evidence each needs

A single paper may support several claims through different experiments. In the [seven-field evidence map](docs/evidence-map.md), each entry identifies a direct comparison, a traced use of feedback, or an experiment the survey proposes.

| Claim | What to look for |
| --- | --- |
| [Scientific output](docs/evidence-map.md#scientific-output) | Check the proposed structure against a measurement, or the proof against its formal statement. |
| [Feedback use](docs/evidence-map.md#feedback-use) | Trace an observation to a subsequent choice. Where possible, vary the feedback and observe the decision. |
| [Retained capability](docs/evidence-map.md#retained-capability) | Compare original and revised methods on fresh tasks with the same starting information. |
| [Improver gain](docs/evidence-map.md#improver-gain) | Apply both update procedures to the same starting researcher under matched budgets. Measure both gains from that start. |
| [Recursive origin](docs/evidence-map.md#recursive-origin) | Vary access to an earlier system-generated change during method development. Compare the improvers produced by those histories. |

The **scientific update contract** records the observation and its conditions, the proposed method edit, the development test for keeping it, the future decision that will reuse it, and the independent test of its value there. Its value becomes especially clear when evidence changes. After the A-Lab authors revised phase assignments from the original diffraction data, a downstream researcher needed to know which labels, predictions or recipes depended on the earlier interpretation. The measurement and the uses made of it have different histories. [Update contract, p. 9](paper/survey.pdf#page=9) · [A-Lab correction and evidence](resources/evidence.md) · [Worked reporting record](resources/alab-report.json)

## Explore the research by field

**141 studies · 7 scientific domains · 2 cross-disciplinary branches · 55 annotated connections.** Each field guide opens with the research questions that organize its studies. The connections explain why two studies are worth reading together, including where the analogy ends. [Complete index](resources/atlas-index.md) · [Use the bilingual dataset](data/README.md) · [December reading notes](docs/edition-notes.md)

| Field | A question you can investigate here |
| --- | --- |
| [Life sciences · 24 studies](resources/fields/bio.md) | What does transfer mean for a single-cell model when the population or the measurement conditions change? [scGPT](resources/fields/bio.md#study-scgpt) |
| [Chemistry · 22](resources/fields/chemistry.md) | Did a workflow learned on one endpoint help on another, and how much of the compound collection was shared? [MolRSI](resources/fields/chemistry.md#study-molrsi) |
| [Materials · 17](resources/fields/materials.md) | Which decisions used computed stability, measured diffraction or a subsequently revised phase assignment? [GNoME](resources/fields/materials.md#study-gnome) · [A-Lab](resources/fields/materials.md#study-a-lab) |
| [Energy · 10](resources/fields/energy.md) | When the decisive outcome arrives months later, which evidence was available to the search at the time? [Battery optimization](resources/fields/energy.md#study-battery-optimization) |
| [Environment · 12](resources/fields/earth.md) | Can an observation policy miss a region where its forecasts agree with each other and are all wrong? [Adaptive ocean sampling](resources/fields/earth.md#study-ocean-adaptive-sampling) |
| [Mathematics · 13](resources/fields/math.md) | Who verifies a construction, and who decides whether a conjecture is worth pursuing? [FunSearch](resources/fields/math.md#study-funsearch) · [Theorem Evolution Graph](resources/fields/math.md#study-theorem-evolution-graph) |
| [Physics · 12](resources/fields/physics.md) | What must travel with a candidate equation for another investigation to distinguish it from a rival? [SINDy](resources/fields/physics.md#study-sindy) · [AI-Newton](resources/fields/physics.md#study-ai-newton) |
| [Robotics and automated laboratories · 15](resources/fields/robotics.md) | Which parts of execution or repair can a new task inherit, and which need validation on its apparatus? [ASPIRE](resources/fields/robotics.md#study-aspire) |
| [Scientific agents · 16](resources/fields/agents.md) | When code, memory and search rules evolve together, which comparison identifies what each contributed? [AIDE²](resources/fields/agents.md#study-aide-squared) · [Organon](resources/fields/agents.md#study-organon) |

## Read two studies together

**When does a crystal count as a discovery?** GNoME evaluates formation-energy prediction on held-out structures. XCAPE works backwards from diffraction evidence to candidate coordinates. It recovered 71 of 77 reference structures using simulated patterns and all 12 references tested with experimental patterns. Its 12 *additional* proposed assignments await experimental confirmation. The distinction matters if a later investigator plans to inherit a list of materials as training labels. [GNoME](https://doi.org/10.1038/s41586-023-06735-9) · [XCAPE](https://arxiv.org/abs/2611.23760v1) · [Materials guide](resources/fields/materials.md)

**What makes a conjecturer a better teacher?** A formal checker can certify the proof of a conjecture. A mathematician can judge whether a proposed conjecture is worth pursuing. In self-play, successful proofs can also influence the next curriculum. The survey proposes a further comparison: let earlier and later conjecturers teach identical starting provers, then measure what each prover learned on protected theorem families. This gives “better questions” a concrete consequence for the next researcher. [Conjecture preference study](https://arxiv.org/abs/2611.19108v1) · [Self-play theorem provers](https://proceedings.mlr.press/v267/dong25h.html) · [Proposed test, p. 49](paper/survey.pdf#page=49)

## Design an experiment that can distinguish the claims

![Illustrative held-out scores. The starting researcher scores 90, the earlier procedure produces a score of 70, and the later one produces 85. Their absolute gains are −20 and −5.](assets/common-start.png)

Start with the score of the researcher you could have kept. In the survey’s worked example it scores **90** on a protected endpoint. After two procedures update separate copies, the successors score **70** and **85**. The later procedure has a **15-point relative advantage**, and its absolute contribution is **−5**. Reporting all three scores changes the practical decision about which researcher to deploy. [§13.2 and Figure 14, pp. 69–70](paper/survey.pdf#page=69)

For a claim about recursive origin, intervene one stage earlier. For example, vary whether a conjecturer learns from an improving prover or from a fixed reference prover. Preserve the raw observations and a usable interface. Then compare the resulting conjecturers from a common start. Repeat complete histories to estimate variability in the **learning process**; repeated tests of a single saved artifact estimate variability conditional on that artifact. [Evaluation guide and benchmarks](docs/evaluating-rsi.md) · [Fillable protocol](resources/evaluation-template.json)

### Four hypotheses for the next investigation

| Hypothesis from §12.2 | An experiment that could change our judgment |
| --- | --- |
| The cost of observations changes the value of choosing them well. | Compare investment in acquisition with investment in candidate generation under both high and low observation costs. |
| A method transfers better when its validity conditions travel with it. | Give fresh users the same procedure with relevant conditions, without them, or with cost-matched irrelevant annotations. Measure harmful transfers as well as successes. |
| Tracing dependencies can reduce the cost of a scientific correction. | Compare correction of a source record alone with review of its downstream dependencies. Check against manually traced dependencies and count human effort and useful capabilities retained. |
| The value of widening the editing scope depends on the bottleneck. | Restrict or widen what a researcher can edit. Compare gains, regressions and verification costs when the actual bottleneck sits inside or outside the restricted scope. |

These are proposed tests. Their interpretation depends on defining the population, costs, acceptance criteria and confirmatory evidence before inspecting outcomes. [Design hypotheses, pp. 65–66](paper/survey.pdf#page=65) · [Research agenda, pp. 81–83](paper/survey.pdf#page=81)

## Paper, data and citation

The initial literature review covered work through **2 November 2026**. A targeted update through **3 December 2026** added ten preprints. The 114-page PDF has 16 numbered sections, a reference list and an industry appendix. The ARBOR collection extends beyond the works cited in the manuscript. [Section-by-section guide](docs/reading-guide.md#section-map) · [242 manuscript references as BibTeX](paper/references.bib) · [Interactive bilingual atlas](https://sciaporia.github.io/ai4science-atlas/)

**Cite the survey.** Yu Sun et al. (2026). *Recursive Self-Improvement for Science: A Survey*. [Full 22-author BibTeX entry](paper/survey.bib) · [GitHub citation metadata](CITATION.cff)

**Improve an entry.** Suggest a study, point to a corrected result, or explain which comparison changes the interpretation. Include the source version and a figure, table or section a second reader can check. [Contribution guide](CONTRIBUTING.md) · [Open an issue](https://github.com/YuSun-Work/rsi-for-science/issues/new/choose) · [Editions](https://github.com/YuSun-Work/rsi-for-science/releases)
