# How to test a claim of recursive self-improvement

Two procedures each modify a copy of the same researcher. The later procedure produces the stronger successor. Three questions remain. How did each successor perform against its starting point? Would the advantage persist with another starting researcher? Which part of the later procedure’s development gave it that advantage? Each question calls for a different comparison. [Survey §13, p. 68](../paper/survey.pdf#page=68) · [Evidence map across seven domains](evidence-map.md)

[Common-start comparison](#the-common-start-comparison) · [Recursive origin](#testing-the-origin-of-an-improvement) · [Four reported comparisons](#four-reported-comparisons) · [Benchmarks](#choosing-a-benchmark) · [Research hypotheses](#four-hypotheses-to-test)

## The common-start comparison

Suppose a researcher scores **90** on a protected evaluation. An earlier update procedure returns a researcher scoring **70**. A later procedure returns one scoring **85**. Higher is better. These are illustrative scores from the survey.

| Starting researcher | Update procedure | Confirmed score | Change from the start |
| ---: | --- | ---: | ---: |
| 90 | Keep the original researcher | 90 | 0 |
| 90 | Earlier procedure | 70 | −20 |
| 90 | Later procedure | 85 | −5 |

The later procedure gains **15 points relative to the earlier one**. Keeping the original researcher would still yield the best result. Report both changes from the start, the difference between them, and the resources spent producing and confirming each successor. In an empirical study, estimate these quantities over complete runs and report their uncertainty. [Worked example, §13.2, p. 69](../paper/survey.pdf#page=69)

![Illustrative held-out scores. The starting researcher scores 90, the earlier procedure produces 70, and the later one produces 85. Both successors score below their common start.](../assets/common-start.png)

A common start includes the model, tools, interface, persistent memory and initial evidence. Equal starting scores alone leave those features undetermined. Two optimizers might each start at zero reward while one has access to a different library of actions. A claim about transfer across starting researchers needs a declared set of compatible starts, with both procedures evaluated within each one. [§13.2.1, p. 70](../paper/survey.pdf#page=70)

## Testing the origin of an improvement

Consider a conjecturer that proposes training problems for a prover. To find out whether the conjecturer became a better teacher, give its earlier and later versions identical starting provers. After each teacher has spent the same training budget, evaluate its prover on protected theorem families. That comparison measures the difference in teaching ability.

To test **how the conjecturer acquired that ability**, vary the feedback it receives *during its own development*. One history uses outcomes from an evolving prover. Another receives feedback from a frozen reference prover. Preserve compatible interfaces, record differences in available information and cost, and let the two histories make different downstream choices. At the end, evaluate the resulting teachers from the same starting prover. This is a proposed experiment in the survey. [Mathematics, §9.6, p. 49](../paper/survey.pdf#page=49) · [Evaluation design, Figure 14, p. 70](../paper/survey.pdf#page=70)

| Design decision | What the report should make recoverable |
| --- | --- |
| Independent unit | Repeat the process that creates and selects each successor. More attempts by one final prover measure execution variability for that prover. Repeating teacher development measures variability in the method learned. |
| Access to evidence | Record which outcomes each procedure used for proposals, checkpoint selection and stopping. Reserve new evidence for confirmation. |
| Resources | Account for search, computation, observations, elapsed time, human decisions and confirmation. Delayed measurements can validate a choice only after they arrive. |
| Failure and correction | Keep unsuccessful updates, rollbacks, timeouts, and incomplete measurements. Trace which later decisions depend on a result if that result is corrected. |

Use the fillable protocol to specify a new experiment before observing its final outcomes. The A-Lab record illustrates how to extract the evidence available after a study and its correction. [Protocol template](../resources/evaluation-template.json) · [Worked A-Lab record](../resources/alab-report.json) · [Independent runs and confirmation, §§13.4–13.5, p. 71](../paper/survey.pdf#page=71)

## Four reported comparisons

| System | What the authors compared | What the comparison supports |
| --- | --- | --- |
| **AIDE²** | An evolved and a human-engineered outer improver each started with the AIDE47 inner agent. Three 50-step runs per arm gave mean terminal incumbent grades of **0.780 and 0.782**, respectively. | Both arms used a common starting learner. The authors found the difference inconclusive. The private grade also helped select the incumbent. [§3.6, Fig. 7](https://arxiv.org/html/2609.26457v1) |
| **ScienceBuddy** | Across three cycles of harness refinement and model training, whole-system single-attempt test accuracy rose from **42.2% to 73.3%**. The updated model entered later harness refinement. | The study follows a return path and measures a package-level gain. Several components evolved together while the reflector stayed fixed. A separate fixed-model comparison tested the revised harness on validation tasks. [§§4.2–4.3, Figs. 8–9](https://arxiv.org/html/2609.17523v1) |
| **HyperAgents** | On a transfer task, freezing the meta-agent during generation gave median improvement after 50 iterations of **0 for the initial package and 0.630 for transferred packages**, across five reported runs. | The transferred packages can produce better task agents on a fresh domain. Each package included both a task agent and its meta-agent. Equal initial test scores leave component-specific effects unresolved. [§5.2, Fig. 3](https://arxiv.org/html/2603.19461v1) |
| **Organon** | A recorded AHC026 trajectory identifies when search-rule revisions were activated and how later search used them. Other changes were active at the same time. | The log documents the use of a revised procedure. Varying one return path across complete histories would help estimate how much of the result depended on that path. [AHC026 case study](https://arxiv.org/html/2610.33046v1) |

The two ScienceBuddy comparisons answer different questions. The fixed-model comparison in the [evidence map](evidence-map.md#life-sciences-capability) follows the retained instruction-and-skill package onto fresh validation tasks. The three-cycle comparison above follows the system as both model and harness change. [Survey Table 15, p. 65](../paper/survey.pdf#page=65)

## Choosing a benchmark

| Benchmark | What it scores | How it could support a longitudinal test |
| --- | --- | --- |
| **ScienceAgentBench** | Standalone Python programs for 102 scientific tasks, using execution, figure judgments and human rubrics. | Protect a set of tasks during method acquisition. Repeat acquisition to estimate how reliably the inherited method improves later execution. [Benchmark paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f12b4df26344f3be803c06b555252efe-Abstract-Conference.html) |
| **DiscoveryBench** | Agreement between a proposed hypothesis and reference contexts, variables and relationships derived from supplied data. | Log any access to reference-derived rewards during development. Reserve an independent test for a claim about scientific validity. [Benchmark paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0d70af566e69f1dfb687791ecf955e28-Abstract-Conference.html) |
| **PaperBench** | Implementations, execution and reproduced results for 20 ML papers in a fresh reproduction environment. | Keep the rubric and resource budget common. Treat rubric items as nested within papers. Report the agent configuration, since changing it can reverse a model comparison. [Benchmark paper](https://proceedings.mlr.press/v267/starace25a.html) |
| **RSIBench-Data** | A search procedure uses feedback to select data strategies and checkpoints under fixed training and serving infrastructure. | The reported setup reuses a task subset for selection and official evaluation. Reserve unseen audit tasks and repeat whole searches to measure how reliably a procedure learns a useful strategy. [Benchmark paper](https://arxiv.org/abs/2607.25886v1) |

A benchmark’s task, evaluator and budget jointly define the score. Section 13 compares what these resources measure and discusses task exposure, selection and uncertainty. [Survey Table 17, p. 72](../paper/survey.pdf#page=72)

## Four hypotheses to test

These are predictions from §12.2. Their conditions and endpoints can be specified before collecting confirmation evidence.

| Hypothesis | Comparison | Outcome that bears on it |
| --- | --- | --- |
| **H1 · The cost of observations changes the value of choosing them well.** | Cross fixed or learned acquisition with a smaller or larger generator in low- and high-cost measurement settings. | At a fixed deadline, does learned acquisition contribute more than increasing generator size in the high-cost setting? Does its relative advantage grow with cost? |
| **H2 · A method travels better when its validity conditions travel with it.** | Send the same procedure into new settings with no annotation, source-grounded conditions, or irrelevant annotations matched for length and retrieval cost. | Count confirmed useful outcomes and harmful applications within and beyond the stated scope. Track useful coverage so declining every task earns no apparent advantage. |
| **H3 · Dependency records can reduce the cost of correcting a result.** | Compare correcting a source record alone with reviewing the methods and decisions derived from it. Use adjudicated dependencies and unaffected controls. | Count obsolete recommendations on fresh tasks, preserved valid capabilities, recovery time and total correction cost. |
| **H4 · Broader editing helps when the bottleneck lies outside the restricted interface.** | Compare restricted and broad editors under the same search and verification budget. Classify bottlenecks before the final evaluation. | Compare the advantage of broad editing across bottleneck locations. Report absolute gains, failed edits and regressions for both editors. |

The agenda connects these tests to practical choices about measurement delays, finite budgets, and which scientific questions a system learns to ask. [Four hypotheses, pp. 65–66](../paper/survey.pdf#page=65) · [Research agenda, p. 81](../paper/survey.pdf#page=81) · [Survey companion](../README.md)
