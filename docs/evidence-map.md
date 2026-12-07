# Evidence across seven scientific domains

An ozone correction reduced error when predictions were averaged over latitude bands. At individual observation locations, the same correction increased error. The question “did the method improve?” has a different answer at each scale. This map follows that question across seven fields and five claims. Each cell opens the observation, comparison, or proposed experiment behind it. [Survey Figure 13, p. 63](../paper/survey.pdf#page=63) · [Ozone study](https://arxiv.org/abs/2610.22555v1)

![Survey Figure 13. Seven fields are compared across scientific output, feedback use, retained capability, improver gain and recursive origin. The tables below give the status, scope and primary source for each cell.](../assets/cross-domain-claims.png)

**Test** means the report directly measured the stated outcome or varied the indicated input. **Trace** means the authors followed a feedback path into a later decision. **Open** identifies a comparison proposed in the survey. A row can draw on several research systems. An open cell describes the evidence needed for that example.

| Domain | Scientific output | Feedback use | Retained capability | Improver gain | Recursive origin |
| --- | --- | --- | --- | --- | --- |
| [Life sciences](../paper/survey.pdf#page=14) | [SAMPLE](#life-sciences-output) | [Assay replay](#life-sciences-feedback) | [ScienceBuddy skills](#life-sciences-capability) | [Skill editors](#life-sciences-gain) | [Skill editing](#life-sciences-origin) |
| [Chemistry](../paper/survey.pdf#page=20) | [Photocatalysis](#chemistry-output) | [Dye selection](#chemistry-feedback) | [MolRSI](#chemistry-capability) | [Workflow editors](#chemistry-gain) | [Workflow repairs](#chemistry-origin) |
| [Materials](../paper/survey.pdf#page=25) | [MatterGen](#materials-output) | [A-Lab](#materials-feedback) | [GNoME](#materials-capability) | [Selection rules](#materials-gain) | [Rule revisions](#materials-origin) |
| [Energy](../paper/survey.pdf#page=33) | [Cell lifetime](#energy-output) | [Battery replay](#energy-feedback) | [GridSFM](#energy-capability) | [Proxy updaters](#energy-gain) | [Proxy repairs](#energy-origin) |
| [Environment](../paper/survey.pdf#page=38) | [Aurora](#environment-output) | [Ocean survey](#environment-feedback) | [Ozone correction](#environment-capability) | [Policy learners](#environment-gain) | [Policy revisions](#environment-origin) |
| [Mathematics](../paper/survey.pdf#page=42) | [AlphaProof](#mathematics-output) | [Tactic states](#mathematics-feedback) | [HyperTree Proof Search](#mathematics-capability) | [Conjecturers](#mathematics-gain) | [Self-play prover](#mathematics-origin) |
| [Physics](../paper/survey.pdf#page=50) | [PDE-FIND](#physics-output) | [Spin readout](#physics-feedback) | [MELVIN](#physics-capability) | [Retention rules](#physics-gain) | [Toolbox edits](#physics-origin) |

## Scientific output

**What scientific result was checked?** The unit of evidence can be a specimen, a measured endpoint, a formal proof, or a trajectory in a simulation. Specify that unit and the conditions under which the result holds.

| Field | Evidence | Reading the comparison |
| --- | --- | --- |
| <a name="life-sciences-output"></a>Life sciences | Test | Four robotic campaigns reported gains in protein thermostability. The measurements establish an improvement in the tested proteins. [SAMPLE](https://doi.org/10.1038/s44286-023-00002-4) |
| <a name="chemistry-output"></a>Chemistry | Test | The selected formulations showed approximately sixfold higher activity than the initial formulations. Independent manual tests supported the activity gain. [Photocatalysis](https://doi.org/10.1038/s41586-020-2442-2) |
| <a name="materials-output"></a>Materials | Test | For a target bulk modulus of 200 GPa, the maximum reported estimate was 169 GPa. The mean was 158 ± 11 GPa across four locations on one pellet. [MatterGen](https://doi.org/10.1038/s41586-025-08628-5) |
| <a name="energy-output"></a>Energy | Test | Long-cycle tests measured lifetimes for nine charging protocols after selection. These measurements establish outcomes for those protocols. [Cell lifetime](https://doi.org/10.1038/s41586-020-1994-5) |
| <a name="environment-output"></a>Environment | Test | The authors evaluated air-quality forecasts against reference analyses. Interpretation depends on the target variable, forecast horizon, and reference used. [Aurora](https://doi.org/10.1038/s41586-025-09005-y) |
| <a name="mathematics-output"></a>Mathematics | Test | Three International Mathematical Olympiad problems were proved in Lean. The formal check applies to the statements encoded in the proof assistant. [AlphaProof](https://doi.org/10.1038/s41586-025-09833-y) |
| <a name="physics-output"></a>Physics | Test | The method recovered the Korteweg–de Vries equation from simulated data. Trajectories at different amplitudes helped distinguish the proposed law from linear advection within the candidate library. [PDE-FIND](https://doi.org/10.1126/sciadv.1602614) |

## Feedback use

**Which later decision used the observation?** A trace connects a particular observation to a decision. A comparison that changes the feedback can additionally test how much the available information affected the outcome. When the comparison is a replay, its result applies to the recorded candidate set.

| Field | Evidence | Reading the comparison |
| --- | --- | --- |
| <a name="life-sciences-feedback"></a>Life sciences | Test | In the Cell Painting replay, shuffling observed labels reduced the number of hits. The comparison tests the value of the feedback supplied to the agent on this task. [Assay replay](https://arxiv.org/html/2603.26177v1) |
| <a name="chemistry-feedback"></a>Chemistry | Trace | Measured molecular properties entered the model used to choose the next screen. The record follows a measurement into a subsequent selection. [Dye selection](https://doi.org/10.1126/science.adi1407) |
| <a name="materials-feedback"></a>Materials | Trace | Phase assignments from product characterization informed subsequent synthesis choices. A published correction later changed some assignments, illustrating why downstream uses need provenance. [Correction](https://doi.org/10.1038/s41586-025-09992-y) [A-Lab](https://doi.org/10.1038/s41586-023-06734-w) |
| <a name="energy-feedback"></a>Energy | Test | Retrospective comparisons substituted early predictions or full lifetime feedback within the measured set. A new physical campaign would test how reliably the policy selects protocols from the larger search space. [Battery replay](https://doi.org/10.1038/s41586-020-1994-5) |
| <a name="environment-feedback"></a>Environment | Trace | On a river-plume survey, salinity observations updated the map used to select the underwater vehicle’s next waypoint. That choice also determined what the vehicle could observe next. [Ocean survey](https://doi.org/10.3389/fmars.2023.1319719) |
| <a name="mathematics-feedback"></a>Mathematics | Test | Removing proof-assistant tactic states from the prompt reduced the proof rate. The comparison tests the value of that diagnostic information during search. [Tactic states](https://arxiv.org/abs/2408.08152v1) |
| <a name="physics-feedback"></a>Physics | Trace | The posterior from the spin readout determined the next probe time. The recorded path connects an observation to the design of the next measurement. [Spin readout](https://doi.org/10.1038/nphys4074) |

## Retained capability

**What did a later investigation inherit?** Find the inherited artifact, the cases held out from development, and the endpoint used on those cases. The survey includes externally trained revisions here. The same artifact can transfer well on one endpoint and poorly on another.

| Field | Evidence | Reading the comparison |
| --- | --- | --- |
| <a name="life-sciences-capability"></a>Life sciences | Test | With a fixed task model, the selected instruction-and-skill package raised first-response accuracy on separate computational validation tasks from 31.1% to 51.1%. [ScienceBuddy skills](https://arxiv.org/html/2609.17523v1) |
| <a name="chemistry-capability"></a>Chemistry | Test | Reusing workflow histories raised area under the precision–recall curve on six endpoints. The endpoints drew largely on the same compound collection, which bounds the transfer claim. [MolRSI](https://arxiv.org/abs/2610.39714v2) |
| <a name="materials-capability"></a>Materials | Test | The learned predictor reduced energy error on held-out crystal structures. That comparison measures prediction on fresh structures under the computational reference. [GNoME](https://doi.org/10.1038/s41586-023-06735-9) |
| <a name="energy-capability"></a>Energy | Test | After fine-tuning on reference-solver scenarios, feasibility classification on the new grid improved from F1 = 0 to 0.99. Matching predicted operating cost alone would have missed the feasibility error. [GridSFM](https://www.microsoft.com/en-us/research/publication/gridsfm-a-foundation-model-for-ac-optimal-power-flow/) |
| <a name="environment-capability"></a>Environment | Test | On held-out years, the revised model reduced zonal-mean ozone RMSE by 23.4% and increased error at individual collocations by 9.6%. Both changes matter when choosing where to reuse it. [Ozone correction](https://arxiv.org/abs/2610.22555v1) |
| <a name="mathematics-capability"></a>Mathematics | Test | After online training, Metamath test pass@8 rose from 55.8% to 65.6%. The statements were excluded from online training. Repeating the training process would estimate variability in the gain. [HyperTree Proof Search](https://proceedings.neurips.cc/paper_files/paper/2022/file/a8901c5e85fb8e1823bbf0f755053672-Paper-Conference.pdf) |
| <a name="physics-capability"></a>Physics | Test | Saving useful optical configurations as primitives accelerated later simulated searches. The study compared ten learning runs with a fixed toolbox and recorded censored discovery times. [MELVIN](https://doi.org/10.1103/PhysRevLett.116.090405) |

## Improver gain

**Did the procedure that develops methods improve?** These are the seven experiments proposed in the figure. Give both update procedures the same starting researcher and compatible resources. After each procedure produces a successor, measure the absolute gain from that start on protected tasks.

| Field | Evidence | Reading the comparison |
| --- | --- | --- |
| <a name="life-sciences-gain"></a>Life sciences | Open | Start two editors with identical skills. Compare the skill sets they produce on separate tasks with matched editing and assessment budgets. |
| <a name="chemistry-gain"></a>Chemistry | Open | Start both editors with the same workflow library. Test the workflows they produce on a prespecified set of fresh tasks. |
| <a name="materials-gain"></a>Materials | Open | Apply each selection procedure to the same starting crystal predictor. Independently evaluate what the resulting predictors learn under comparable acquisition budgets. |
| <a name="energy-gain"></a>Energy | Open | Start with the same lifetime estimator. Compare the updates produced under matched resources against independent full-lifetime measurements. |
| <a name="environment-gain"></a>Environment | Open | Start both learners with the same sampling policy. Assess the scientific value of later observations under equal field budgets. |
| <a name="mathematics-gain"></a>Mathematics | Open | Give earlier and later conjecturers identical starting provers. Compare the provers they train on independent theorem families. |
| <a name="physics-gain"></a>Physics | Open | Give both rules the same optical toolbox. Measure how well each resulting toolbox supports new design searches within a common budget. |

## Recursive origin

**Did an earlier system-generated edit help produce the later improver?** Tracing the return of an earlier edit identifies where to intervene. To estimate its contribution, vary access to that edit while later update procedures are being developed. Test what the resulting procedures teach from a common start.

| Field | Evidence | Reading the comparison |
| --- | --- | --- |
| <a name="life-sciences-origin"></a>Life sciences | Trace | In a separate ScienceBuddy configuration, the updated model helps guide the next round of skill editing. Several components changed during these cycles, leaving open how much the return path contributed. [Skill editing](https://arxiv.org/html/2609.17523v1) |
| <a name="chemistry-origin"></a>Chemistry | Open | Vary whether earlier system-generated workflow repairs are available during editor training. Compare the resulting editors from one starting library. |
| <a name="materials-origin"></a>Materials | Open | Vary access to earlier selection-rule edits during rule development. Compare what the resulting rules add to the same starting predictor. |
| <a name="energy-origin"></a>Energy | Open | Vary access to earlier proxy repairs during updater training. Compare the resulting updaters on fresh evaluation campaigns. |
| <a name="environment-origin"></a>Environment | Open | Vary access to earlier policy edits during learning, then compare what the resulting procedures teach a common starting sampler. |
| <a name="mathematics-origin"></a>Mathematics | Trace | The prover’s results influence which conjectures enter later training. A separate comparison could vary the source of prover feedback while developing the conjecturer. [Self-play prover](https://proceedings.mlr.press/v267/dong25h.html) |
| <a name="physics-origin"></a>Physics | Open | Withhold earlier motif edits from one retention-rule learner. Compare the resulting rules from a common optical toolbox. |

Figure 13 traces two return paths into later method development. Its seven improver-gain cells propose common-start tests. Section 12 also examines a common-start experiment on an ML research benchmark outside those seven rows. The evaluation guide compares that result with three other configurations. [Four reported comparisons](evaluating-rsi.md#four-reported-comparisons) · [All studies by domain](../resources/atlas-index.md) · [Survey companion](../README.md)
