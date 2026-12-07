<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# Life sciences

[All fields](../atlas-index.md) · [Evidence by claim](../../docs/evidence-map.md) · [Survey §4, p. 14](../../paper/survey.pdf#page=14) · [中文](../zh/fields/bio.md)

**Which biological endpoint was tested, and under what conditions?** A predicted structure can help a scientist choose what to measure next. Binding and cellular responses each need measurements under the relevant conditions.

| Browse by question | Studies |
| --- | ---: |
| [Which structural claims can be checked independently?](#topic-structures) | 7 |
| [What was tested after a design was proposed?](#topic-designs) | 7 |
| [Which results transfer across cellular contexts?](#topic-cell-context) | 6 |
| [What feedback changes a biomedical research workflow?](#topic-biomedical-workflows) | 4 |

[Read 6 study comparisons](#paired-readings)

![A biological observation can support several explanations. Later studies can inherit a measurement, an interpretation tool, or the rule for revising the tool.](../../assets/fields/bio.png)

<a name="topic-structures"></a>

## Which structural claims can be checked independently?

<a name="study-boltz2"></a>

### Boltz-2

2025 · [Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction](https://www.biorxiv.org/content/10.1101/2025.06.14.659707v1) · [中文](../zh/fields/bio.md#study-boltz2)

Combines biomolecular structure modeling with binding-affinity prediction, evaluated using assay-derived data and computational benchmarks for molecular design.

- **What carries forward.** Structure and affinity predictors, conditional inference workflows and predicted candidates.
- **Evidence boundary.** The 2025 v1 preprint evaluates affinity retrospectively using assay and computational data. Prospective tests would establish performance on newly proposed candidates.

Related fields · [Chemistry](chemistry.md)

<a name="study-alphafold3"></a>

### AlphaFold 3

2024 · [Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w) · [中文](../zh/fields/bio.md#study-alphafold3)

Predicts structures of biomolecular interactions to inform subsequent experimental decisions.

- **What carries forward.** Reusable structure-prediction parameters and outputs.
- **Evidence boundary.** Predicted structures do not replace experimental endpoints for affinity, selectivity or cellular function.

Compare with [AlphaFold 2](#compare-alphafold2-alphafold3)

<a name="study-openfold"></a>

### OpenFold

2024 · [OpenFold: retraining AlphaFold2 yields new insights into its learning mechanisms and capacity for generalization](https://doi.org/10.1038/s41592-024-02272-z) · [中文](../zh/fields/bio.md#study-openfold)

Provides a trainable open implementation of AlphaFold2 and uses retraining and held-out analyses to study learning mechanisms and generalization across fold classes.

- **What carries forward.** Trainable code, weights, training procedures and model variants for analysis.
- **Evidence boundary.** Reproducible retraining enables methodological study but remains a researcher-directed training process. It does not itself establish autonomous revision and validation of the system’s method.

<a name="study-esmfold"></a>

### ESM-2 / ESMFold

2023 · [Evolutionary-scale prediction of atomic-level protein structure with a language model](https://doi.org/10.1126/science.ade2574) · [中文](../zh/fields/bio.md#study-esmfold)

Learns structural information through large-scale protein language modeling and predicts atomic structures directly, enabling a large metagenomic protein atlas.

- **What carries forward.** ESM-2 sequence representations, the ESMFold predictor and a predicted structure atlas.
- **Evidence boundary.** Direct sequence prediction reduces dependence on explicit multiple-sequence alignments. A large predicted atlas should not be read as experimentally verified structure or function.

Compare with [ESM3](#compare-esmfold-esm3)

<a name="study-alphafold2"></a>

### AlphaFold 2

2021 · [Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2) · [中文](../zh/fields/bio.md#study-alphafold2)

Jointly processes sequence relationships and geometry in an end-to-end system, demonstrating high accuracy at CASP14 and using confident predictions for self-distillation.

- **What carries forward.** Structure-prediction weights, a self-distillation training procedure and predicted protein structures.
- **Evidence boundary.** Structural accuracy does not fully establish dynamics, binding or cellular function. Self-distillation during training is distinct from continual improvement after deployment.

Compare with [AlphaFold · CASP13](#compare-alphafold1-alphafold2), [AlphaFold 3](#compare-alphafold2-alphafold3)

<a name="study-rosettafold"></a>

### RoseTTAFold

2021 · [Accurate prediction of protein structures and interactions using a three-track neural network](https://doi.org/10.1126/science.abj8754) · [中文](../zh/fields/bio.md#study-rosettafold)

Exchanges information among sequence, pairwise-distance and coordinate tracks, supporting protein and complex prediction as well as experimental structure interpretation.

- **What carries forward.** Three-track network weights, reusable modeling workflows and structure predictions.
- **Evidence boundary.** Iterating representations within a model does not show that it accumulates new methods across tasks. Predicted interactions still need experimental assessment.

<a name="study-alphafold1"></a>

### AlphaFold · CASP13

2020 · [Improved protein structure prediction using potentials from deep learning](https://doi.org/10.1038/s41586-019-1923-7) · [中文](../zh/fields/bio.md#study-alphafold1)

Learns residue-pair distance distributions and turns them into potentials for three-dimensional structure optimization, marking the CASP13 stage of protein prediction.

- **What carries forward.** Distance-prediction networks, learned structural potentials and predicted structures.
- **Evidence boundary.** The 2020 journal paper evaluates blind structure prediction. Biological function requires its own endpoint.

Compare with [AlphaFold 2](#compare-alphafold1-alphafold2)

<a name="topic-designs"></a>

## What was tested after a design was proposed?

<a name="study-evo2"></a>

### Evo 2

2026 · [Genome modelling and design across all domains of life with Evo 2](https://doi.org/10.1038/s41586-026-10176-5) · [中文](../zh/fields/bio.md#study-evo2)

Supports genome-scale sequence prediction and design as a reusable component of biological decision making.

- **What carries forward.** Learned genome-sequence model parameters.
- **Evidence boundary.** Scientific utility depends on the decision consuming the output and the experimental endpoint subsequently measured.

Compare with [Evo](#compare-evo1-evo2)

<a name="study-esm3"></a>

### ESM3

2025 · [Simulating 500 million years of evolution with a language model](https://doi.org/10.1126/science.ads0018) · [中文](../zh/fields/bio.md#study-esm3)

Models protein sequence, structure and functional conditions jointly, enabling controllable multimodal generation and experimental construction of a fluorescent protein.

- **What carries forward.** A multimodal generator, conditioning prompts and experimentally tested protein designs.
- **Evidence boundary.** The 2025 journal article expresses estimated evolutionary sequence distance in years. Its experiment tests the generated protein.

Compare with [ESM-2 / ESMFold](#compare-esmfold-esm3)

<a name="study-virtual-lab"></a>

### Virtual Lab

2025 · [The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) · [中文](../zh/fields/bio.md#study-virtual-lab)

The study reports experimental assessment of candidates proposed in a multi-agent research workflow.

- **What carries forward.** Design workflows, candidates and experimental assessment records.
- **Evidence boundary.** Useful scientific outputs alone do not establish that retained experience improves later investigations.

Related fields · [Scientific agents](agents.md)

<a name="study-evo1"></a>

### Evo

2024 · [Sequence modeling and design from molecular to genome scale with Evo](https://doi.org/10.1126/science.ado9336) · [中文](../zh/fields/bio.md#study-evo1)

A genome-scale model is evaluated on prediction and selected experimental endpoints.

- **What carries forward.** Model parameters, sequence representations and candidate designs.
- **Evidence boundary.** Training and key evaluations focus on prokaryotes and phages. Generating statistically plausible long sequences does not establish a viable complete organism.

Compare with [Evo 2](#compare-evo1-evo2)

<a name="study-progen"></a>

### ProGen

2023 · [Large language models generate functional protein sequences across diverse families](https://doi.org/10.1038/s41587-022-01618-2) · [中文](../zh/fields/bio.md#study-progen)

Uses a conditional autoregressive language model to generate protein sequences and experimentally tests function in selected enzyme families.

- **What carries forward.** A sequence generator, family-conditioning signals and experimentally tested candidate sequences.
- **Evidence boundary.** Functional results in tested families do not establish success for all proteins. Generation and family-specific fine-tuning are design mechanisms, not evidence of open-ended self-improvement.

<a name="study-rfdiffusion"></a>

### RFdiffusion

2023 · [De novo design of protein structure and function with RFdiffusion](https://doi.org/10.1038/s41586-023-06415-8) · [中文](../zh/fields/bio.md#study-rfdiffusion)

Generates protein structures as candidates for design and experimental screening.

- **What carries forward.** Pretrained structure-generation model and candidate structures.
- **Evidence boundary.** Structural plausibility alone does not establish expression, binding, function or persistent learning.

Compare with [ProteinMPNN](#compare-proteinmpnn-rfdiffusion)

<a name="study-proteinmpnn"></a>

### ProteinMPNN

2022 · [Robust deep learning-based protein sequence design using ProteinMPNN](https://doi.org/10.1126/science.add2187) · [中文](../zh/fields/bio.md#study-proteinmpnn)

Generates amino-acid sequences conditioned on protein backbones, including multichain and symmetric designs, with structural and functional experimental evaluation.

- **What carries forward.** A backbone-conditioned sequence model, sampling procedures and designed sequences.
- **Evidence boundary.** Success on tested backbones does not guarantee expression, stability or function for every target. Generating more candidates at inference is not itself model learning.

Compare with [RFdiffusion](#compare-proteinmpnn-rfdiffusion)

<a name="topic-cell-context"></a>

## Which results transfer across cellular contexts?

<a name="study-biodiscoveryagent"></a>

### BioDiscoveryAgent

2025 · [BioDiscoveryAgent: An AI Agent for Designing Genetic Perturbation Experiments](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4252dc94531833029000f85dc5fac792-Abstract-Conference.html) · [中文](../zh/fields/bio.md#study-biodiscoveryagent)

Studies sequential genetic-perturbation selection by revealing previously measured outcomes from existing datasets.

- **What carries forward.** Observed perturbation outcomes and context for subsequent selection.
- **Evidence boundary.** This is retrospective replay, excluding execution failures, measurement delays and batch variation in prospective experiments.

Related fields · [Scientific agents](agents.md)

<a name="study-scfoundation"></a>

### scFoundation

2024 · [Large-scale foundation model on single-cell transcriptomics](https://doi.org/10.1038/s41592-024-02305-7) · [中文](../zh/fields/bio.md#study-scfoundation)

Trains a foundation model on large-scale single-cell expression data for expression enhancement, cell annotation, drug response and perturbation-related tasks.

- **What carries forward.** Cell and gene representations, pretrained weights and downstream adaptations.
- **Evidence boundary.** Multitask results depend on sampling, batches and cell context. Predicted perturbation or drug response is not a prospectively validated causal conclusion for every condition.

<a name="study-scgpt"></a>

### scGPT

2024 · [scGPT: toward building a foundation model for single-cell multi-omics using generative AI](https://doi.org/10.1038/s41592-024-02201-0) · [中文](../zh/fields/bio.md#study-scgpt)

Provides reusable representations for cell annotation, integration and perturbation prediction.

- **What carries forward.** Single-cell multi-omics representations and pretrained parameters.
- **Evidence boundary.** Representation transfer does not establish learning from the system’s own experiments; cell state and measurement conditions matter.

Compare with [scGen](#compare-scgen-scgpt)

<a name="study-geneformer"></a>

### Geneformer

2023 · [Transfer learning enables predictions in network biology](https://doi.org/10.1038/s41586-023-06139-9) · [中文](../zh/fields/bio.md#study-geneformer)

Pretrains on large single-cell transcriptome collections for data-limited network-biology tasks and evaluates selected disease-associated targets in cardiac microtissues.

- **What carries forward.** Pretrained single-cell representations, task-adapted models and candidate regulators.
- **Evidence boundary.** Attention patterns and in-silico perturbations suggest relationships rather than universal causality. Experimental support is specific to tested cell and disease contexts.

<a name="study-enformer"></a>

### Enformer

2021 · [Effective gene expression prediction from sequence by integrating long-range interactions](https://doi.org/10.1038/s41592-021-01252-x) · [中文](../zh/fields/bio.md#study-enformer)

Uses attention to integrate long-range DNA context for expression and genomic-track prediction, supporting analysis of distal regulation and noncoding variants.

- **What carries forward.** A sequence-to-track predictor, regulatory representations and variant-effect predictions.
- **Evidence boundary.** Track prediction and attribution provide regulatory clues rather than automatic causal mechanisms. New cell contexts and unseen variants still require independent assessment.

<a name="study-scgen"></a>

### scGen

2019 · [scGen predicts single-cell perturbation responses](https://doi.org/10.1038/s41592-019-0494-8) · [中文](../zh/fields/bio.md#study-scgen)

Uses a variational autoencoder and latent-space arithmetic to predict single-cell perturbation responses and investigate transfer across cell types, studies and species.

- **What carries forward.** A latent expression model, perturbation vectors and predicted cell responses.
- **Evidence boundary.** Successful prediction in specified held-out contexts does not imply arbitrary combination or cell-state extrapolation. Computational responses and causal experiments remain distinct evidence.

Compare with [scGPT](#compare-scgen-scgpt)

<a name="topic-biomedical-workflows"></a>

## What feedback changes a biomedical research workflow?

<a name="study-biomni"></a>

### Biomni

2026 · [Autonomous biomedical research with an artificial intelligence agent](https://doi.org/10.1126/science.adz4351) · [中文](../zh/fields/bio.md#study-biomni)

Coordinates biomedical tools through retrieval-based planning and code execution.

- **What carries forward.** Retrieved context, tool calls and computational analysis outputs.
- **Evidence boundary.** Immediate feedback here concerns computational execution and analysis, not automatically learning from wet-lab feedback.

Related fields · [Scientific agents](agents.md)

<a name="study-robin"></a>

### Robin

2026 · [A multi-agent system for automating scientific discovery](https://doi.org/10.1038/s41586-026-10652-y) · [中文](../zh/fields/bio.md#study-robin)

Agents develop therapeutic hypotheses, human researchers execute experiments, and results inform subsequent investigation.

- **What carries forward.** Therapeutic hypotheses, analysis records and returned experimental results.
- **Evidence boundary.** The dry age-related macular degeneration case remains preclinical; a feedback path alone does not establish self-improvement of research methods.

Related fields · [Scientific agents](agents.md)

<a name="study-sciencebuddy"></a>

### ScienceBuddy

2026 · [ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents](https://arxiv.org/abs/2609.17523v1) · [中文](../zh/fields/bio.md#study-sciencebuddy)

On scientific question-answering and interaction tasks, updating instructions and skills raised validation accuracy from 31.1% to 51.1% with the task model and reflector fixed.

- **What carries forward.** Adapted instruction, skill and harness text.
- **Evidence boundary.** The gain concerns scientific question-answering and interaction tasks, not biological discovery rates; individual edit contributions are not fully isolated.

Related fields · [Scientific agents](agents.md)

<a name="study-stella"></a>

### STELLA · v1

2025 · [STELLA: Self-Evolving LLM Agent for Biomedical Research](https://arxiv.org/abs/2507.02004v1) · [中文](../zh/fields/bio.md#study-stella)

Distills successful workflows into reasoning templates and adds generated tools to an expanding library.

- **What carries forward.** Reasoning templates and executable tools in the Tool Ocean.
- **Evidence boundary.** In the 2025 v1 preprint, trial budgets vary. A matched-cost experiment would isolate the benefit of the improver.

Related fields · [Scientific agents](agents.md)

## Paired readings

<a name="compare-alphafold1-alphafold2"></a>

### Structure-prediction stages

[AlphaFold · CASP13](#study-alphafold1) · [AlphaFold 2](#study-alphafold2)

The two systems address the same structure-prediction problem in different CASP rounds. Identify the blind targets and evaluation conditions for each result.

<a name="compare-alphafold2-alphafold3"></a>

### Proteins to interactions

[AlphaFold 2](#study-alphafold2) · [AlphaFold 3](#study-alphafold3)

Compare evidence of protein structure accuracy with evidence about broader molecular interactions. Each endpoint needs its own reference data.

<a name="compare-proteinmpnn-rfdiffusion"></a>

### Sequence and backbone design

[ProteinMPNN](#study-proteinmpnn) · [RFdiffusion](#study-rfdiffusion)

One study evaluates proposed sequences for given backbones, the other generated structures. Follow each candidate to the physical endpoint used to validate it.

<a name="compare-esmfold-esm3"></a>

### Protein language models

[ESM-2 / ESMFold](#study-esmfold) · [ESM3](#study-esm3)

Compare a predicted structure in ESMFold with a generated candidate that received an experimental test in ESM3.

<a name="compare-evo1-evo2"></a>

### Genome-model expansion

[Evo](#study-evo1) · [Evo 2](#study-evo2)

Compare which biological data each genome model saw during training and which endpoints its evaluation supports.

<a name="compare-scgen-scgpt"></a>

### Single-cell perturbation modeling

[scGen](#study-scgen) · [scGPT](#study-scgpt)

Both study transfer across cellular settings. Check the source and target cell contexts and the outcome used for each transfer claim.

[Return to the full catalog](../atlas-index.md)
