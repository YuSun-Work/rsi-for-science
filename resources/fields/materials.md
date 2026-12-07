<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# Materials

[All fields](../atlas-index.md) · [Evidence by claim](../../docs/evidence-map.md) · [Survey §6, p. 25](../../paper/survey.pdf#page=25) · [中文](../zh/fields/materials.md)

**What connects a predicted structure to a measured property?** XCAPE works back from powder diffraction to candidate atomic arrangements whose new assignments await confirmation. SPARC uses earlier measurements to choose both new experiments and measurements to repeat.

| Browse by question | Studies |
| --- | ---: |
| [Where do learned representations and potentials transfer?](#topic-potentials) | 10 |
| [What supports a candidate crystal structure?](#topic-structures) | 4 |
| [How do measurements change a materials campaign?](#topic-measurements) | 3 |

[Read 8 study comparisons](#paired-readings)

![Specimens with the same nominal composition can differ in phase, microstructure and measured properties.](../../assets/fields/materials.png)

<a name="topic-potentials"></a>

## Where do learned representations and potentials transfer?

<a name="study-mattersim"></a>

### MatterSim

2024 · [MatterSim: A Deep Learning Atomistic Model Across Elements, Temperatures and Pressures](https://arxiv.org/abs/2405.04967) · [中文](../zh/fields/materials.md#study-mattersim)

Pretrains an atomistic model on actively selected first-principles calculations for dynamics and thermodynamics across elements, temperatures and pressures, with domain-specific fine-tuning.

- **What carries forward.** A broad pretrained potential, computational training data and adaptable representations.
- **Evidence boundary.** The 2024 preprint covers multiple regimes. Performance on a new phase or chemistry needs separate validation, as does a claim that the procedure for updating the model improved.

Compare with [CHGNet](#compare-chgnet-mattersim) · Related fields · [Physics](physics.md), [Energy](energy.md)

<a name="study-chgnet"></a>

### CHGNet

2023 · [CHGNet as a pretrained universal neural network potential for charge-informed atomistic modelling](https://www.nature.com/articles/s42256-023-00716-3) · [中文](../zh/fields/materials.md#study-chgnet)

Pretrains an atomic potential on Materials Project trajectories and uses magnetic moments to regularize representations, incorporating charge-related information alongside energy, force and stress learning.

- **What carries forward.** A pretrained interatomic potential, atomic representations and charge-related prediction signals.
- **Evidence boundary.** Magnetic-moment regularization is not a full electronic-structure solution; reliability in unfamiliar non-equilibrium environments depends on data coverage, not recursive self-improvement.

Compare with [MatterSim](#compare-chgnet-mattersim) · Related fields · [Physics](physics.md), [Energy](energy.md)

<a name="study-m3gnet"></a>

### M3GNet

2022 · [A universal graph deep learning interatomic potential for the periodic table](https://doi.org/10.1038/s43588-022-00349-3) · [中文](../zh/fields/materials.md#study-m3gnet)

Learns energies, forces and stresses from relaxation data to provide a reusable interatomic potential.

- **What carries forward.** Graph-network potential parameters.
- **Evidence boundary.** Adding DFT data through active learning is proposed as a future extension, not an implemented loop in this account.

Related fields · [Physics](physics.md)

<a name="study-mace"></a>

### MACE

2022 · [MACE: Higher Order Equivariant Message Passing Neural Networks for Fast and Accurate Force Fields](https://papers.neurips.cc/paper_files/paper/2022/hash/4a36c3c51af11ed9f34615b81edb5bbc-Abstract-Conference.html) · [中文](../zh/fields/materials.md#study-mace)

Uses higher-body-order equivariant messages to represent multi-atom interactions with fewer message-passing layers, improving force-field accuracy and efficiency on molecular benchmarks.

- **What carries forward.** Higher-body-order representations, trainable potentials and force predictors.
- **Evidence boundary.** The original architecture differs from later foundation potentials; benchmark advantages do not establish arbitrary chemical coverage or persistent self-improvement.

Compare with [NequIP](#compare-nequip-mace) · Related fields · [Physics](physics.md), [Chemistry](chemistry.md)

<a name="study-nequip"></a>

### NequIP

2022 · [E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials](https://www.nature.com/articles/s41467-022-29939-5) · [中文](../zh/fields/materials.md#study-nequip)

Learns atomic interactions with features equivariant to three-dimensional rotations and reflections, improving data efficiency for interatomic potentials across tested systems.

- **What carries forward.** An equivariant message-passing network and a potential fitted to reference energies and forces.
- **Evidence boundary.** Symmetry constraints do not guarantee accuracy for unfamiliar reactions, long-range interactions or phase stability, and do not show self-rewriting of learning algorithms.

Compare with [SchNet](#compare-schnet-nequip), [MACE](#compare-nequip-mace) · Related fields · [Physics](physics.md), [Chemistry](chemistry.md)

<a name="study-alignn"></a>

### ALIGNN

2021 · [Atomistic Line Graph Neural Network for improved materials property predictions](https://www.nature.com/articles/s41524-021-00650-1) · [中文](../zh/fields/materials.md#study-alignn)

Alternates message passing on atomic graphs and bond-angle line graphs, adding angular geometry to material-property prediction across multiple computational datasets.

- **What carries forward.** Structure representations sensitive to bond lengths and angles, plus property predictors.
- **Evidence boundary.** Improved dataset accuracy still faces unfamiliar structures and reference-label bias; it does not independently demonstrate experimental discovery or recursive self-improvement.

Related fields · [Chemistry](chemistry.md)

<a name="study-megnet"></a>

### MEGNet

2019 · [Graph Networks as a Universal Machine Learning Framework for Molecules and Crystals](https://doi.org/10.1021/acs.chemmater.9b01294) · [中文](../zh/fields/materials.md#study-megnet)

Combines atom, bond and global-state updates for molecules and crystals, and transfers element representations from formation-energy learning to smaller property datasets.

- **What carries forward.** Graph-network weights, element embeddings and transferable property representations.
- **Evidence boundary.** Transfer depends on reference data and target systems; a unified architecture does not imply universal material validity or self-generated experimental validation.

Compare with [CGCNN](#compare-cgcnn-megnet) · Related fields · [Chemistry](chemistry.md)

<a name="study-cgcnn"></a>

### CGCNN

2018 · [Crystal Graph Convolutional Neural Networks for an Accurate and Interpretable Prediction of Material Properties](https://doi.org/10.1103/PhysRevLett.120.145301) · [中文](../zh/fields/materials.md#study-cgcnn)

Represents crystals as atom-and-bond graphs to predict properties such as formation energy and band gap, with local contributions supporting structure–property analysis.

- **What carries forward.** A crystal-graph encoder, property predictors and interpretable local representations.
- **Evidence boundary.** Labels largely come from computations; low prediction error does not establish synthesizability, experimental stability or autonomous improvement.

Compare with [MEGNet](#compare-cgcnn-megnet)

<a name="study-schnet"></a>

### SchNet

2017 · [SchNet: A continuous-filter convolutional neural network for modeling quantum interactions](https://papers.nips.cc/paper_files/paper/2017/hash/303ed4c69846ab36c2904d3ba8573050-Abstract.html) · [中文](../zh/fields/materials.md#study-schnet)

Uses continuous-filter convolutions over atomic identities and geometry to learn quantum interactions, coupling energy predictions and differentiable forces in one representation.

- **What carries forward.** Learned atomic representations, energy predictors and force fields.
- **Evidence boundary.** Benchmark fitting does not guarantee reliability for unseen compositions or reaction paths, nor does deployment automatically update the learning mechanism.

Compare with [Neural potentials](#compare-behler-parrinello-schnet), [NequIP](#compare-schnet-nequip) · Related fields · [Chemistry](chemistry.md), [Physics](physics.md)

<a name="study-behler-parrinello"></a>

### Neural potentials

2007 · [Generalized Neural-Network Representation of High-Dimensional Potential-Energy Surfaces](https://doi.org/10.1103/PhysRevLett.98.146401) · [中文](../zh/fields/materials.md#study-behler-parrinello)

Maps local atomic environments to neural energy contributions and demonstrates a scalable approximation to a first-principles potential-energy surface for silicon.

- **What carries forward.** An atomic-energy model fitted to reference calculations, with forces derived from the potential.
- **Evidence boundary.** Accuracy on silicon does not establish generalization to arbitrary chemistry; fitting a potential is neither discovering a new physical law nor recursive self-improvement.

Compare with [SchNet](#compare-behler-parrinello-schnet) · Related fields · [Physics](physics.md)

<a name="topic-structures"></a>

## What supports a candidate crystal structure?

<a name="study-xcape"></a>

### XCAPE

2026 · [Physics-Guided Crystal Structure Elucidation from Powder X-Ray Diffraction with Universal Machine-Learning Interatomic Potentials](https://arxiv.org/abs/2611.23760v1) · [中文](../zh/fields/materials.md#study-xcape)

Diffraction patterns and a learned interatomic potential guide structure search. The method recovered 71 of 77 references from simulated patterns and all 12 references from experimental patterns.

- **What carries forward.** Candidate coordinates are retained with diffraction fit and energy estimates.
- **Evidence boundary.** The 12 additional proposed assignments await experimental validation. Peak lists alone lack the full profile needed for Rietveld refinement.

Compare with [MatterGen](#compare-mattergen-xcape) · Related fields · [Physics](physics.md)

<a name="study-mattergen"></a>

### MatterGen

2025 · [A generative model for inorganic materials design](https://doi.org/10.1038/s41586-025-08628-5) · [中文](../zh/fields/materials.md#study-mattergen)

Jointly generates atom types, coordinates and lattice parameters under property conditions, connecting generation with materials screening.

- **What carries forward.** Conditional materials-generation model and candidate crystal structures.
- **Evidence boundary.** One of four expert-selected experimental candidates yielded a target-related sample; the predicted ordered structure and measured disordered sample are not identical.

Compare with [DiffCSP](#compare-diffcsp-mattergen), [XCAPE](#compare-mattergen-xcape)

<a name="study-diffcsp"></a>

### DiffCSP

2023 · [Crystal Structure Prediction by Joint Equivariant Diffusion](https://papers.nips.cc/paper_files/paper/2023/hash/38b787fc530d0b31825827e2cc306656-Abstract-Conference.html) · [中文](../zh/fields/materials.md#study-diffcsp)

Jointly diffuses lattice parameters and fractional coordinates conditioned on composition, incorporating periodicity and equivariance into crystal-structure prediction.

- **What carries forward.** A generative structure model and crystal candidates sampled for a given composition.
- **Evidence boundary.** Generated structures require relaxation, stability checks and synthesis validation; distribution learning does not establish an autonomous discovery loop or recursive self-improvement.

Compare with [MatterGen](#compare-diffcsp-mattergen)

<a name="study-gnome"></a>

### GNoME

2023 · [Scaling deep learning for materials discovery](https://doi.org/10.1038/s41586-023-06735-9) · [中文](../zh/fields/materials.md#study-gnome)

Returns DFT results to training and candidate generation; formation-energy MAE decreases from 21 to 11 meV/atom across six active-learning rounds.

- **What carries forward.** New DFT data, updated models and an expanded pool of stable structures.
- **Evidence boundary.** Model, data volume and structure pool evolve together; computational stability is not successful synthesis or physical-property confirmation.

<a name="topic-measurements"></a>

## How do measurements change a materials campaign?

<a name="study-sparc"></a>

### SPARC

2026 · [SPARC: Evidence-guided adaptive model composition for materials discovery](https://arxiv.org/abs/2611.19050v2) · [中文](../zh/fields/materials.md#study-sparc)

Out-of-fold predictions change how much each model influences the next experiment. In an alkaline oxygen-evolution campaign, eight of 11 selected experiments fell below 300 mV overpotential.

- **What carries forward.** Past measurements and predictions on held-out observations inform the next set of model weights.
- **Evidence boundary.** The 125 initial runs and 11 subsequent selections came from different stages. Isolating a benefit from the selection rule would require a concurrent, budget-matched comparison.

Compare with [CAMEO](#compare-cameo-sparc) · Related fields · [Energy](energy.md)

<a name="study-a-lab"></a>

### A-Lab

2023 · [An autonomous laboratory for the accelerated synthesis of inorganic materials](https://doi.org/10.1038/s41586-023-06734-w) · [Author correction](https://doi.org/10.1038/s41586-025-09992-y) · [中文](../zh/fields/materials.md#study-a-lab)

Connects synthesis planning, robotic execution and XRD interpretation; unsuccessful products update reaction records and guide later recipes.

- **What carries forward.** Pairwise reaction records, synthesis recipes and product characterization.
- **Evidence boundary.** The 2026 correction reports 36 confirmed, four inconclusive and 17 not obtained among 57 targets; post hoc manual reanalysis did not inform original decisions.

Related fields · [Robotics and labs](robotics.md)

<a name="study-cameo"></a>

### CAMEO

2020 · [On-the-fly closed-loop materials discovery via Bayesian active learning](https://doi.org/10.1038/s41467-020-19597-w) · [中文](../zh/fields/materials.md#study-cameo)

Actively selects XRD measurements on a pre-synthesized composition library, using phase and property estimates to guide later measurements.

- **What carries forward.** Phase maps, property estimates and active-learning state.
- **Evidence boundary.** Preparation and optical acquisition precede search, optical fitting requires experts, and repeated comparisons are post-collection simulations.

Compare with [SPARC](#compare-cameo-sparc)

## Paired readings

<a name="compare-behler-parrinello-schnet"></a>

### Local atomic representations

[Neural potentials](#study-behler-parrinello) · [SchNet](#study-schnet)

Compare how prescribed local atomic environments and learned geometric descriptors represent the information needed for an energy prediction.

<a name="compare-schnet-nequip"></a>

### Geometry and symmetry

[SchNet](#study-schnet) · [NequIP](#study-nequip)

Examine how continuous geometric filters and equivariant tensor features handle transformations of atomic coordinates.

<a name="compare-nequip-mace"></a>

### Expressivity in equivariant potentials

[NequIP](#study-nequip) · [MACE](#study-mace)

Compare the body order represented in messages and the associated trade-offs in data requirements and computational cost.

<a name="compare-chgnet-mattersim"></a>

### Coverage of foundation potentials

[CHGNet](#study-chgnet) · [MatterSim](#study-mattersim)

Check training coverage, electronic information and temperature or pressure range before transferring a potential to a new regime.

<a name="compare-cgcnn-megnet"></a>

### Graph learning for crystal properties

[CGCNN](#study-cgcnn) · [MEGNet](#study-megnet)

Both learn structure–property mappings. Compare the role of global state and the conditions in which representations are transferred.

<a name="compare-diffcsp-mattergen"></a>

### Crystal generation and validation

[DiffCSP](#study-diffcsp) · [MatterGen](#study-mattergen)

Both propose candidate crystals. Compare conditioning, structural constraints and what downstream stability checks actually establish.

<a name="compare-mattergen-xcape"></a>

### Structures and measurements

[MatterGen](#study-mattergen) · [XCAPE](#study-xcape)

Generating a crystal and inferring one from diffraction call for different kinds of physical validation.

<a name="compare-cameo-sparc"></a>

### Adaptive experiments

[CAMEO](#study-cameo) · [SPARC](#study-sparc)

Both materials campaigns use prior measurements to decide what to measure next.

[Return to the full catalog](../atlas-index.md)
