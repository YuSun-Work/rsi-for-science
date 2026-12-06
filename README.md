# Recursive Self-Improvement for Science: A Survey

*From Automated Discovery to Learning How to Discover*

Yu Sun and colleagues · 2026 · [中文导读](README.zh-CN.md)

**[Read the survey (PDF)](paper/survey.pdf) · [Explore the ARBOR website](https://sciaporia.github.io/ai4science-atlas/) · [Browse studies by field](resources/atlas-index.md) · [Cite the paper](paper/survey.bib)**

A laboratory uses early battery measurements to choose which fast-charging protocols to test next. Longer experiments confirm how the selected protocols perform. The laboratory has learned something about batteries. **What has it learned about doing research?** To find out, follow its selection rule into the next campaign. Did the laboratory keep a better rule? Did experience also improve the procedure it uses to develop such rules? The survey starts with this distinction and asks what evidence could settle each question. [Battery study](https://doi.org/10.1038/s41586-020-1994-5) · [Reading guide](docs/reading-guide.md)

![Survey Figure 1. Across three studies, observations add to scientific knowledge K. A retained edit changes research capability C. On the recursive path, an earlier edit revises the update procedure U, which guides the next edit.](assets/what-changes.png)

## What the evidence supports

Across life sciences, chemistry, materials science, energy, environmental science, mathematics, and physics, the strongest evidence concerns **scientific outputs** and **feedback that guides the next decision**. Several studies also show that a retained method helps on fresh tasks. Evidence that a researcher’s own earlier changes improved its ability to develop methods is still limited. The five claims in §2 specify the comparison each conclusion requires.

| Claim | What would establish it? |
| --- | --- |
| Scientific output | Verify the prediction, candidate, or proof against its stated scientific target. |
| Feedback use | Trace an observation to a subsequent decision. Vary the feedback to test its influence. |
| Retained capability | Compare the original and revised methods on fresh instances with comparable starting information. |
| Improver gain | Give earlier and later update procedures the same starting researcher and comparable budgets. Measure what each adds relative to that start. |
| Recursive origin | Vary whether an earlier system-generated change enters later method development. Compare what the resulting procedures can teach. |

The **scientific update contract** links an observation and its conditions to a proposed method change, the test used to retain it, the later decision that will reuse it, and an independent test of its value there. The record also works backwards. When a materials team corrects a crystal phase assignment, it can trace which training labels and synthesis recommendations used the earlier interpretation. [§2.2, p. 9](paper/survey.pdf#page=9) · [Evidence comparisons](resources/evidence.md)

## Find your way through the survey

| Reader’s question | Start here |
| --- | --- |
| Where can a research method change? | §§2–3 follow revisions into memory, models, tools, search, and experimental policies. [Framework and mechanisms, pp. 7–13](paper/survey.pdf#page=7) |
| What counts as evidence in my field? | §§4–10 cover the seven domains. §11 follows experiments through physical execution and measurement. §12 compares what transfers across settings. [Section map](docs/reading-guide.md#section-map) · [Selected studies](resources/README.md) |
| How would I test a claim of RSI? | §13 separates a common-start comparison from a test of how the improver acquired its advantage. [Evaluation, p. 68](paper/survey.pdf#page=68) · [Evaluation protocol template](resources/evaluation-template.json) |
| Which research questions remain open? | §§14–16 ask when new evidence is worth its cost, how corrections propagate, and whether learning to choose better questions brings new problems within reach. [Research agenda, p. 81](paper/survey.pdf#page=81) |

One comparison illustrates the stakes. In the AIDE² study, two procedures improved copies of the same starting agent. Across three runs per arm, their mean terminal grades were 0.780 and 0.782. The comparison left their relative advantage unresolved. Section 13 explains why measuring each procedure’s gain from the starting agent and reserving independent evidence for confirmation matter even when the final scores are clear. [AIDE² study](https://arxiv.org/abs/2609.26457v1) · [§13.2, p. 69](paper/survey.pdf#page=69)

## Literature and editions

- **Paper bibliography.** Import all 242 references from the manuscript’s References section into a citation manager. The initial review covered work through 2 November 2026. A targeted update through 3 December added ten preprints. [References (BibTeX)](paper/references.bib)
- **Companion index.** Browse the 137 records in the 7 December 2026 ARBOR snapshot by primary field. Robotics and automated laboratories, and scientific agents, have their own cross-disciplinary branches. The index includes studies beyond the paper’s selection. [Nine-branch index](resources/atlas-index.md)
- **Interactive atlas.** Explore the broader ARBOR collection in English or Chinese, filter by field and year, and follow the connections between studies. [ARBOR website](https://sciaporia.github.io/ai4science-atlas/) · [Website source](https://github.com/SciAporia/ai4science-atlas)

## Citation and contributions

Yu Sun et al. (2026). *Recursive Self-Improvement for Science: A Survey*. The BibTeX entry preserves the full 22-author byline. GitHub’s **Cite this repository** menu also provides the preferred paper citation. [BibTeX](paper/survey.bib) · [Citation metadata](CITATION.cff)

For a correction or a study to add, identify the scientific claim, the primary source, and the comparison that supports it. A figure, table, or section pointer helps readers check the evidence. [Contribution guide](CONTRIBUTING.md)
