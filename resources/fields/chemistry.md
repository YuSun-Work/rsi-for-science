<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# Chemistry

[All fields](../atlas-index.md) · [Evidence by claim](../../docs/evidence-map.md) · [Survey §5, p. 20](../../paper/survey.pdf#page=20) · [中文](../zh/fields/chemistry.md)

**When does a measurement change the next chemical decision?** Some studies predict reaction products. Others run experiments and use measured properties to update the predictor. The experimental record can show which measurement changed the next choice.

| Browse by question | Studies |
| --- | ---: |
| [What does a molecular predictor learn?](#topic-prediction) | 6 |
| [How are proposed molecules and routes evaluated?](#topic-molecules) | 5 |
| [Which observations change the next experiment?](#topic-experiments) | 5 |
| [Which parts of a chemical workflow can be reused?](#topic-workflows) | 6 |

[Read 5 study comparisons](#paired-readings)

![A reaction record ties product identification and property measurements to later decisions that rely on them.](../../assets/fields/chemistry.png)

<a name="topic-prediction"></a>

## What does a molecular predictor learn?

<a name="study-unimol"></a>

### Uni-Mol

2023 · [Uni-Mol: A Universal 3D Molecular Representation Learning Framework](https://iclr.cc/virtual/2023/poster/11617) · [中文](../zh/fields/chemistry.md#study-unimol)

Pretrains molecular and protein-pocket models on atom types and coordinates for property, conformation and ligand–pocket distance prediction.

- **What carries forward.** Three-dimensional molecular and protein-pocket representations.
- **Evidence boundary.** Results depend on conformation quality; binding geometry is distinct from measured affinity, selectivity and activity.

Related fields · [Life sciences](bio.md)

<a name="study-chemberta2"></a>

### ChemBERTa-2

2022 · [ChemBERTa-2: Towards Chemical Foundation Models](https://arxiv.org/abs/2209.01712v1) · [中文](../zh/fields/chemistry.md#study-chemberta2)

Encodes canonical SMILES and compares masked-token pretraining with regression over 200 computed RDKit descriptors.

- **What carries forward.** Transferable molecular-representation parameters.
- **Evidence boundary.** Transfer under scaffold splits is task dependent; structure-only inputs leave assay and synthesis context unspecified.

<a name="study-molecular-transformer"></a>

### Molecular Transformer

2019 · [Molecular Transformer: A Model for Uncertainty-Calibrated Chemical Reaction Prediction](https://doi.org/10.1021/acscentsci.9b00576) · [中文](../zh/fields/chemistry.md#study-molecular-transformer)

Frames reactant-to-product mapping as SMILES sequence translation, using attention to predict reaction outcomes and assess prediction confidence.

- **What carries forward.** A reaction predictor, candidate products and confidence estimates for downstream use.
- **Evidence boundary.** A predicted product and its confidence do not specify a complete protocol, yield or laboratory feasibility. Calibration claims should be scoped to the paper’s evaluation data.

Compare with [ChemCrow](#compare-molecular-transformer-chemcrow)

<a name="study-moleculenet"></a>

### MoleculeNet

2018 · [MoleculeNet: a benchmark for molecular machine learning](https://pubs.rsc.org/en/content/articlehtml/2018/sc/c7sc02664a) · [中文](../zh/fields/chemistry.md#study-moleculenet)

Organizes molecular datasets, splitting methods and metrics, with DeepChem implementations, to support comparable evaluation of molecular property predictors.

- **What carries forward.** Standardized data processing, task splits, evaluation metrics and baseline implementations.
- **Evidence boundary.** Filed under its 2018 journal volume; first online publication was in 2017. Performance depends on data scarcity, imbalance and splits, and does not directly establish clinical utility.

Related fields · [Life sciences](bio.md)

<a name="study-mpnn"></a>

### MPNN

2017 · [Neural Message Passing for Quantum Chemistry](https://proceedings.mlr.press/v70/gilmer17a.html) · [中文](../zh/fields/chemistry.md#study-mpnn)

Unifies molecular graph networks through message passing and graph-level readout, learning predictors for quantum-chemical molecular properties.

- **What carries forward.** A message-passing framework, graph-network weights and quantum-property surrogate models.
- **Evidence boundary.** The model approximates properties represented in its quantum-chemistry data. Errors on a molecular benchmark do not establish accuracy across all chemistry, mechanisms or electronic structures.

Compare with [Neural fingerprints](#compare-neural-fingerprints-mpnn) · Related fields · [Materials](materials.md), [Physics](physics.md)

<a name="study-neural-fingerprints"></a>

### Neural fingerprints

2015 · [Convolutional Networks on Graphs for Learning Molecular Fingerprints](https://proceedings.neurips.cc/paper/2015/hash/f9be311e65d81a9ad8150a60844bb94c-Abstract.html) · [中文](../zh/fields/chemistry.md#study-neural-fingerprints)

Replaces discrete operations in fixed molecular fingerprints with differentiable graph convolutions, learning representations for property prediction directly from molecular graphs.

- **What carries forward.** Learned molecular graph representations and jointly trained property predictors.
- **Evidence boundary.** Supervised property gains depend on data and splitting choices. Learned fingerprints are a representation method; benchmark performance alone does not establish synthesis or drug-discovery success.

Compare with [MPNN](#compare-neural-fingerprints-mpnn)

<a name="topic-molecules"></a>

## How are proposed molecules and routes evaluated?

<a name="study-graphaf"></a>

### GraphAF

2020 · [GraphAF: a Flow-based Autoregressive Model for Molecular Graph Generation](https://iclr.cc/virtual_2020/poster_S1esMkHYPr.html) · [中文](../zh/fields/chemistry.md#study-graphaf)

Combines normalizing flows with autoregressive molecular graph generation, adding atoms and bonds with valence checks and supporting reward-directed property optimization.

- **What carries forward.** A graph-generation density model, generation policies and optimized molecular candidates.
- **Evidence boundary.** Valence checks enforce validity under specified graph rules, not synthetic accessibility, stability or safety. Property optimization remains dependent on the chosen reward.

Compare with [GuacaMol](#compare-guacamol-graphaf)

<a name="study-gentrl"></a>

### GENTRL

2019 · [Deep learning enables rapid identification of potent DDR1 kinase inhibitors](https://doi.org/10.1038/s41587-019-0224-x) · [中文](../zh/fields/chemistry.md#study-gentrl)

Uses generative tensorial reinforcement learning to design DDR1 kinase inhibitors, connecting candidate generation with biochemical, cellular and selected animal pharmacokinetic tests.

- **What carries forward.** A target-directed generator, candidate molecules and experimental assay results.
- **Evidence boundary.** This is target-specific preclinical evidence, not clinical efficacy or general drug-discovery competence. A rapid workflow does not establish continual self-improvement of the method.

Related fields · [Life sciences](bio.md)

<a name="study-guacamol"></a>

### GuacaMol

2019 · [GuacaMol: Benchmarking Models for de Novo Molecular Design](https://doi.org/10.1021/acs.jcim.8b00839) · [中文](../zh/fields/chemistry.md#study-guacamol)

Defines distribution-learning and goal-directed tasks for molecular generation, standardizing assessment of validity, novelty, distribution matching and objective optimization.

- **What carries forward.** Public task definitions, scoring functions, baselines and reproducible comparison procedures.
- **Evidence boundary.** Representation validity or high objective scores do not automatically establish synthesizability, measured activity or safety. These metrics are evaluation proxies for generators.

Compare with [GraphAF](#compare-guacamol-graphaf)

<a name="study-neural-retrosynthesis"></a>

### Neural retrosynthesis

2018 · [Planning chemical syntheses with deep neural networks and symbolic AI](https://doi.org/10.1038/nature25978) · [中文](../zh/fields/chemistry.md#study-neural-retrosynthesis)

Guides reaction expansion and filtering with neural networks, using Monte Carlo tree search for multistep retrosynthesis and expert comparison of proposed routes.

- **What carries forward.** Reaction-policy networks, route-search procedures and candidate synthesis plans.
- **Evidence boundary.** Routes judged plausible by experts are not necessarily prospectively validated step by step. Recursive expansion in a search tree is distinct from recursive improvement of the system’s method.

<a name="study-reinvent"></a>

### REINVENT

2017 · [Molecular de-novo design through deep reinforcement learning](https://doi.org/10.1186/s13321-017-0235-x) · [中文](../zh/fields/chemistry.md#study-reinvent)

Applies reward-guided reinforcement learning to a pretrained SMILES generator, steering molecular proposals toward user-defined goals while retaining a chemical prior.

- **What carries forward.** A pretrained prior, a reward-adapted generation policy and candidate molecules.
- **Evidence boundary.** Predicted activity and properties in the reward are optimization proxies. Improving those scores neither experimentally validates the candidates nor shows that the reward itself improved.

<a name="topic-experiments"></a>

## Which observations change the next experiment?

<a name="study-color-formulation-testbed"></a>

### Color formulation testbed

2026 · [A Physical Testbed for Self-Driving Laboratories: Comparing Bayesian and Agentic Optimization in a Minimal Closed-Loop Color Formulation Task](https://arxiv.org/abs/2611.11690v1) · [中文](../zh/fields/chemistry.md#study-color-formulation-testbed)

Two optimizers used the same physical apparatus to match target absorbance spectra. The team ran six independent campaigns, each with 48 rounds of formulation and measurement.

- **What carries forward.** Each measured spectrum and its formulation enter the history used to choose the next mixture.
- **Evidence boundary.** Iteration savings varied by target spectrum. These mixing experiments leave transfer to new chemical reactions untested.

Compare with [ChemOS](#compare-chemos-color-formulation-testbed) · Related fields · [Robotics and labs](robotics.md)

<a name="study-koscher"></a>

### Molecular discovery loop

2023 · [Autonomous, multiproperty-driven molecular discovery: From predictions to measurements and back](https://doi.org/10.1126/science.adi1407) · [中文](../zh/fields/chemistry.md#study-koscher)

Links generation, multistep synthesis, purification and measurement; new measurements retrain property predictors and guide later design.

- **What carries forward.** Experimental measurements, updated property ensembles and uncertainties.
- **Evidence boundary.** Error reductions concern explored scaffold families; a matched frozen-predictor control is absent for isolating retraining’s discovery-efficiency contribution.

Related fields · [Robotics and labs](robotics.md)

<a name="study-bayesian-reaction-optimization"></a>

### Bayesian reaction optimization

2021 · [Bayesian reaction optimization as a tool for chemical synthesis](https://doi.org/10.1038/s41586-021-03213-y) · [中文](../zh/fields/chemistry.md#study-bayesian-reaction-optimization)

Uses Bayesian optimization to choose reaction conditions, combining experimental data and comparisons with chemists to study optimization under limited experimental budgets.

- **What carries forward.** Reaction data, updated surrogate models and condition-selection procedures.
- **Evidence boundary.** Efficient search for a specified reaction objective does not guarantee transfer across reactions. Posterior updates under a fixed Bayesian rule are distinct from learning a new optimizer.

Related fields · [Robotics and labs](robotics.md)

<a name="study-mobile-chemist"></a>

### Mobile chemist

2020 · [A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) · [中文](../zh/fields/chemistry.md#study-mobile-chemist)

Bayesian search guides 688 experiments, identifying photocatalyst formulations with sixfold activity relative to initial formulations within the declared space.

- **What carries forward.** Activity measurements and Bayesian-search state.
- **Evidence boundary.** The result demonstrates chemical benefit under a fixed search method, not recursive improvement of that method.

Compare with [ChemOS](#compare-chemos-mobile-chemist) · Related fields · [Robotics and labs](robotics.md), [Energy](energy.md)

<a name="study-granda"></a>

### Reactivity search

2018 · [Controlling an organic synthesis robot with machine learning to search for new reactivity](https://doi.org/10.1038/s41586-018-0307-8) · [中文](../zh/fields/chemistry.md#study-granda)

Accumulated reaction records refit an LDA predictor to rank untested combinations; NMR and IR support reactivity detection.

- **What carries forward.** Reactivity records and the updated LDA model.
- **Evidence boundary.** Retrospective evaluation is not a frozen-predictor campaign control; a 2019 correction revised the structure and mechanism assigned to compound 22.

Related fields · [Robotics and labs](robotics.md)

<a name="topic-workflows"></a>

## Which parts of a chemical workflow can be reused?

<a name="study-admet-evo"></a>

### ADMET-EvO

2026 · [ADMET-EvO: a self-evolving scientific agent for sustained research across heterogeneous tasks](https://arxiv.org/abs/2609.10121v2) · [中文](../zh/fields/chemistry.md#study-admet-evo)

Uses endpoint contracts for assay context, measurement and evaluation partitions; evidence verdicts guide interventions in data, representations and predictive models.

- **What carries forward.** Predictive recipes and supported, rejected or inconclusive intervention evidence.
- **Evidence boundary.** Reported fitting-time savings concern selected recipes, not end-to-end research cost or gains between successive improvers.

Related fields · [Life sciences](bio.md), [Scientific agents](agents.md)

<a name="study-molrsi"></a>

### MoLRSI

2026 · [MoLRSI: A Recursive Self-Improving AI agent for Molecular Discovery](https://arxiv.org/abs/2610.39714v2) · [中文](../zh/fields/chemistry.md#study-molrsi)

Uses solution, refinement and execution memory to guide predictive workflow search; matched target-search comparisons support transfer of the experience bundle.

- **What carries forward.** Executable configurations, edit outcomes, failure repairs and resource records.
- **Evidence boundary.** Component effects remain coupled; antibacterial datasets heavily share molecules, so these results do not establish transfer to a new compound collection.

Related fields · [Life sciences](bio.md), [Scientific agents](agents.md)

<a name="study-chemcrow"></a>

### ChemCrow

2024 · [Augmenting large language models with chemistry tools](https://doi.org/10.1038/s42256-024-00832-8) · [中文](../zh/fields/chemistry.md#study-chemcrow)

Connects a large language model with specialized chemistry tools for task planning and execution, including demonstrations involving synthesis and molecular discovery.

- **What carries forward.** Tool interfaces, task-execution traces and outputs from chemistry workflows.
- **Evidence boundary.** Tool use and completed demonstrations establish specific workflow capabilities. Transferable self-improvement requires persistent updates and independent testing beyond task completion.

Compare with [Molecular Transformer](#compare-molecular-transformer-chemcrow) · Related fields · [Scientific agents](agents.md), [Robotics and labs](robotics.md)

<a name="study-coscientist"></a>

### Coscientist

2023 · [Autonomous chemical research with large language models](https://doi.org/10.1038/s41586-023-06792-0) · [中文](../zh/fields/chemistry.md#study-coscientist)

Connects instructions and retrieved documentation to laboratory operations as an interface for chemical planning and execution.

- **What carries forward.** Operation plans, documentary context and execution records.
- **Evidence boundary.** Tool orchestration and automated execution alone do not establish retained-capability or improver benefit.

Related fields · [Scientific agents](agents.md), [Robotics and labs](robotics.md)

<a name="study-chemos"></a>

### ChemOS

2020 · [ChemOS: An orchestration software to democratize autonomous discovery](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0229862) · [中文](../zh/fields/chemistry.md#study-chemos)

Connects experimental instruments, optimization algorithms and data management through modular software for remote and distributed discovery workflows at varied autonomy levels.

- **What carries forward.** Orchestration interfaces, experimental records and reusable optimization workflows.
- **Evidence boundary.** The 2020 journal article describes how experimental records reach an optimizer. Each deployment needs an independent check of its scientific endpoint.

Compare with [Mobile chemist](#compare-chemos-mobile-chemist), [Color formulation testbed](#compare-chemos-color-formulation-testbed) · Related fields · [Robotics and labs](robotics.md), [Scientific agents](agents.md), [Materials](materials.md)

<a name="study-chempiler"></a>

### Chempiler

2019 · [Organic synthesis in a modular robotic system driven by a chemical programming language](https://doi.org/10.1126/science.aav2211) · [中文](../zh/fields/chemistry.md#study-chempiler)

Combines procedural chemical instructions with a hardware graph to compile commands for modular devices.

- **What carries forward.** Procedure files specifying reaction, workup, isolation and purification.
- **Evidence boundary.** Procedure reuse depends on hardware and interface compatibility; automated execution does not establish an improved learning process.

Related fields · [Robotics and labs](robotics.md)

## Paired readings

<a name="compare-neural-fingerprints-mpnn"></a>

### Learning molecular graphs

[Neural fingerprints](#study-neural-fingerprints) · [MPNN](#study-mpnn)

Trace how a molecular graph becomes a learned fingerprint or a message-passing representation used for a property prediction.

<a name="compare-molecular-transformer-chemcrow"></a>

### Prediction and tool workflows

[Molecular Transformer](#study-molecular-transformer) · [ChemCrow](#study-chemcrow)

A reaction predictor and an agent coordinating chemistry tools support different decisions. Compare the target of the prediction with the evidence for the executed workflow.

<a name="compare-guacamol-graphaf"></a>

### Generation and evaluation

[GuacaMol](#study-guacamol) · [GraphAF](#study-graphaf)

GuacaMol supplies distribution and optimization criteria against which a molecular generator such as GraphAF can be understood.

<a name="compare-chemos-mobile-chemist"></a>

### Experimental feedback and orchestration

[ChemOS](#study-chemos) · [Mobile chemist](#study-mobile-chemist)

ChemOS describes orchestration across software and instruments. The mobile chemist campaign shows how an experimental measurement feeds a later choice.

<a name="compare-chemos-color-formulation-testbed"></a>

### Physical experiment loops

[ChemOS](#study-chemos) · [Color formulation testbed](#study-color-formulation-testbed)

Both feed physical measurements back into experiment selection. The color testbed also compares two selection rules on the same apparatus.

[Return to the full catalog](../atlas-index.md)
