<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/masthead/research-loop.png">
    <img src="assets/masthead/research-loop.gif" alt="RSI for Science. A pulse follows a conceptual feedback path through knowledge (K), capability (C) and the update procedure (U)." width="100%">
  </picture>
</p>

<h1 align="center">Recursive Self-Improvement for Science: A Survey</h1>

<p align="center"><strong>From automated discovery to learning how to discover</strong></p>

<p align="center">Did the experiment advance scientific knowledge (K), improve a reusable capability (C), or change the procedure that updates that capability (U)?</p>

<p align="center">
  <a href="paper/survey-reviewed.pdf"><img src="assets/navigation/paper.en.svg" alt="Read the survey PDF" height="32"></a>&nbsp;<a href="https://sciaporia.github.io/ai4science-atlas/"><img src="assets/navigation/atlas.en.svg" alt="Open the interactive ARBOR atlas" height="32"></a>
  <a href="paper/survey.bib"><img src="assets/navigation/cite.en.svg" alt="Cite the paper in BibTeX" height="32"></a>&nbsp;<a href="README.zh-CN.md"><img src="assets/navigation/language.en.svg" alt="读中文" height="32"></a>
</p>

**10 December 2026 revision.** [Read the revised manuscript](paper/survey-reviewed.pdf) · [Evidence tables, templates and bibliography](docs/edition-notes.md#10-december-2026-manuscript-revision). Page links in the reading guides refer to the [7 December manuscript](paper/survey.pdf).

<p align="center">
  <strong><a href="#study-directory">Papers&nbsp;by&nbsp;field</a>&nbsp;&nbsp;&nbsp;<a href="#mechanisms">Mechanisms</a> &nbsp; <a href="#evidence">Evidence&nbsp;map</a>&nbsp;&nbsp;&nbsp;<a href="#evaluation">Evaluation</a></strong>
</p>

<p align="center">
  <img src="assets/navigation/scope.en.svg" alt="141 studies, 30 subfields and 35 evidence comparisons" width="348">
</p>

<a name="explore-the-research-by-field"></a>

<!-- BEGIN STUDY DIRECTORY -->

<a name="study-directory"></a>

## Literature by field and subfield

The **141 studies in the ARBOR catalog** are grouped by their primary field. The first seven fields follow the scientific domains of the survey. Two cross-disciplinary collections cover robotics and automated laboratories, and scientific agents. The 7 December manuscript’s [242 references](paper/references.bib) also cover its foundations, methodology and research agenda.

Choose a subfield to jump to its papers. Each full title opens the primary source. The short name opens our notes on what carried forward and how it was tested.

| Field | Subfields |
| --- | --- |
| [Life sciences](#field-bio) | [Protein structure and molecular interactions](#subfield-bio-structures) · [Protein and genome design](#subfield-bio-designs) · [Genomics, cell states and perturbations](#subfield-bio-cell-context) · [Biomedical research agents](#subfield-bio-biomedical-workflows) |
| [Chemistry](#field-chemistry) | [Molecular representations and reaction prediction](#subfield-chemistry-prediction) · [Molecular design and retrosynthesis](#subfield-chemistry-molecules) · [Closed-loop chemical experiments](#subfield-chemistry-experiments) · [Chemical tools and reusable workflows](#subfield-chemistry-workflows) |
| [Materials](#field-materials) | [Property prediction and interatomic potentials](#subfield-materials-potentials) · [Crystal generation and structure determination](#subfield-materials-structures) · [Measurement and experimental selection](#subfield-materials-measurements) |
| [Energy](#field-energy) | [Battery lifetimes and charging protocols](#subfield-energy-batteries) · [Energy materials and device optimization](#subfield-energy-energy-materials) · [Forecasting and physical control](#subfield-energy-forecasts-control) |
| [Earth and climate](#field-earth) | [Weather forecasting](#subfield-earth-weather) · [Uncertainty and Earth-system dynamics](#subfield-earth-uncertainty) · [Adaptive ocean sampling](#subfield-earth-sampling) |
| [Mathematics](#field-math) | [Automated theorem proving](#subfield-math-proof-search) · [Algorithm discovery and program search](#subfield-math-program-search) · [Conjecture generation and selection](#subfield-math-conjectures) |
| [Physics](#field-physics) | [Equation and law discovery](#subfield-physics-equations) · [Neural operators and physical simulators](#subfield-physics-operators) · [Quantum experiment design](#subfield-physics-quantum) |
| [Robotics and labs](#field-robotics) · Cross-disciplinary | [Automated laboratories and scientific decisions](#subfield-robotics-lab-decisions) · [Robot policies and cross-task transfer](#subfield-robotics-robot-policies) · [Policy development and skill acquisition](#subfield-robotics-training-procedures) |
| [Scientific agents](#field-agents) · Cross-disciplinary | [Literature reasoning and hypothesis generation](#subfield-agents-literature-hypotheses) · [Computational research and confirmation](#subfield-agents-research-campaigns) · [Experience, memory and reusable skills](#subfield-agents-skills-memory) · [Self-modification and improver evaluation](#subfield-agents-improvers) |

<a name="field-bio"></a>

### Life sciences

24 studies · [Annotated field guide](resources/fields/bio.md) · [Back to all fields](#study-directory)

<a name="subfield-bio-structures"></a>

#### Protein structure and molecular interactions

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-boltz2"></a>2025 · **[Boltz-2](resources/fields/bio.md#study-boltz2)**<br>[Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction](https://www.biorxiv.org/content/10.1101/2025.06.14.659707v1) | Combines biomolecular structure modeling with binding-affinity prediction, evaluated using assay-derived data and computational benchmarks for molecular design. |
| <a name="paper-alphafold3"></a>2024 · **[AlphaFold 3](resources/fields/bio.md#study-alphafold3)**<br>[Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w) | Predicts structures of biomolecular interactions to inform subsequent experimental decisions. |
| <a name="paper-openfold"></a>2024 · **[OpenFold](resources/fields/bio.md#study-openfold)**<br>[OpenFold: retraining AlphaFold2 yields new insights into its learning mechanisms and capacity for generalization](https://doi.org/10.1038/s41592-024-02272-z) | Provides a trainable open implementation of AlphaFold2 and uses retraining and held-out analyses to study learning mechanisms and generalization across fold classes. |
| <a name="paper-esmfold"></a>2023 · **[ESM-2 / ESMFold](resources/fields/bio.md#study-esmfold)**<br>[Evolutionary-scale prediction of atomic-level protein structure with a language model](https://doi.org/10.1126/science.ade2574) | Learns structural information through large-scale protein language modeling and predicts atomic structures directly, enabling a large metagenomic protein atlas. |
| <a name="paper-alphafold2"></a>2021 · **[AlphaFold 2](resources/fields/bio.md#study-alphafold2)**<br>[Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2) | Jointly processes sequence relationships and geometry in an end-to-end system, demonstrating high accuracy at CASP14 and using confident predictions for self-distillation. |
| <a name="paper-rosettafold"></a>2021 · **[RoseTTAFold](resources/fields/bio.md#study-rosettafold)**<br>[Accurate prediction of protein structures and interactions using a three-track neural network](https://doi.org/10.1126/science.abj8754) | Exchanges information among sequence, pairwise-distance and coordinate tracks, supporting protein and complex prediction as well as experimental structure interpretation. |
| <a name="paper-alphafold1"></a>2020 · **[AlphaFold · CASP13](resources/fields/bio.md#study-alphafold1)**<br>[Improved protein structure prediction using potentials from deep learning](https://doi.org/10.1038/s41586-019-1923-7) | Learns residue-pair distance distributions and turns them into potentials for three-dimensional structure optimization, marking the CASP13 stage of protein prediction. |

<a name="subfield-bio-designs"></a>

#### Protein and genome design

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-evo2"></a>2026 · **[Evo 2](resources/fields/bio.md#study-evo2)**<br>[Genome modelling and design across all domains of life with Evo 2](https://doi.org/10.1038/s41586-026-10176-5) | Supports genome-scale sequence prediction and design as a reusable component of biological decision making. |
| <a name="paper-esm3"></a>2025 · **[ESM3](resources/fields/bio.md#study-esm3)**<br>[Simulating 500 million years of evolution with a language model](https://doi.org/10.1126/science.ads0018) | Models protein sequence, structure and functional conditions jointly, enabling controllable multimodal generation and experimental construction of a fluorescent protein. |
| <a name="paper-virtual-lab"></a>2025 · **[Virtual Lab](resources/fields/bio.md#study-virtual-lab)**<br>[The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) | The study reports experimental assessment of candidates proposed in a multi-agent research workflow. |
| <a name="paper-evo1"></a>2024 · **[Evo](resources/fields/bio.md#study-evo1)**<br>[Sequence modeling and design from molecular to genome scale with Evo](https://doi.org/10.1126/science.ado9336) | A genome-scale model is evaluated on prediction and selected experimental endpoints. |
| <a name="paper-progen"></a>2023 · **[ProGen](resources/fields/bio.md#study-progen)**<br>[Large language models generate functional protein sequences across diverse families](https://doi.org/10.1038/s41587-022-01618-2) | Uses a conditional autoregressive language model to generate protein sequences and experimentally tests function in selected enzyme families. |
| <a name="paper-rfdiffusion"></a>2023 · **[RFdiffusion](resources/fields/bio.md#study-rfdiffusion)**<br>[De novo design of protein structure and function with RFdiffusion](https://doi.org/10.1038/s41586-023-06415-8) | Generates protein structures as candidates for design and experimental screening. |
| <a name="paper-proteinmpnn"></a>2022 · **[ProteinMPNN](resources/fields/bio.md#study-proteinmpnn)**<br>[Robust deep learning-based protein sequence design using ProteinMPNN](https://doi.org/10.1126/science.add2187) | Generates amino-acid sequences conditioned on protein backbones, including multichain and symmetric designs, with structural and functional experimental evaluation. |

<a name="subfield-bio-cell-context"></a>

#### Genomics, cell states and perturbations

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-biodiscoveryagent"></a>2025 · **[BioDiscoveryAgent](resources/fields/bio.md#study-biodiscoveryagent)**<br>[BioDiscoveryAgent: An AI Agent for Designing Genetic Perturbation Experiments](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4252dc94531833029000f85dc5fac792-Abstract-Conference.html) | Studies sequential genetic-perturbation selection by revealing previously measured outcomes from existing datasets. |
| <a name="paper-scfoundation"></a>2024 · **[scFoundation](resources/fields/bio.md#study-scfoundation)**<br>[Large-scale foundation model on single-cell transcriptomics](https://doi.org/10.1038/s41592-024-02305-7) | Trains a foundation model on large-scale single-cell expression data for expression enhancement, cell annotation, drug response and perturbation-related tasks. |
| <a name="paper-scgpt"></a>2024 · **[scGPT](resources/fields/bio.md#study-scgpt)**<br>[scGPT: toward building a foundation model for single-cell multi-omics using generative AI](https://doi.org/10.1038/s41592-024-02201-0) | Provides reusable representations for cell annotation, integration and perturbation prediction. |
| <a name="paper-geneformer"></a>2023 · **[Geneformer](resources/fields/bio.md#study-geneformer)**<br>[Transfer learning enables predictions in network biology](https://doi.org/10.1038/s41586-023-06139-9) | Pretrains on large single-cell transcriptome collections for data-limited network-biology tasks and evaluates selected disease-associated targets in cardiac microtissues. |
| <a name="paper-enformer"></a>2021 · **[Enformer](resources/fields/bio.md#study-enformer)**<br>[Effective gene expression prediction from sequence by integrating long-range interactions](https://doi.org/10.1038/s41592-021-01252-x) | Uses attention to integrate long-range DNA context for expression and genomic-track prediction, supporting analysis of distal regulation and noncoding variants. |
| <a name="paper-scgen"></a>2019 · **[scGen](resources/fields/bio.md#study-scgen)**<br>[scGen predicts single-cell perturbation responses](https://doi.org/10.1038/s41592-019-0494-8) | Uses a variational autoencoder and latent-space arithmetic to predict single-cell perturbation responses and investigate transfer across cell types, studies and species. |

<a name="subfield-bio-biomedical-workflows"></a>

#### Biomedical research agents

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-biomni"></a>2026 · **[Biomni](resources/fields/bio.md#study-biomni)**<br>[Autonomous biomedical research with an artificial intelligence agent](https://doi.org/10.1126/science.adz4351) | Coordinates biomedical tools through retrieval-based planning and code execution. |
| <a name="paper-robin"></a>2026 · **[Robin](resources/fields/bio.md#study-robin)**<br>[A multi-agent system for automating scientific discovery](https://doi.org/10.1038/s41586-026-10652-y) | Agents develop therapeutic hypotheses, human researchers execute experiments, and results inform subsequent investigation. |
| <a name="paper-sciencebuddy"></a>2026 · **[ScienceBuddy](resources/fields/bio.md#study-sciencebuddy)**<br>[ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents](https://arxiv.org/abs/2609.17523v1) | On scientific question-answering and interaction tasks, updating instructions and skills raised validation accuracy from 31.1% to 51.1% with the task model and reflector fixed. |
| <a name="paper-stella"></a>2025 · **[STELLA · v1](resources/fields/bio.md#study-stella)**<br>[STELLA: Self-Evolving LLM Agent for Biomedical Research](https://arxiv.org/abs/2507.02004v1) | Distills successful workflows into reasoning templates and adds generated tools to an expanding library. |

<a name="field-chemistry"></a>

### Chemistry

22 studies · [Annotated field guide](resources/fields/chemistry.md) · [Back to all fields](#study-directory)

<a name="subfield-chemistry-prediction"></a>

#### Molecular representations and reaction prediction

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-unimol"></a>2023 · **[Uni-Mol](resources/fields/chemistry.md#study-unimol)**<br>[Uni-Mol: A Universal 3D Molecular Representation Learning Framework](https://iclr.cc/virtual/2023/poster/11617) | Pretrains molecular and protein-pocket models on atom types and coordinates for property, conformation and ligand–pocket distance prediction. |
| <a name="paper-chemberta2"></a>2022 · **[ChemBERTa-2](resources/fields/chemistry.md#study-chemberta2)**<br>[ChemBERTa-2: Towards Chemical Foundation Models](https://arxiv.org/abs/2209.01712v1) | Encodes canonical SMILES and compares masked-token pretraining with regression over 200 computed RDKit descriptors. |
| <a name="paper-molecular-transformer"></a>2019 · **[Molecular Transformer](resources/fields/chemistry.md#study-molecular-transformer)**<br>[Molecular Transformer: A Model for Uncertainty-Calibrated Chemical Reaction Prediction](https://doi.org/10.1021/acscentsci.9b00576) | Frames reactant-to-product mapping as SMILES sequence translation, using attention to predict reaction outcomes and assess prediction confidence. |
| <a name="paper-moleculenet"></a>2018 · **[MoleculeNet](resources/fields/chemistry.md#study-moleculenet)**<br>[MoleculeNet: a benchmark for molecular machine learning](https://pubs.rsc.org/en/content/articlehtml/2018/sc/c7sc02664a) | Organizes molecular datasets, splitting methods and metrics, with DeepChem implementations, to support comparable evaluation of molecular property predictors. |
| <a name="paper-mpnn"></a>2017 · **[MPNN](resources/fields/chemistry.md#study-mpnn)**<br>[Neural Message Passing for Quantum Chemistry](https://proceedings.mlr.press/v70/gilmer17a.html) | Unifies molecular graph networks through message passing and graph-level readout, learning predictors for quantum-chemical molecular properties. |
| <a name="paper-neural-fingerprints"></a>2015 · **[Neural fingerprints](resources/fields/chemistry.md#study-neural-fingerprints)**<br>[Convolutional Networks on Graphs for Learning Molecular Fingerprints](https://proceedings.neurips.cc/paper/2015/hash/f9be311e65d81a9ad8150a60844bb94c-Abstract.html) | Replaces discrete operations in fixed molecular fingerprints with differentiable graph convolutions, learning representations for property prediction directly from molecular graphs. |

<a name="subfield-chemistry-molecules"></a>

#### Molecular design and retrosynthesis

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-graphaf"></a>2020 · **[GraphAF](resources/fields/chemistry.md#study-graphaf)**<br>[GraphAF: a Flow-based Autoregressive Model for Molecular Graph Generation](https://iclr.cc/virtual_2020/poster_S1esMkHYPr.html) | Combines normalizing flows with autoregressive molecular graph generation, adding atoms and bonds with valence checks and supporting reward-directed property optimization. |
| <a name="paper-gentrl"></a>2019 · **[GENTRL](resources/fields/chemistry.md#study-gentrl)**<br>[Deep learning enables rapid identification of potent DDR1 kinase inhibitors](https://doi.org/10.1038/s41587-019-0224-x) | Uses generative tensorial reinforcement learning to design DDR1 kinase inhibitors, connecting candidate generation with biochemical, cellular and selected animal pharmacokinetic tests. |
| <a name="paper-guacamol"></a>2019 · **[GuacaMol](resources/fields/chemistry.md#study-guacamol)**<br>[GuacaMol: Benchmarking Models for de Novo Molecular Design](https://doi.org/10.1021/acs.jcim.8b00839) | Defines distribution-learning and goal-directed tasks for molecular generation, standardizing assessment of validity, novelty, distribution matching and objective optimization. |
| <a name="paper-neural-retrosynthesis"></a>2018 · **[Neural retrosynthesis](resources/fields/chemistry.md#study-neural-retrosynthesis)**<br>[Planning chemical syntheses with deep neural networks and symbolic AI](https://doi.org/10.1038/nature25978) | Guides reaction expansion and filtering with neural networks, using Monte Carlo tree search for multistep retrosynthesis and expert comparison of proposed routes. |
| <a name="paper-reinvent"></a>2017 · **[REINVENT](resources/fields/chemistry.md#study-reinvent)**<br>[Molecular de-novo design through deep reinforcement learning](https://doi.org/10.1186/s13321-017-0235-x) | Applies reward-guided reinforcement learning to a pretrained SMILES generator, steering molecular proposals toward user-defined goals while retaining a chemical prior. |

<a name="subfield-chemistry-experiments"></a>

#### Closed-loop chemical experiments

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-color-formulation-testbed"></a>2026 · **[Color formulation testbed](resources/fields/chemistry.md#study-color-formulation-testbed)**<br>[A Physical Testbed for Self-Driving Laboratories: Comparing Bayesian and Agentic Optimization in a Minimal Closed-Loop Color Formulation Task](https://arxiv.org/abs/2611.11690v1) | Two optimizers used the same physical apparatus to match target absorbance spectra. The team ran six independent campaigns, each with 48 rounds of formulation and measurement. |
| <a name="paper-koscher"></a>2023 · **[Molecular discovery loop](resources/fields/chemistry.md#study-koscher)**<br>[Autonomous, multiproperty-driven molecular discovery: From predictions to measurements and back](https://doi.org/10.1126/science.adi1407) | Links generation, multistep synthesis, purification and measurement; new measurements retrain property predictors and guide later design. |
| <a name="paper-bayesian-reaction-optimization"></a>2021 · **[Bayesian reaction optimization](resources/fields/chemistry.md#study-bayesian-reaction-optimization)**<br>[Bayesian reaction optimization as a tool for chemical synthesis](https://doi.org/10.1038/s41586-021-03213-y) | Uses Bayesian optimization to choose reaction conditions, combining experimental data and comparisons with chemists to study optimization under limited experimental budgets. |
| <a name="paper-mobile-chemist"></a>2020 · **[Mobile chemist](resources/fields/chemistry.md#study-mobile-chemist)**<br>[A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) | Bayesian search guides 688 experiments, identifying photocatalyst formulations with sixfold activity relative to initial formulations within the declared space. |
| <a name="paper-granda"></a>2018 · **[Reactivity search](resources/fields/chemistry.md#study-granda)**<br>[Controlling an organic synthesis robot with machine learning to search for new reactivity](https://doi.org/10.1038/s41586-018-0307-8) | Accumulated reaction records refit an LDA predictor to rank untested combinations; NMR and IR support reactivity detection. |

<a name="subfield-chemistry-workflows"></a>

#### Chemical tools and reusable workflows

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-admet-evo"></a>2026 · **[ADMET-EvO](resources/fields/chemistry.md#study-admet-evo)**<br>[ADMET-EvO: a self-evolving scientific agent for sustained research across heterogeneous tasks](https://arxiv.org/abs/2609.10121v2) | Uses endpoint contracts for assay context, measurement and evaluation partitions; evidence verdicts guide interventions in data, representations and predictive models. |
| <a name="paper-molrsi"></a>2026 · **[MoLRSI](resources/fields/chemistry.md#study-molrsi)**<br>[MoLRSI: A Recursive Self-Improving AI agent for Molecular Discovery](https://arxiv.org/abs/2610.39714v2) | Uses solution, refinement and execution memory to guide predictive workflow search; matched target-search comparisons support transfer of the experience bundle. |
| <a name="paper-chemcrow"></a>2024 · **[ChemCrow](resources/fields/chemistry.md#study-chemcrow)**<br>[Augmenting large language models with chemistry tools](https://doi.org/10.1038/s42256-024-00832-8) | Connects a large language model with specialized chemistry tools for task planning and execution, including demonstrations involving synthesis and molecular discovery. |
| <a name="paper-coscientist"></a>2023 · **[Coscientist](resources/fields/chemistry.md#study-coscientist)**<br>[Autonomous chemical research with large language models](https://doi.org/10.1038/s41586-023-06792-0) | Connects instructions and retrieved documentation to laboratory operations as an interface for chemical planning and execution. |
| <a name="paper-chemos"></a>2020 · **[ChemOS](resources/fields/chemistry.md#study-chemos)**<br>[ChemOS: An orchestration software to democratize autonomous discovery](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0229862) | Connects experimental instruments, optimization algorithms and data management through modular software for remote and distributed discovery workflows at varied autonomy levels. |
| <a name="paper-chempiler"></a>2019 · **[Chempiler](resources/fields/chemistry.md#study-chempiler)**<br>[Organic synthesis in a modular robotic system driven by a chemical programming language](https://doi.org/10.1126/science.aav2211) | Combines procedural chemical instructions with a hardware graph to compile commands for modular devices. |

<a name="field-materials"></a>

### Materials

17 studies · [Annotated field guide](resources/fields/materials.md) · [Back to all fields](#study-directory)

<a name="subfield-materials-potentials"></a>

#### Property prediction and interatomic potentials

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-mattersim"></a>2024 · **[MatterSim](resources/fields/materials.md#study-mattersim)**<br>[MatterSim: A Deep Learning Atomistic Model Across Elements, Temperatures and Pressures](https://arxiv.org/abs/2405.04967) | Pretrains an atomistic model on actively selected first-principles calculations for dynamics and thermodynamics across elements, temperatures and pressures, with domain-specific fine-tuning. |
| <a name="paper-chgnet"></a>2023 · **[CHGNet](resources/fields/materials.md#study-chgnet)**<br>[CHGNet as a pretrained universal neural network potential for charge-informed atomistic modelling](https://www.nature.com/articles/s42256-023-00716-3) | Pretrains an atomic potential on Materials Project trajectories and uses magnetic moments to regularize representations, incorporating charge-related information alongside energy, force and stress learning. |
| <a name="paper-m3gnet"></a>2022 · **[M3GNet](resources/fields/materials.md#study-m3gnet)**<br>[A universal graph deep learning interatomic potential for the periodic table](https://doi.org/10.1038/s43588-022-00349-3) | Learns energies, forces and stresses from relaxation data to provide a reusable interatomic potential. |
| <a name="paper-mace"></a>2022 · **[MACE](resources/fields/materials.md#study-mace)**<br>[MACE: Higher Order Equivariant Message Passing Neural Networks for Fast and Accurate Force Fields](https://papers.neurips.cc/paper_files/paper/2022/hash/4a36c3c51af11ed9f34615b81edb5bbc-Abstract-Conference.html) | Uses higher-body-order equivariant messages to represent multi-atom interactions with fewer message-passing layers, improving force-field accuracy and efficiency on molecular benchmarks. |
| <a name="paper-nequip"></a>2022 · **[NequIP](resources/fields/materials.md#study-nequip)**<br>[E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials](https://www.nature.com/articles/s41467-022-29939-5) | Learns atomic interactions with features equivariant to three-dimensional rotations and reflections, improving data efficiency for interatomic potentials across tested systems. |
| <a name="paper-alignn"></a>2021 · **[ALIGNN](resources/fields/materials.md#study-alignn)**<br>[Atomistic Line Graph Neural Network for improved materials property predictions](https://www.nature.com/articles/s41524-021-00650-1) | Alternates message passing on atomic graphs and bond-angle line graphs, adding angular geometry to material-property prediction across multiple computational datasets. |
| <a name="paper-megnet"></a>2019 · **[MEGNet](resources/fields/materials.md#study-megnet)**<br>[Graph Networks as a Universal Machine Learning Framework for Molecules and Crystals](https://doi.org/10.1021/acs.chemmater.9b01294) | Combines atom, bond and global-state updates for molecules and crystals, and transfers element representations from formation-energy learning to smaller property datasets. |
| <a name="paper-cgcnn"></a>2018 · **[CGCNN](resources/fields/materials.md#study-cgcnn)**<br>[Crystal Graph Convolutional Neural Networks for an Accurate and Interpretable Prediction of Material Properties](https://doi.org/10.1103/PhysRevLett.120.145301) | Represents crystals as atom-and-bond graphs to predict properties such as formation energy and band gap, with local contributions supporting structure–property analysis. |
| <a name="paper-schnet"></a>2017 · **[SchNet](resources/fields/materials.md#study-schnet)**<br>[SchNet: A continuous-filter convolutional neural network for modeling quantum interactions](https://papers.nips.cc/paper_files/paper/2017/hash/303ed4c69846ab36c2904d3ba8573050-Abstract.html) | Uses continuous-filter convolutions over atomic identities and geometry to learn quantum interactions, coupling energy predictions and differentiable forces in one representation. |
| <a name="paper-behler-parrinello"></a>2007 · **[Neural potentials](resources/fields/materials.md#study-behler-parrinello)**<br>[Generalized Neural-Network Representation of High-Dimensional Potential-Energy Surfaces](https://doi.org/10.1103/PhysRevLett.98.146401) | Maps local atomic environments to neural energy contributions and demonstrates a scalable approximation to a first-principles potential-energy surface for silicon. |

<a name="subfield-materials-structures"></a>

#### Crystal generation and structure determination

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-xcape"></a>2026 · **[XCAPE](resources/fields/materials.md#study-xcape)**<br>[Physics-Guided Crystal Structure Elucidation from Powder X-Ray Diffraction with Universal Machine-Learning Interatomic Potentials](https://arxiv.org/abs/2611.23760v1) | Diffraction patterns and a learned interatomic potential guide structure search. The method recovered 71 of 77 references from simulated patterns and all 12 references from experimental patterns. |
| <a name="paper-mattergen"></a>2025 · **[MatterGen](resources/fields/materials.md#study-mattergen)**<br>[A generative model for inorganic materials design](https://doi.org/10.1038/s41586-025-08628-5) | Jointly generates atom types, coordinates and lattice parameters under property conditions, connecting generation with materials screening. |
| <a name="paper-diffcsp"></a>2023 · **[DiffCSP](resources/fields/materials.md#study-diffcsp)**<br>[Crystal Structure Prediction by Joint Equivariant Diffusion](https://papers.nips.cc/paper_files/paper/2023/hash/38b787fc530d0b31825827e2cc306656-Abstract-Conference.html) | Jointly diffuses lattice parameters and fractional coordinates conditioned on composition, incorporating periodicity and equivariance into crystal-structure prediction. |
| <a name="paper-gnome"></a>2023 · **[GNoME](resources/fields/materials.md#study-gnome)**<br>[Scaling deep learning for materials discovery](https://doi.org/10.1038/s41586-023-06735-9) | Returns DFT results to training and candidate generation; formation-energy MAE decreases from 21 to 11 meV/atom across six active-learning rounds. |

<a name="subfield-materials-measurements"></a>

#### Measurement and experimental selection

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-sparc"></a>2026 · **[SPARC](resources/fields/materials.md#study-sparc)**<br>[SPARC: Evidence-guided adaptive model composition for materials discovery](https://arxiv.org/abs/2611.19050v2) | Out-of-fold predictions change how much each model influences the next experiment. In an alkaline oxygen-evolution campaign, eight of 11 selected experiments fell below 300 mV overpotential. |
| <a name="paper-a-lab"></a>2023 · **[A-Lab](resources/fields/materials.md#study-a-lab)**<br>[An autonomous laboratory for the accelerated synthesis of inorganic materials](https://doi.org/10.1038/s41586-023-06734-w) · [Author correction](https://doi.org/10.1038/s41586-025-09992-y) | Connects synthesis planning, robotic execution and XRD interpretation; unsuccessful products update reaction records and guide later recipes. |
| <a name="paper-cameo"></a>2020 · **[CAMEO](resources/fields/materials.md#study-cameo)**<br>[On-the-fly closed-loop materials discovery via Bayesian active learning](https://doi.org/10.1038/s41467-020-19597-w) | Actively selects XRD measurements on a pre-synthesized composition library, using phase and property estimates to guide later measurements. |

<a name="field-energy"></a>

### Energy

10 studies · [Annotated field guide](resources/fields/energy.md) · [Back to all fields](#study-directory)

<a name="subfield-energy-batteries"></a>

#### Battery lifetimes and charging protocols

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-discovery-learning-battery"></a>2026 · **[Discovery Learning](resources/fields/energy.md#study-discovery-learning-battery)**<br>[Discovery Learning predicts battery cycle life from minimal experiments](https://www.nature.com/articles/s41586-025-09951-7) | Combines active learning, physics-guided features and zero-shot transfer to estimate new battery-design lifetimes from historical designs and limited early-cycle experiments, tested on industrial pouch cells. |
| <a name="paper-battery-optimization"></a>2020 · **[Battery optimization](resources/fields/energy.md#study-battery-optimization)**<br>[Closed-loop optimization of fast-charging protocols for batteries with machine learning](https://doi.org/10.1038/s41586-020-1994-5) | Combines early-life prediction with Bayesian optimization to search fast-charging protocols across four experimental batches. |
| <a name="paper-battery-lifetime"></a>2019 · **[Early battery lifetime](resources/fields/energy.md#study-battery-lifetime)**<br>[Data-driven prediction of battery cycle life before capacity degradation](https://www.nature.com/articles/s41560-019-0356-8) | Extracts degradation-related signals from early-cycle voltage curves to predict cycle life before visible capacity loss, offering a route to shorten battery evaluation. |

<a name="subfield-energy-energy-materials"></a>

#### Energy materials and device optimization

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-clio"></a>2022 · **[Clio](resources/fields/energy.md#study-clio)**<br>[Autonomous optimization of non-aqueous Li-ion battery electrolytes via robotic experimentation and machine learning coupling](https://doi.org/10.1038/s41467-022-32938-1) | Couples robotic conductivity measurements to Dragonfly Bayesian optimization, completing 42 evaluations in two work-days. |
| <a name="paper-oc22"></a>2022 · **[Open Catalyst 2022](resources/fields/energy.md#study-oc22)**<br>[The Open Catalyst 2022 (OC22) Dataset and Challenges for Oxide Electrocatalysts](https://arxiv.org/abs/2206.08917) | Extends open catalysis evaluation to oxide electrocatalysts, defining total-energy, force and structure tasks from DFT calculations of oxide surfaces and adsorbates. |
| <a name="paper-oc20"></a>2021 · **[Open Catalyst 2020](resources/fields/energy.md#study-oc20)**<br>[Open Catalyst 2020 (OC20) Dataset and Community Challenges](https://doi.org/10.1021/acscatal.0c04525) | Builds open tasks from large-scale DFT relaxations of adsorbates on catalyst surfaces, evaluating energies, forces and relaxed structures with explicit generalization splits. |
| <a name="paper-ada-lab"></a>2020 · **[Ada thin-film lab](resources/fields/energy.md#study-ada-lab)**<br>[Self-driving laboratory for accelerated discovery of thin-film materials](https://doi.org/10.1126/sciadv.aaz8867) | Closes a loop between robotic thin-film fabrication, characterization and experiment selection to optimize organic hole-transport materials relevant to photovoltaic devices. |

<a name="subfield-energy-forecasts-control"></a>

#### Forecasting and physical control

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-windfm"></a>2025 · **[WindFM](resources/fields/energy.md#study-windfm)**<br>[WindFM: An Open-Source Foundation Model for Zero-Shot Wind Power Forecasting](https://arxiv.org/abs/2509.06311v1) | Pretrains on large-scale wind-site data and evaluates probabilistic wind-power forecasting on unseen and out-of-distribution sites. |
| <a name="paper-timesfm"></a>2024 · **[TimesFM](resources/fields/energy.md#study-timesfm)**<br>[A decoder-only foundation model for time-series forecasting](https://proceedings.mlr.press/v235/das24c.html) | Provides reusable time-series forecasting capability for electricity data and downstream energy tasks. |
| <a name="paper-tcv"></a>2022 · **[TCV plasma control](resources/fields/energy.md#study-tcv)**<br>[Magnetic control of tokamak plasmas through deep reinforcement learning](https://doi.org/10.1038/s41586-021-04301-9) | Trains a plasma-control policy in simulation and deploys it on the TCV tokamak, demonstrating physical control capability. |

<a name="field-earth"></a>

### Earth and climate

12 studies · [Annotated field guide](resources/fields/earth.md) · [Back to all fields](#study-directory)

<a name="subfield-earth-weather"></a>

#### Weather forecasting

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-aardvark"></a>2025 · **[Aardvark Weather](resources/fields/earth.md#study-aardvark)**<br>[End-to-end data-driven weather prediction](https://www.nature.com/articles/s41586-025-08897-0) | Learns an end-to-end route from observations to global gridded and station forecasts, reducing reliance on conventional numerical-forecast products at deployment. |
| <a name="paper-climax"></a>2023 · **[ClimaX](resources/fields/earth.md#study-climax)**<br>[ClimaX: A foundation model for weather and climate](https://proceedings.mlr.press/v202/nguyen23a.html) | Pretrains on climate-simulation data with variable-aware encoding and aggregation, then fine-tunes across weather and climate tasks with differing variables and grids. |
| <a name="paper-fuxi"></a>2023 · **[FuXi](resources/fields/earth.md#study-fuxi)**<br>[FuXi: a cascade machine learning forecasting system for 15-day global weather forecast](https://www.nature.com/articles/s41612-023-00512-1) | Cascades models for successive forecast horizons to reduce error accumulation over fifteen days and explores perturbation-based ensembles for uncertainty estimation. |
| <a name="paper-graphcast"></a>2023 · **[GraphCast](resources/fields/earth.md#study-graphcast)**<br>[Learning skillful medium-range global weather forecasting](https://doi.org/10.1126/science.adi2336) | Learns global atmospheric evolution on a multiscale graph mesh, generating high-resolution ten-day forecasts from reanalysis states and evaluating multiple variables and events. |
| <a name="paper-pangu-weather"></a>2023 · **[Pangu-Weather](resources/fields/earth.md#study-pangu-weather)**<br>[Accurate medium-range global weather forecasting with 3D neural networks](https://www.nature.com/articles/s41586-023-06185-3) | Uses a three-dimensional Earth-specific network for atmospheric states and hierarchical temporal aggregation to reduce rollout error in high-resolution medium-range forecasting. |
| <a name="paper-earthformer"></a>2022 · **[Earthformer](resources/fields/earth.md#study-earthformer)**<br>[Earthformer: Exploring Space-Time Transformers for Earth System Forecasting](https://papers.nips.cc/paper_files/paper/2022/hash/a2affd71d15e8fedffe18d0219f4837a-Abstract-Conference.html) | Combines attention within space–time cuboids with global vectors, testing a spatiotemporal Transformer on precipitation nowcasting and ENSO forecasting. |
| <a name="paper-fourcastnet"></a>2022 · **[FourCastNet](resources/fields/earth.md#study-fourcastnet)**<br>[FourCastNet: A Global Data-driven High-resolution Weather Model using Adaptive Fourier Neural Operators](https://arxiv.org/abs/2202.11214) | Applies adaptive Fourier neural operators to high-resolution global short- and medium-range weather prediction, enabling rapid multi-day forecasts and large ensembles. |

<a name="subfield-earth-uncertainty"></a>

#### Uncertainty and Earth-system dynamics

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-aurora"></a>2025 · **[Aurora](resources/fields/earth.md#study-aurora)**<br>[A foundation model for the Earth system](https://doi.org/10.1038/s41586-025-09005-y) | Adapts a pretrained Earth-system model to multiple forecasting tasks, demonstrating reusable atmospheric prediction. |
| <a name="paper-gencast"></a>2024 · **[GenCast](resources/fields/earth.md#study-gencast)**<br>[Probabilistic weather forecasting with machine learning](https://doi.org/10.1038/s41586-024-08252-9) | Generates multiple global weather trajectories, extending medium-range prediction to fifteen-day probabilistic ensembles evaluated with distribution- and event-related metrics. |
| <a name="paper-neuralgcm"></a>2024 · **[NeuralGCM](resources/fields/earth.md#study-neuralgcm)**<br>[Neural general circulation models for weather and climate](https://doi.org/10.1038/s41586-024-07744-y) | Combines physical dynamics with learned parameterizations for conditional weather and climate simulation. |

<a name="subfield-earth-sampling"></a>

#### Adaptive ocean sampling

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-ocean-adaptive-sampling"></a>2026 · **[Adaptive ocean sampling](resources/fields/earth.md#study-ocean-adaptive-sampling)**<br>[Closed-Loop Adaptive Sampling on a Generative Ocean Model](https://arxiv.org/abs/2611.05776v1) | In simulations based on reanalyses of two ocean regions, ensemble spread guides sampling. Each new measurement then updates the estimated ocean state. |
| <a name="paper-adaptive-auv"></a>2024 · **[Adaptive AUV](resources/fields/earth.md#study-adaptive-auv)**<br>[Efficient 3D real-time adaptive AUV sampling of a river plume front](https://doi.org/10.3389/fmars.2023.1319719) | Combines an ocean-model spatial prior with in-situ salinity measurements, selecting later waypoints by an uncertainty criterion. |

<a name="field-math"></a>

### Mathematics

13 studies · [Annotated field guide](resources/fields/math.md) · [Back to all fields](#study-directory)

<a name="subfield-math-proof-search"></a>

#### Automated theorem proving

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-alphageometry2"></a>2025 · **[AlphaGeometry2](resources/fields/math.md#study-alphageometry2)**<br>[Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2](https://arxiv.org/abs/2502.03544) | Expands the geometry language and symbolic engine, uses a language model to propose auxiliary constructions, and shares knowledge across search trees to broaden Olympiad geometry coverage. |
| <a name="paper-alphaproof"></a>2025 · **[AlphaProof](resources/fields/math.md#study-alphaproof)**<br>[Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y) | Trains a formal prover with reinforcement learning in Lean and adapts at test time using variants of target problems. The paper analyzes performance on the 2024 IMO problems. |
| <a name="paper-deepseek-prover-v2"></a>2025 · **[DeepSeek-Prover-V2](resources/fields/math.md#study-deepseek-prover-v2)**<br>[DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801) | Decomposes difficult proofs into formal subgoals, using synthetic proofs for cold-start training and verification rewards for reinforcement learning to connect high-level reasoning with Lean execution. |
| <a name="paper-alphageometry"></a>2024 · **[AlphaGeometry](resources/fields/math.md#study-alphageometry)**<br>[Solving olympiad geometry without human demonstrations](https://doi.org/10.1038/s41586-023-06747-5) | Learns auxiliary constructions from synthetic theorems and proofs, with symbolic deduction constraining geometry solutions. |
| <a name="paper-deepseek-prover"></a>2024 · **[DeepSeek-Prover](resources/fields/math.md#study-deepseek-prover)**<br>[DeepSeek-Prover: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/abs/2405.14333) | Builds large synthetic Lean datasets through autoformalization, filtering and proof generation, then iteratively trains models to improve automated formal proving. |
| <a name="paper-lean-copilot"></a>2024 · **[Lean Copilot](resources/fields/math.md#study-lean-copilot)**<br>[Lean Copilot: Large Language Models as Copilots for Theorem Proving in Lean](https://arxiv.org/abs/2404.12534) | Integrates model inference into Lean workflows for tactic suggestions, goal completion and premise selection, with mathematicians choosing and correcting steps. |
| <a name="paper-leandojo"></a>2023 · **[LeanDojo](resources/fields/math.md#study-leandojo)**<br>[LeanDojo: Theorem Proving with Retrieval-Augmented Language Models](https://arxiv.org/abs/2306.15626) | Provides data and tools for interacting with Lean. ReProver retrieves relevant premises to generate tactics, with benchmark splits that test generalization to unseen premises. |
| <a name="paper-deepmath"></a>2016 · **[DeepMath](resources/fields/math.md#study-deepmath)**<br>[DeepMath - Deep Sequence Models for Premise Selection](https://arxiv.org/abs/1606.04442) | Deep sequence models select relevant premises from a large theorem library, helping an automated theorem prover search for proofs in formalized Mizar mathematics. |

<a name="subfield-math-program-search"></a>

#### Algorithm discovery and program search

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-search-economics"></a>2026 · **[Program Search Economics](resources/fields/math.md#study-search-economics)**<br>[The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve](https://arxiv.org/abs/2612.04951v1) | Seven program-search methods ran in a shared environment. Their rankings changed when the budget counted computation instead of attempts. |
| <a name="paper-funsearch"></a>2024 · **[FunSearch](resources/fields/math.md#study-funsearch)**<br>[Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) | Combines language models with program search, retaining executable programs to discover mathematical constructions. |
| <a name="paper-alphadev"></a>2023 · **[AlphaDev](resources/fields/math.md#study-alphadev)**<br>[Faster sorting algorithms discovered using deep reinforcement learning](https://doi.org/10.1038/s41586-023-06004-9) | Discovers sorting routines through deep reinforcement learning, with results incorporated into a software library. |
| <a name="paper-alphatensor"></a>2022 · **[AlphaTensor](resources/fields/math.md#study-alphatensor)**<br>[Discovering faster matrix multiplication algorithms with reinforcement learning](https://doi.org/10.1038/s41586-022-05172-4) | Uses reinforcement learning to search tensor decompositions for matrix multiplication, producing algebraically checkable algorithms. |

<a name="subfield-math-conjectures"></a>

#### Conjecture generation and selection

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-theorem-evolution-graph"></a>2026 · **[Theorem Evolution Graph](resources/fields/math.md#study-theorem-evolution-graph)**<br>[Guiding AI Agents to Generate Conjectures by Encoding How Theorems Build on One Another](https://arxiv.org/abs/2611.19108v1) | The search traces changes in theorem hypotheses and conclusions across papers, then proposes conjectures. A mathematician preferred the graph-guided proposal in eight of 12 blinded comparisons. |

<a name="field-physics"></a>

### Physics

12 studies · [Annotated field guide](resources/fields/physics.md) · [Back to all fields](#study-directory)

<a name="subfield-physics-equations"></a>

#### Equation and law discovery

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-ai-newton"></a>2026 · **[AI-Newton](resources/fields/physics.md#study-ai-newton)**<br>[AI-Newton: A concept-driven physical law discovery system without prior physical knowledge](https://doi.org/10.1103/dvvc-4rsr) | Across 46 simulated mechanics experiments, the system formed reusable concepts and extended candidate relations to additional settings. It recovered known laws including Newton’s second law and energy conservation. |
| <a name="paper-ai-feynman"></a>2020 · **[AI Feynman](resources/fields/physics.md#study-ai-feynman)**<br>[AI Feynman: A physics-inspired method for symbolic regression](https://doi.org/10.1126/sciadv.aay2631) | Uses physics-inspired structural assumptions for symbolic regression and recovery of analytic relations from data. |
| <a name="paper-ai-physicist"></a>2019 · **[AI Physicist](resources/fields/physics.md#study-ai-physicist)**<br>[Toward an artificial intelligence physicist for unsupervised learning](https://doi.org/10.1103/PhysRevE.100.033311) | Stores, unifies, and reuses theories in a theory hub across toy environments. |
| <a name="paper-sindy"></a>2016 · **[SINDy](resources/fields/physics.md#study-sindy)**<br>[Discovering governing equations from data by sparse identification of nonlinear dynamical systems](https://doi.org/10.1073/pnas.1517384113) | Recovers governing equations of nonlinear dynamical systems through sparse identification in a specified function space. |

<a name="subfield-physics-operators"></a>

#### Neural operators and physical simulators

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-pdebench"></a>2022 · **[PDEBench](resources/fields/physics.md#study-pdebench)**<br>[PDEBench: An Extensive Benchmark for Scientific Machine Learning](https://papers.nips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html) | Provides PDE datasets, generation code, baselines and metrics for reproducible comparisons across equations, parameters, and forward or inverse scientific-learning tasks. |
| <a name="paper-deeponet"></a>2021 · **[DeepONet](resources/fields/physics.md#study-deeponet)**<br>[Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators](https://www.nature.com/articles/s42256-021-00302-5) | Combines a branch network for sampled input functions with a trunk network for query locations, learning nonlinear operators across different input functions. |
| <a name="paper-fno"></a>2020 · **[Fourier Neural Operator](resources/fields/physics.md#study-fno)**<br>[Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895) | Parameterizes integral kernels in Fourier space to learn mappings from input functions to PDE solutions, evaluating resolution transfer on Burgers, Darcy and Navier–Stokes tasks. |
| <a name="paper-gns"></a>2020 · **[Graph Network Simulator](resources/fields/physics.md#study-gns)**<br>[Learning to Simulate Complex Physics with Graph Networks](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html) | Models particle systems as graphs and learns dynamics for fluids, rigid bodies and deformable objects, using training noise to improve rollout behavior. |
| <a name="paper-pinn"></a>2019 · **[PINNs](resources/fields/physics.md#study-pinn)**<br>[Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045) | Combines known PDE residuals, boundary conditions and observations in the training loss to solve forward problems and infer parameters in inverse problems. |
| <a name="paper-deep-potential"></a>2018 · **[Deep Potential MD](resources/fields/physics.md#study-deep-potential)**<br>[Deep Potential Molecular Dynamics: A Scalable Model with the Accuracy of Quantum Mechanics](https://doi.org/10.1103/PhysRevLett.120.143001) | Approximates first-principles potential energies with symmetry-preserving local neural networks, connecting quantum reference calculations to more scalable atomistic dynamics. |

<a name="subfield-physics-quantum"></a>

#### Quantum experiment design

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-pytheus"></a>2023 · **[PyTheus](resources/fields/physics.md#study-pytheus)**<br>[Digital Discovery of 100 diverse Quantum Experiments with PyTheus](https://doi.org/10.22331/q-2023-12-12-1204) | Produces quantum-optics experimental designs through graph-based representations and search. |
| <a name="paper-melvin"></a>2016 · **[MELVIN](resources/fields/physics.md#study-melvin)**<br>[Automated Search for new Quantum Experiments](https://doi.org/10.1103/PhysRevLett.116.090405) | Retains solutions to simpler quantum experiments to accelerate searches for more complex experimental designs. |

<a name="field-robotics"></a>

### Robotics and labs

15 studies · [Annotated field guide](resources/fields/robotics.md) · [Back to all fields](#study-directory)

<a name="subfield-robotics-lab-decisions"></a>

#### Automated laboratories and scientific decisions

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-eve"></a>2015 · **[Eve](resources/fields/robotics.md#study-eve)**<br>[Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) | Integrates automated screening, confirmation experiments and computational models in the Eve platform, using results to plan subsequent tests for neglected-tropical-disease drug repositioning. |
| <a name="paper-robot-scientist"></a>2009 · **[Robot Scientist · Adam](resources/fields/robotics.md#study-robot-scientist)**<br>[The Automation of Science](https://doi.org/10.1126/science.1165620) | Connects hypothesis generation, experiment selection, physical execution, and hypothesis elimination in yeast functional genomics. |
| <a name="paper-robot-scientist-2004"></a>2004 · **[Robot Scientist · 2004](resources/fields/robotics.md#study-robot-scientist-2004)**<br>[Functional genomic hypothesis generation and experimentation by a robot scientist](https://www.nature.com/articles/nature02236) | Combines logical reasoning and robotic experimentation in yeast functional genomics: propose gene-function hypotheses, select growth experiments, read results and revise hypotheses. |

<a name="subfield-robotics-robot-policies"></a>

#### Robot policies and cross-task transfer

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-autort"></a>2024 · **[AutoRT](resources/fields/robotics.md#study-autort)**<br>[AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents](https://arxiv.org/abs/2401.12963) | Uses vision-language models for scene understanding and language models for task proposals, coordinating robot fleets to collect manipulation data through autonomous policies and teleoperation. |
| <a name="paper-octo"></a>2024 · **[Octo](resources/fields/robotics.md#study-octo)**<br>[Octo: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213) | Trains an open generalist policy on Open X-Embodiment trajectories, conditions tasks on language or goal images, and fine-tunes to new sensors and action spaces. |
| <a name="paper-pi0"></a>2024 · **[π₀](resources/fields/robotics.md#study-pi0)**<br>[π₀: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164v1) | Adds flow-matching action generation to a pretrained vision-language model, learning continuous action sequences and exploring pretraining and fine-tuning across manipulation tasks. |
| <a name="paper-aloha"></a>2023 · **[ALOHA / ACT](resources/fields/robotics.md#study-aloha)**<br>[Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705) | Builds a low-cost bimanual teleoperation platform and uses Action Chunking with Transformers to learn fine manipulation from human demonstrations, reducing compounding errors during execution. |
| <a name="paper-open-x-embodiment"></a>2023 · **[Open X-Embodiment](resources/fields/robotics.md#study-open-x-embodiment)**<br>[Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864) | Standardizes manipulation data across institutions and robot embodiments, trains RT-X models and studies whether pooled data improves cross-robot skill transfer. |
| <a name="paper-robocat"></a>2023 · **[RoboCat](resources/fields/robotics.md#study-robocat)**<br>[RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation](https://arxiv.org/abs/2306.11706v2) | Retrains on demonstrations and self-collected episodes, feeding generated experience back into a generalist manipulation policy. |
| <a name="paper-rt2"></a>2023 · **[RT-2](resources/fields/robotics.md#study-rt2)**<br>[RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818) | Encodes actions as tokens and co-fine-tunes vision-language models with robot trajectories, transferring semantic knowledge from web pretraining to control in tested tasks. |
| <a name="paper-rt1"></a>2022 · **[RT-1](resources/fields/robotics.md#study-rt1)**<br>[RT-1: Robotics Transformer for Real-World Control at Scale](https://arxiv.org/abs/2212.06817) | Maps visual observations and natural-language instructions to robot actions using a shared Transformer policy trained on diverse real-world robot tasks. |

<a name="subfield-robotics-training-procedures"></a>

#### Policy development and skill acquisition

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-aspire"></a>2026 · **[ASPIRE](resources/fields/robotics.md#study-aspire)**<br>[ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272v2) | The agent records validated repairs in a skill library. On held-out LIBERO-Pro Long tasks, a frozen library from 90 source tasks raised mean success from 4.7% with an empty library to 30.5%. |
| <a name="paper-enpire"></a>2026 · **[ENPIRE](resources/fields/robotics.md#study-enpire)**<br>[ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980v2) | First constructs safety, reset, and verification procedures with human feedback; then freezes the interface while agents edit policy-development code and hyperparameters. |
| <a name="paper-dreureka"></a>2024 · **[DrEureka](resources/fields/robotics.md#study-dreureka)**<br>[DrEureka: Language Model Guided Sim-To-Real Transfer](https://arxiv.org/abs/2406.01967v1) | Searches reward and domain-randomization configurations for language-model-guided sim-to-real transfer. |
| <a name="paper-eureka"></a>2024 · **[Eureka](resources/fields/robotics.md#study-eureka)**<br>[Eureka: Human-Level Reward Design via Coding Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2024/hash/70c26937fbf3d4600b69a129031b66ec-Abstract-Conference.html) | Revises reward code using task fitness and reward-component feedback; policy training then consumes the generated rewards. |

<a name="field-agents"></a>

### Scientific agents

16 studies · [Annotated field guide](resources/fields/agents.md) · [Back to all fields](#study-directory)

<a name="subfield-agents-literature-hypotheses"></a>

#### Literature reasoning and hypothesis generation

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-ai-co-scientist"></a>2025 · **[AI co-scientist](resources/fields/agents.md#study-ai-co-scientist)**<br>[Towards an AI co-scientist](https://arxiv.org/abs/2502.18864v1) | Agents generate, debate and rank hypotheses against researcher-provided goals. The authors report experimental follow-up on selected hypotheses. |
| <a name="paper-paperqa2"></a>2024 · **[PaperQA2](resources/fields/agents.md#study-paperqa2)**<br>[Language agents achieve superhuman synthesis of scientific knowledge](https://arxiv.org/abs/2409.13740) | Expands literature search, evidence synthesis and contradiction identification, evaluating scientific knowledge synthesis with LitQA2 and the paper’s human–AI comparisons. |
| <a name="paper-researchagent"></a>2024 · **[ResearchAgent](resources/fields/agents.md#study-researchagent)**<br>[ResearchAgent: Iterative Research Idea Generation over Scientific Literature with Large Language Models](https://arxiv.org/abs/2404.07738) | Expands a seed paper with academic-graph and entity knowledge, then uses reviewing agents to iteratively refine research questions, methods and experimental ideas. |
| <a name="paper-paperqa"></a>2023 · **[PaperQA](resources/fields/agents.md#study-paperqa)**<br>[PaperQA: Retrieval-Augmented Generative Agent for Scientific Research](https://arxiv.org/abs/2312.07559) | Combines full-text retrieval, relevance assessment and retrieval-augmented generation in a scientific question-answering agent, evaluated with literature-dependent LitQA questions. |

<a name="subfield-agents-research-campaigns"></a>

#### Computational research and confirmation

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-evidence-tree"></a>2026 · **[EvidenceTree](resources/fields/agents.md#study-evidence-tree)**<br>[EvidenceTree: An Auditable Confirmation Harness for Adaptive Scientific Agents](https://arxiv.org/abs/2612.02770v1) | The system registers a claim before revealing held-out results. The authors tracked false confirmations across 150 matched hyperparameter-search episodes on Iris. |
| <a name="paper-agent-laboratory"></a>2025 · **[Agent Laboratory](resources/fields/agents.md#study-agent-laboratory)**<br>[Agent Laboratory: Using LLM Agents as Research Assistants](https://arxiv.org/abs/2501.04227) | Organizes literature review, computational experimentation and report writing around a researcher’s idea, with user feedback and intervention throughout the workflow. |
| <a name="paper-ai-scientist-v2"></a>2025 · **[AI Scientist-v2](resources/fields/agents.md#study-ai-scientist-v2)**<br>[The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) | Uses an experiment manager and agentic tree search to propose directions, run computational experiments, analyze results and write manuscripts, reducing reliance on manually prepared code templates. |
| <a name="paper-kosmos"></a>2025 · **[Kosmos](resources/fields/agents.md#study-kosmos)**<br>[Kosmos: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) | Coordinates literature search, data analysis and hypothesis iteration around a user goal and dataset using a shared structured world model, linking report statements to code or primary literature. |
| <a name="paper-ai-scientist"></a>2024 · **[The AI Scientist](resources/fields/agents.md#study-ai-scientist)**<br>[The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292v1) | Extends automation to experiment implementation, reporting, and review, making end-to-end research workflows testable. |

<a name="subfield-agents-skills-memory"></a>

#### Experience, memory and reusable skills

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-reflexion"></a>2023 · **[Reflexion](resources/fields/agents.md#study-reflexion)**<br>[Reflexion: language agents with verbal reinforcement learning](https://doi.org/10.52202/075280-0377) | Retains feedback as textual experience for subsequent attempts. |
| <a name="paper-voyager"></a>2023 · **[Voyager](resources/fields/agents.md#study-voyager)**<br>[Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291v2) | Turns experience into an executable skill library that later tasks retrieve and consume. |

<a name="subfield-agents-improvers"></a>

#### Self-modification and improver evaluation

| Year, study and paper | Contribution |
| --- | --- |
| <a name="paper-aide-squared"></a>2026 · **[AIDE²](resources/fields/agents.md#study-aide-squared)**<br>[Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457v1) | A research agent edits its own code. A separate experiment compares an evolved agent and a human-engineered agent as improvers of the same starting researcher. |
| <a name="paper-organon"></a>2026 · **[Organon](resources/fields/agents.md#study-organon)**<br>[Organon: From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046v1) | In the AHC026 algorithm-design task, the agent examined the performance of candidate programs, changed its rule for choosing parents and used that rule in later attempts within the same search. |
| <a name="paper-alphaevolve"></a>2025 · **[AlphaEvolve](resources/fields/agents.md#study-alphaevolve)**<br>[AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131v1) | Co-evolves meta-prompts during program discovery; the survey extracts a tensor-decomposition ablation as a bounded process-package comparison. |
| <a name="paper-dgm"></a>2025 · **[Darwin Gödel Machine](resources/fields/agents.md#study-dgm)**<br>[Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954v3) | Allows evolving agents to generate later modifications and compares this with a control that retains the initial meta-agent as modifier. |
| <a name="paper-stop"></a>2024 · **[STOP](resources/fields/agents.md#study-stop)**<br>[Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304v3) | Applies an improver program to its own implementation and compares downstream computational utility; the survey records both positive and degrading variants. |

<!-- END STUDY DIRECTORY -->

<a name="mechanisms"></a>

## Cross-cutting mechanisms

A battery laboratory can find a better charging protocol while continuing to use the same selection rule. Another campaign might inherit a revised rule. Recursion enters the picture when the system’s earlier changes improve the procedure that develops its next rule. [Survey framework, pp. 7–11](paper/survey.pdf#page=7)

<a name="what-changes-across-investigations"></a>

<picture>
  <source media="(max-width: 600px)" srcset="assets/survey-cover.mobile.png">
  <img src="assets/survey-cover.png" alt="Three objects can change across investigations: scientific knowledge (K), research capability (C), and the procedure that updates it (U)." width="100%">
</picture>

The field directory groups papers by scientific problem. Section 3 offers a second way to read them. Identify **the object that changed**, then follow it to the next decision. Two studies can use the same kind of memory and still test different claims. [Mechanisms, pp. 11–13](paper/survey.pdf#page=11)

| What changes | Representative papers and the comparison they make |
| --- | --- |
| **Workflow memory** | [MoLRSI](#paper-molrsi) reused workflow histories across molecular endpoints. Both conditions had 20 search attempts per target. Mean held-out precision–recall performance improved on six endpoints, with substantial overlap in the compound collections. The comparison tests reuse across endpoints. |
| **Model parameters** | [GNoME](#paper-gnome) sent selected crystals for first-principles calculations and returned those results to training. Formation-energy error fell from 21 to 11 meV/atom over six rounds as the models and training data evolved together. |
| **Reusable search components** | [MELVIN](#paper-melvin) saved successful optical subassemblies for later computational design searches. [FunSearch](#paper-funsearch) retained evaluated programs that could seed further searches for mathematical constructions. Each system changes the material available to its next search. |
| **Experimental selection** | [CAMEO](#paper-cameo) updated a phase map and used it to choose where to measure next. The charging-protocol study used [early lifetime estimates](#paper-battery-optimization) for its next batch of cells. Both trace a decision to evidence that was already available when the decision was made. |
| **The update procedure** | [Organon](#paper-organon) records when an edited parent-selection rule entered use. [AIDE²](#paper-aide-squared) applies two improvers to the same starting researcher. One comparison locates a change in a search history. The other measures how much each procedure adds from a common start. |

<a name="evidence"></a>

## What the evidence supports across fields

The map below translates Figure 13 into 35 comparisons. Each cell shows a representative case for one claim in one field. A **direct test** measures an outcome or varies an input. A **trace** follows a change into a later decision. A **proposed test** identifies a comparison that could answer an open question. [Read the source and interpretation for every cell](docs/evidence-map.md) · [Figure 13, p. 63](paper/survey.pdf#page=63)

<a href="docs/evidence-map.md">
<picture>
  <source media="(max-width: 600px)" srcset="assets/evidence-overview.mobile.png">
  <img src="assets/evidence-overview.png" alt="Seven fields by five claims. The survey marks 17 directly tested comparisons, six traced feedback paths and twelve proposed tests. A text description and primary source for each cell are available in the evidence map." width="100%">
</picture>
</a>

The distribution has a scientific interpretation. Each field supplies an example of a tested output and an example of a capability evaluated on fresh cases. Across these seven rows, every common-start test of the improver is a proposed experiment. The separate AIDE² study on a machine-learning benchmark illustrates how a direct comparison can be run even when the result remains inconclusive.

### Three findings that matter across fields

1. **A feedback loop can work with a fixed research method.** In the fast-charging study, early lifetime estimates updated a response model and informed the next batch of tests. Later cycling assessed nine selected protocols. Fifty independent cells could sharpen a lifetime estimate while still representing a single search campaign. The unit to repeat depends on whether the claim concerns a battery or the process that found it. [Energy study record](#paper-battery-optimization) · [Worked comparison](resources/evidence.md)
2. **Useful experience travels with conditions.** ASPIRE collected validated repairs in a skill library. On held-out LIBERO-Pro Long tasks in simulation, mean success rose from 4.7% with an empty library to 30.5% with the frozen library. That comparison measures what a particular library contributes. Rebuilding it independently would measure how reliably the system learns useful repairs. [ASPIRE record](#paper-aspire) · [Original study](https://arxiv.org/abs/2607.00272v2)
3. **Evidence for a better improver is scarce.** AIDE² compared two procedures acting on the same starting agent. Across three runs per arm, their mean terminal grades were 0.780 and 0.782. Organon addressed a different part of the question: a run history traces a revised parent-selection rule into later search, while concurrent changes leave its individual contribution unresolved. A matched comparison can estimate a gain; a traced history can identify a candidate cause. [AIDE² record](#paper-aide-squared) · [Organon record](#paper-organon) · [Four published comparisons](docs/evaluating-rsi.md)

### Which comparison would establish each claim?

A single paper may support several claims through different experiments. In the [seven-field evidence map](docs/evidence-map.md), each entry identifies a direct comparison, a traced use of feedback, or an experiment the survey proposes.

| Claim | What to look for |
| --- | --- |
| [Scientific output](docs/evidence-map.md#scientific-output) | Check the proposed structure against a measurement, or the proof against its formal statement. |
| [Feedback use](docs/evidence-map.md#feedback-use) | Trace an observation to a subsequent choice. Where possible, vary the feedback and observe the decision. |
| [Retained capability](docs/evidence-map.md#retained-capability) | Compare original and revised methods on fresh tasks with the same starting information. |
| [Improver gain](docs/evidence-map.md#improver-gain) | Apply both update procedures to the same starting researcher under matched budgets. Measure both gains from that start. |
| [Recursive origin](docs/evidence-map.md#recursive-origin) | Vary access to an earlier system-generated change during method development. Compare the improvers produced by those histories. |

The **scientific update contract** records the observation and its conditions, the proposed method edit, the development test for keeping it, the future decision that will reuse it, and the independent test of its value there. Its value becomes especially clear when evidence changes. After the A-Lab authors revised phase assignments from the original diffraction data, a downstream researcher needed to know which labels, predictions or recipes depended on the earlier interpretation. The measurement and the uses made of it have different histories. [Update contract, p. 9](paper/survey.pdf#page=9) · [A-Lab correction and evidence](resources/evidence.md) · [Worked reporting record](resources/alab-report.json)

## Read two studies together

**When does a crystal count as a discovery?** GNoME evaluates formation-energy prediction on held-out structures. XCAPE works backwards from diffraction evidence to candidate coordinates. It recovered 71 of 77 reference structures using simulated patterns and all 12 references tested with experimental patterns. Its 12 *additional* proposed assignments await experimental confirmation. The distinction matters if a later investigator plans to inherit a list of materials as training labels. [GNoME](https://doi.org/10.1038/s41586-023-06735-9) · [XCAPE](https://arxiv.org/abs/2611.23760v1) · [Materials guide](resources/fields/materials.md)

**What makes a conjecturer a better teacher?** A formal checker can certify the proof of a conjecture. A mathematician can judge whether a proposed conjecture is worth pursuing. In self-play, successful proofs can also influence the next curriculum. The survey proposes a further comparison: let earlier and later conjecturers teach identical starting provers, then measure what each prover learned on protected theorem families. This gives “better questions” a concrete consequence for the next researcher. [Conjecture preference study](https://arxiv.org/abs/2611.19108v1) · [Self-play theorem provers](https://proceedings.mlr.press/v267/dong25h.html) · [Proposed test, p. 49](paper/survey.pdf#page=49)

<a name="evaluation"></a>

## Design an experiment that can distinguish the claims

<picture>
  <source media="(max-width: 600px)" srcset="assets/common-start.mobile.png">
  <img src="assets/common-start.png" alt="Held-out scores from a common starting point of 90. Earlier and later procedures yield 70 and 85, so their absolute gains are −20 and −5." width="100%">
</picture>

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

<a name="bibliography"></a>

## Paper, data and citation

The initial literature review covered work through **2 November 2026**. A targeted update through **3 December 2026** added ten preprints. The manuscript has 16 numbered sections, a reference list and an industry appendix. The ARBOR collection extends beyond the works cited in the manuscript. [7 December section and page guide](docs/reading-guide.md#section-map) · [Revised manuscript bibliography](paper/references-reviewed.bib) · [Interactive bilingual atlas](https://sciaporia.github.io/ai4science-atlas/)

**Cite the survey.** Yu Sun et al. (2026). *Recursive Self-Improvement for Science: From Automated Discovery to Learning How to Discover*. [BibTeX for the 10 December revision](paper/survey.bib) · [GitHub citation metadata](CITATION.cff)

**Improve an entry.** Suggest a study, point to a corrected result, or explain which comparison changes the interpretation. Include the source version and a figure, table or section a second reader can check. [Contribution guide](CONTRIBUTING.md) · [Open an issue](https://github.com/YuSun-Work/rsi-for-science/issues/new/choose) · [Editions](https://github.com/YuSun-Work/rsi-for-science/releases)
