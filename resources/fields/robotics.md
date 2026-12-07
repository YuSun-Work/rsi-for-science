<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# Robotics and labs

[All fields](../atlas-index.md) · [Evidence by claim](../../docs/evidence-map.md) · [Survey §11, p. 57](../../paper/survey.pdf#page=57) · [中文](../zh/fields/robotics.md)

**What travels from an executed trial into the next experiment?** ASPIRE records repairs to robot programs in a skill library. In simulation, mean success on unseen tasks was 30.5% with the frozen library from 90 tasks and 4.7% with an empty library.

| Browse by question | Studies |
| --- | ---: |
| [Which scientific decision changed after execution?](#topic-lab-decisions) | 3 |
| [What experience transfers to a new robot task?](#topic-robot-policies) | 8 |
| [What changes the procedure used to develop a policy?](#topic-training-procedures) | 4 |

[Read 7 study comparisons](#paired-readings)

![An experiment links proposed actions to physical execution, measurement and a decision about which lesson to retain.](../../assets/fields/robotics.png)

<a name="topic-lab-decisions"></a>

## Which scientific decision changed after execution?

<a name="study-eve"></a>

### Eve

2015 · [Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) · [中文](../zh/fields/robotics.md#study-eve)

Integrates automated screening, confirmation experiments and computational models in the Eve platform, using results to plan subsequent tests for neglected-tropical-disease drug repositioning.

- **What carries forward.** Screening measurements, candidate compounds and predictive models for selecting follow-up experiments.
- **Evidence boundary.** Activity in in-vitro models and engineered assays is not clinical efficacy. Economic comparisons depend on the paper’s screening assumptions.

Related fields · [Life sciences](bio.md), [Chemistry](chemistry.md)

<a name="study-robot-scientist"></a>

### Robot Scientist · Adam

2009 · [The Automation of Science](https://doi.org/10.1126/science.1165620) · [中文](../zh/fields/robotics.md#study-robot-scientist)

Connects hypothesis generation, experiment selection, physical execution, and hypothesis elimination in yeast functional genomics.

- **What carries forward.** Experimental measurements, accepted or eliminated hypotheses, and the state used for subsequent experiment decisions.
- **Evidence boundary.** Changing biological hypotheses is distinct from autonomously changing the hypothesis-generation method; this is an early closed-loop experimentation anchor.

Compare with [ENPIRE](#compare-robot-scientist-enpire), [Robot Scientist · 2004](#compare-robot-scientist-2004-robot-scientist) · Related fields · [Life sciences](bio.md)

<a name="study-robot-scientist-2004"></a>

### Robot Scientist · 2004

2004 · [Functional genomic hypothesis generation and experimentation by a robot scientist](https://www.nature.com/articles/nature02236) · [中文](../zh/fields/robotics.md#study-robot-scientist-2004)

Combines logical reasoning and robotic experimentation in yeast functional genomics: propose gene-function hypotheses, select growth experiments, read results and revise hypotheses.

- **What carries forward.** Experiment-constrained gene-function hypotheses and experimental records.
- **Evidence boundary.** The loop operates within engineered metabolic models, hypothesis spaces and assay interfaces. This is the 2004 study, distinct from the 2009 Adam work.

Compare with [Robot Scientist · Adam](#compare-robot-scientist-2004-robot-scientist) · Related fields · [Life sciences](bio.md)

<a name="topic-robot-policies"></a>

## What experience transfers to a new robot task?

<a name="study-autort"></a>

### AutoRT

2024 · [AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents](https://arxiv.org/abs/2401.12963) · [中文](../zh/fields/robotics.md#study-autort)

Uses vision-language models for scene understanding and language models for task proposals, coordinating robot fleets to collect manipulation data through autonomous policies and teleoperation.

- **What carries forward.** Diverse manipulation trajectories, task instructions and data-collection procedures.
- **Evidence boundary.** Included as an infrastructure comparison: the task is robot-data collection, not validated autonomous scientific discovery or a fully unattended laboratory.

<a name="study-octo"></a>

### Octo

2024 · [Octo: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213) · [中文](../zh/fields/robotics.md#study-octo)

Trains an open generalist policy on Open X-Embodiment trajectories, conditions tasks on language or goal images, and fine-tunes to new sensors and action spaces.

- **What carries forward.** An open pretrained policy, diffusion action decoder and adaptation tools.
- **Evidence boundary.** Adaptation on robot platforms does not validate chemical or biological laboratory use; domain tasks and operational constraints still require adaptation.

Compare with [Open X-Embodiment](#compare-open-x-embodiment-octo)

<a name="study-pi0"></a>

### π₀

2024 · [π₀: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164v1) · [中文](../zh/fields/robotics.md#study-pi0)

Adds flow-matching action generation to a pretrained vision-language model, learning continuous action sequences and exploring pretraining and fine-tuning across manipulation tasks.

- **What carries forward.** A vision-language-action model and fine-tunable continuous-control representations.
- **Evidence boundary.** The 2024 v1 preprint evaluates general manipulation. A scientific deployment also needs evidence for its chemical or biological endpoint.

<a name="study-aloha"></a>

### ALOHA / ACT

2023 · [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705) · [中文](../zh/fields/robotics.md#study-aloha)

Builds a low-cost bimanual teleoperation platform and uses Action Chunking with Transformers to learn fine manipulation from human demonstrations, reducing compounding errors during execution.

- **What carries forward.** Low-cost hardware designs, demonstration data and action-chunking policies.
- **Evidence boundary.** Experiments cover bounded manipulation tasks and rely on human demonstrations. Included as an execution-technology reference, not autonomous experiment design or scientific reasoning.

<a name="study-open-x-embodiment"></a>

### Open X-Embodiment

2023 · [Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864) · [中文](../zh/fields/robotics.md#study-open-x-embodiment)

Standardizes manipulation data across institutions and robot embodiments, trains RT-X models and studies whether pooled data improves cross-robot skill transfer.

- **What carries forward.** Shared multi-embodiment datasets, data conventions and RT-X models.
- **Evidence boundary.** 2023 is the preprint debut. Transfer depends on hardware, data and task coverage; the dataset itself is not a new scientific discovery.

Compare with [Octo](#compare-open-x-embodiment-octo)

<a name="study-robocat"></a>

### RoboCat

2023 · [RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation](https://arxiv.org/abs/2306.11706v2) · [中文](../zh/fields/robotics.md#study-robocat)

Retrains on demonstrations and self-collected episodes, feeding generated experience back into a generalist manipulation policy.

- **What carries forward.** Policy parameters and collected data.
- **Evidence boundary.** The adaptation recipe is fixed; the recorded one-iteration comparison concerns retained capability rather than old versus new improvers.

Compare with [ENPIRE](#compare-robocat-enpire), [ASPIRE](#compare-robocat-aspire)

<a name="study-rt2"></a>

### RT-2

2023 · [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818) · [中文](../zh/fields/robotics.md#study-rt2)

Encodes actions as tokens and co-fine-tunes vision-language models with robot trajectories, transferring semantic knowledge from web pretraining to control in tested tasks.

- **What carries forward.** Vision-language-action models and action representations calibrated on robot data.
- **Evidence boundary.** Semantic generalization on robot tasks leaves transfer to unseen physical skills and laboratory endpoints open.

Compare with [RT-1](#compare-rt1-rt2)

<a name="study-rt1"></a>

### RT-1

2022 · [RT-1: Robotics Transformer for Real-World Control at Scale](https://arxiv.org/abs/2212.06817) · [中文](../zh/fields/robotics.md#study-rt1)

Maps visual observations and natural-language instructions to robot actions using a shared Transformer policy trained on diverse real-world robot tasks.

- **What carries forward.** Multi-task robot-manipulation data and a reusable control policy.
- **Evidence boundary.** A general-control comparison, not a demonstration of scientific hypothesis generation, experiment design or autonomous discovery; capability depends on hardware and task distributions.

Compare with [RT-2](#compare-rt1-rt2)

<a name="topic-training-procedures"></a>

## What changes the procedure used to develop a policy?

<a name="study-aspire"></a>

### ASPIRE

2026 · [ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272v2) · [中文](../zh/fields/robotics.md#study-aspire)

The agent records validated repairs in a skill library. On held-out LIBERO-Pro Long tasks, a frozen library from 90 source tasks raised mean success from 4.7% with an empty library to 30.5%.

- **What carries forward.** Later tasks can retrieve repair instructions that passed execution checks during collection.
- **Evidence boundary.** The percentages describe program evaluations in simulation. Variation in the library-building process would require independently rebuilding libraries.

Compare with [RoboCat](#compare-robocat-aspire) · [Survey, p. 61](../../paper/survey.pdf#page=61) · Related fields · [Scientific agents](agents.md)

<a name="study-enpire"></a>

### ENPIRE

2026 · [ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980v2) · [中文](../zh/fields/robotics.md#study-enpire)

First constructs safety, reset, and verification procedures with human feedback; then freezes the interface while agents edit policy-development code and hyperparameters.

- **What carries forward.** The environment interface from construction and the development procedures edited during policy improvement.
- **Evidence boundary.** The phases must remain separate: human-assisted construction is not continual autonomous verifier evolution, and improver gain requires the relevant comparison.

Compare with [Robot Scientist · Adam](#compare-robot-scientist-enpire), [RoboCat](#compare-robocat-enpire) · Related fields · [Scientific agents](agents.md)

<a name="study-dreureka"></a>

### DrEureka

2024 · [DrEureka: Language Model Guided Sim-To-Real Transfer](https://arxiv.org/abs/2406.01967v1) · [中文](../zh/fields/robotics.md#study-dreureka)

Searches reward and domain-randomization configurations for language-model-guided sim-to-real transfer.

- **What carries forward.** Reward and randomization configurations.
- **Evidence boundary.** Hardware-based selection of the best policy is part of both the procedure and its cost.

Compare with [Eureka](#compare-eureka-dreureka) · Related fields · [Scientific agents](agents.md)

<a name="study-eureka"></a>

### Eureka

2024 · [Eureka: Human-Level Reward Design via Coding Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2024/hash/70c26937fbf3d4600b69a129031b66ec-Abstract-Conference.html) · [中文](../zh/fields/robotics.md#study-eureka)

Revises reward code using task fitness and reward-component feedback; policy training then consumes the generated rewards.

- **What carries forward.** Reward code.
- **Evidence boundary.** Benchmark fitness, the language model, and the outer search procedure remain fixed; reward revision is not itself an improver comparison.

Compare with [DrEureka](#compare-eureka-dreureka) · Related fields · [Scientific agents](agents.md)

## Paired readings

<a name="compare-robot-scientist-enpire"></a>

### Physical feedback and process boundaries

[Robot Scientist · Adam](#study-robot-scientist) · [ENPIRE](#study-enpire)

Adam uses experimental results to update hypotheses. ENPIRE examines edits to the procedure for developing a policy. Follow the physical feedback to the decision it changes.

<a name="compare-eureka-dreureka"></a>

### Rewards and training distributions

[Eureka](#study-eureka) · [DrEureka](#study-dreureka)

Compare a change to reward code with an edit to the distribution of simulated training conditions. Both choices shape which policy reaches evaluation.

<a name="compare-robocat-enpire"></a>

### Policy capability and development procedures

[RoboCat](#study-robocat) · [ENPIRE](#study-enpire)

RoboCat changes a policy through a fixed adaptation recipe. ENPIRE changes elements of the development procedure behind a fixed interface.

<a name="compare-robot-scientist-2004-robot-scientist"></a>

### Hypothesis–experiment loops

[Robot Scientist · 2004](#study-robot-scientist-2004) · [Robot Scientist · Adam](#study-robot-scientist)

Both organize hypotheses, experiments and revision. Trace a measured outcome to the next scientific decision in each system.

<a name="compare-rt1-rt2"></a>

### Language to robot actions

[RT-1](#study-rt1) · [RT-2](#study-rt2)

Compare the representations connecting language to actions and the physical tasks used to test generalization.

<a name="compare-open-x-embodiment-octo"></a>

### Shared data & policy transfer

[Open X-Embodiment](#study-open-x-embodiment) · [Octo](#study-octo)

The cross-embodiment collection supplies trajectories used to train the open generalist policy. Check which tasks and embodiments were held out at evaluation.

<a name="compare-robocat-aspire"></a>

### Transfer across tasks

[RoboCat](#study-robocat) · [ASPIRE](#study-aspire)

Compare what carries into a new task through updated parameters and through retrieved repair instructions.

[Return to the full catalog](../atlas-index.md)
