# December 2026 reading notes

[Survey companion](../README.md) · [Field guides](../resources/atlas-index.md) · [Compare evidence](evidence-map.md)

The November ARBOR collection held 130 studies. Eleven entries in the December project edition bring that collection to 141. Five of the eleven connect to discussions in the revised survey, and six extend the reading beyond it. The manuscript’s targeted search ended on 3 December. An atlas entry’s publication date, its inclusion in the atlas, and its inclusion in the manuscript are separate events.

## 10 December 2026 manuscript revision

The [revised manuscript](../paper/survey-reviewed.pdf) distinguishes evidence that feedback changed a decision from evidence that it improved an outcome. The public tables for [life sciences](../evidence/chapter5_evidence_matrix.json), [chemistry](../evidence/chapter6_evidence_matrix.json) and [materials](../evidence/chapter7_evidence_matrix.json) specify which claim was assessed. Their filenames retain the chapter numbering used in the underlying evidence records.

The [fillable evaluation protocol](../resources/evaluation-template.json), [worked A-Lab correction record](../resources/alab-report.json) and [materials inheritance template](../resources/materials-inheritance-template.json) accompany the paper. The [main-text bibliography](../paper/references-reviewed.bib) lists the works cited in this edition. The [source and version notes](../evidence/bibliographic_source_notes.json) preserve the checks moved out of the printed references.

The page-by-page companion still opens the [7 December PDF](../paper/survey.pdf) and its [reference library](../paper/references.bib). To cite the revision, use the [current author list and citation](../paper/survey.bib).

## Which experiment would the researcher choose next?

- **Color formulation.** Two optimizers used the same apparatus to match target spectra. Six independent campaigns of 48 rounds each make variation across physical searches visible. Iteration savings depended on the spectrum. Look for the unit over which the comparison repeats. [Color formulation testbed](../resources/fields/chemistry.md#study-color-formulation-testbed)
- **Ocean sampling.** An ensemble’s disagreement can guide a simulated fleet to a promising observation site. For the California Current temperature task with 20 and 50 vehicles, a regular coverage route achieved the lowest mean error. Forecasts can agree in a place where the entire ensemble is wrong. [Adaptive ocean sampling](../resources/fields/earth.md#study-ocean-adaptive-sampling)
- **Electrocatalyst selection.** SPARC changed the influence of each predictor using out-of-fold performance. Eight of eleven selected experiments met the reported overpotential threshold. The earlier campaign supplied the training data, so a concurrent comparison would be needed to isolate the value of the selection rule. [SPARC](../resources/fields/materials.md#study-sparc)

## What did a second task inherit?

- **Physical concepts.** AI-Newton built a theory base across 46 simulated classical-mechanics experiments. Its record makes it possible to ask where a concept was reused and where the procedure for discovering concepts was itself tested. [AI-Newton](../resources/fields/physics.md#study-ai-newton)
- **Robot repairs.** ASPIRE froze a skill library before evaluating it on held-out tasks. Empty-library and learned-library conditions test the contribution of that saved artifact. Independent repetitions of library construction would test the process that produced it. [ASPIRE](../resources/fields/robotics.md#study-aspire)
- **Mathematical conjectures.** A graph of how theorem statements evolved guided proposals for new conjectures. A mathematician preferred the graph-guided proposal in eight of twelve blinded comparisons. A preference for which question to pursue has a different endpoint from a proof that the conjecture holds. [Theorem Evolution Graph](../resources/fields/math.md#study-theorem-evolution-graph)

## Which comparison justifies the claim?

- **Structure recovery.** XCAPE reports recovery on reference diffraction patterns and proposes additional assignments. Keep the recovered references and the new assignments awaiting experimental validation in separate columns when interpreting the result. [XCAPE](../resources/fields/materials.md#study-xcape)
- **Independent confirmation.** Evidence Tree registered a claim before revealing held-out results. Across 150 matched search episodes on Iris, no false confirmations were observed. Low power limits what this experiment can establish about useful discoveries. [Evidence Tree](../resources/fields/agents.md#study-evidence-tree)
- **Search costs.** In a shared program-search environment, rankings changed when the cost unit changed from attempts to computation. A reader can use the study to ask what a nominally equal search budget buys each method. [Program Search Economics](../resources/fields/math.md#study-search-economics)
- **An improver and its history.** AIDE² compares two improvers from a common start. Organon traces when a revised search rule entered use in a run where several components changed. For one study the consequential uncertainty is the difference between arms. For the other it is the difference the observed rule made to that history. [AIDE²](../resources/fields/agents.md#study-aide-squared) · [Organon](../resources/fields/agents.md#study-organon)

## Edition record

| Edition | Coverage |
| --- | --- |
| [First GitHub release](https://github.com/YuSun-Work/rsi-for-science/releases/tag/2026-12-07) | 137 indexed studies from the project snapshot available at publication. Includes the 114-page manuscript and its 242-entry reference library. |
| [Expanded companion](../README.md) | 141 annotated studies and 55 editorial comparisons from the updated December snapshot. Adds the seven-field evidence map, evaluation guide and bilingual structured catalog. The four additional records cover Organon, adaptive ocean sampling, AI-Newton and the color formulation testbed. |
