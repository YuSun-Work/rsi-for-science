# Selected readings

[Survey companion](../README.md) · [Full ARBOR index](atlas-index.md) · [Worked evidence notes](evidence.md) · [Evaluation template](evaluation-template.json)

**Start with the battery study if you want to see a complete feedback loop.** Early measurements changed which charging protocols received the next batch of cells. Full lifetime tests then assessed a selection of those protocols. Following the cells from one stage to the next reveals which measurements the researchers could actually use at each decision. [Attia et al., Fig. 4 and Methods](https://doi.org/10.1038/s41586-020-1994-5)

## Read across the seven scientific domains

Each row pairs a section of the [survey](../paper/survey.pdf) with a concrete question and primary sources. The section numbers follow the accompanying PDF.

| Survey section | What to look for | Primary reading |
| --- | --- | --- |
| §4 · Life sciences | Can a representation learned in one dataset recover cell structure in another? Compare the original single-cell model with a zero-shot evaluation that includes simpler baselines. Ask whether a reported result required adapting the model to the target data. | [scGPT](https://doi.org/10.1038/s41592-024-02201-0) · [Kedzierska et al., zero-shot evaluation](https://doi.org/10.1186/s13059-025-03574-x) |
| §5 · Chemistry | Which measurement changed the next choice? In one campaign a mobile robot searched for more active photocatalysts. In another, measured properties entered models that guided subsequent molecular discovery. In each, find the first decision that could use the new observation. | [Burger et al., mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) · [Koscher et al., predictions to measurements and back](https://doi.org/10.1126/science.adi1407) |
| §6 · Materials | What would change a material’s label? GNoME learns from calculated energies. In A-Lab, reanalysis of diffraction data changed which original samples counted as containing the target phase. | [GNoME](https://doi.org/10.1038/s41586-023-06735-9) · [A-Lab](https://doi.org/10.1038/s41586-023-06734-w) · [A-Lab correction](https://doi.org/10.1038/s41586-025-09992-y) |
| §7 · Energy | What does the feedback control? In battery optimization, observations update a model used to choose later tests. In TCV, live measurements drive control actions with trained policy weights held fixed during deployment. | [Battery protocol selection](https://doi.org/10.1038/s41586-020-1994-5) · [TCV plasma control](https://doi.org/10.1038/s41586-021-04301-9) |
| §8 · Environment | Who chooses what gets measured? Aurora is evaluated on specified forecast targets. In a river plume, an underwater vehicle updates its map from salinity readings and uses that map to choose later waypoints. Distinguish field evidence from comparisons run in simulation. | [Aurora](https://doi.org/10.1038/s41586-025-09005-y) · [Adaptive river-plume sampling](https://doi.org/10.3389/fmars.2023.1319719) |
| §9 · Mathematics | What does the checker certify? AlphaGeometry proposes auxiliary constructions that a symbolic engine can use in a derivation. FunSearch uses an evaluator to select candidate programs. Identify the statement or score each accepts and what warrants a claim of mathematical novelty. | [AlphaGeometry](https://doi.org/10.1038/s41586-023-06747-5) · [FunSearch](https://doi.org/10.1038/s41586-023-06924-6) |
| §10 · Physics | Which trajectories distinguish alternative equations? Sparse identification searches a specified function library. In PDE-FIND a single travelling wave can fit competing laws, while observations at different amplitudes discriminate between them. | [SINDy](https://doi.org/10.1073/pnas.1517384113) · [PDE-FIND](https://doi.org/10.1126/sciadv.1602614) |

## Follow the inherited method

- **From a laboratory run to a scientific claim (§11).** Adam generated hypotheses and tested them on a physical platform. Read its result table alongside the discussion of manual validation and prior literature. A hypothesis can receive experimental support even when earlier publications already describe the relationship. [King et al., *The Automation of Science*](https://doi.org/10.1126/science.1165620)
- **From a skill library to a new task (§11).** ASPIRE freezes accumulated repair guidance and evaluates it on held-out robot-programming tasks in simulation. Repeated target evaluations measure how that particular library performs. Independent library-building runs would measure variation in how it was learned. [ASPIRE v2](https://arxiv.org/abs/2607.00272v2)
- **From a stronger agent to a stronger improver (§§12–13).** The AIDE² ignition comparison gives two outer improvers the same starting research agent. HyperAgents carries both a task agent and its meta-agent into the transfer comparison. Compare the unit of inheritance before interpreting either result. [AIDE² v1, §3.6](https://arxiv.org/html/2609.26457v1) · [HyperAgents v1, §5.2](https://arxiv.org/html/2603.19461v1)

## Use the collection

Browse by field in the [141-study ARBOR index](atlas-index.md), or follow a claim through its comparison, evidence and scope in the [worked evidence notes](evidence.md). To design a study, copy the [fillable JSON protocol](evaluation-template.json) and work through its six steps with §13 of the [survey](../paper/survey.pdf). The [A-Lab reporting example](alab-report.json) shows how to record an observed result and its unresolved fields. [December edition notes](../docs/edition-notes.md) connect the eleven additions to specific research questions.
