<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# Mathematics

[All fields](../atlas-index.md) · [Evidence by claim](../../docs/evidence-map.md) · [Survey §9, p. 42](../../paper/survey.pdf#page=42) · [中文](../zh/fields/math.md)

**What did the verifier check, and what could a later solver inherit?** The Theorem Evolution Graph builds conjectures from relationships among published theorems, then asks a mathematician to judge them blind. A program-search comparison found that method rankings changed with the unit used to measure cost.

| Browse by question | Studies |
| --- | ---: |
| [What guides a prover toward a checked derivation?](#topic-proof-search) | 8 |
| [How are candidate algorithms selected and verified?](#topic-program-search) | 4 |
| [Who judges whether a conjecture is worth pursuing?](#topic-conjectures) | 1 |

[Read 8 study comparisons](#paired-readings)

![Different research paths produce candidate conjectures, checked proofs and reusable strategies.](../../assets/fields/math.png)

<a name="topic-proof-search"></a>

## What guides a prover toward a checked derivation?

<a name="study-alphageometry2"></a>

### AlphaGeometry2

2025 · [Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2](https://arxiv.org/abs/2502.03544) · [中文](../zh/fields/math.md#study-alphageometry2)

Expands the geometry language and symbolic engine, uses a language model to propose auxiliary constructions, and shares knowledge across search trees to broaden Olympiad geometry coverage.

- **What carries forward.** Geometry-specific models, a formal language, search mechanisms and symbolic proofs.
- **Evidence boundary.** Performance depends on geometry formalization coverage and the evaluation set. The title does not imply comparable ability across all mathematics.

Compare with [AlphaGeometry](#compare-alphageometry-alphageometry2)

<a name="study-alphaproof"></a>

### AlphaProof

2025 · [Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y) · [中文](../zh/fields/math.md#study-alphaproof)

Trains a formal prover with reinforcement learning in Lean and adapts at test time using variants of target problems. The paper analyzes performance on the 2024 IMO problems.

- **What carries forward.** Reinforcement-trained models, checkable proofs and target-specific test-time training state.
- **Evidence boundary.** In the 2025 paper people formalized the problems, and some inference took days. Those conditions matter for comparisons with timed contests.

Compare with [DeepSeek-Prover-V2](#compare-deepseek-prover-v2-alphaproof), [Theorem Evolution Graph](#compare-alphaproof-theorem-evolution-graph)

<a name="study-deepseek-prover-v2"></a>

### DeepSeek-Prover-V2

2025 · [DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801) · [中文](../zh/fields/math.md#study-deepseek-prover-v2)

Decomposes difficult proofs into formal subgoals, using synthetic proofs for cold-start training and verification rewards for reinforcement learning to connect high-level reasoning with Lean execution.

- **What carries forward.** Subgoal-decomposition data, complete formal proofs and reinforcement-trained models.
- **Evidence boundary.** Results on formal benchmarks such as miniF2F and PutnamBench do not directly establish open-ended research mathematics capability.

Compare with [DeepSeek-Prover](#compare-deepseek-prover-deepseek-prover-v2), [AlphaProof](#compare-deepseek-prover-v2-alphaproof)

<a name="study-alphageometry"></a>

### AlphaGeometry

2024 · [Solving olympiad geometry without human demonstrations](https://doi.org/10.1038/s41586-023-06747-5) · [中文](../zh/fields/math.md#study-alphageometry)

Learns auxiliary constructions from synthetic theorems and proofs, with symbolic deduction constraining geometry solutions.

- **What carries forward.** Construction capabilities learned from synthetic proof data.
- **Evidence boundary.** The demonstrated scope is a representable geometry fragment, not all olympiad mathematics or mathematics in general.

Compare with [AlphaTensor](#compare-alphageometry-alphatensor), [AlphaGeometry2](#compare-alphageometry-alphageometry2)

<a name="study-deepseek-prover"></a>

### DeepSeek-Prover

2024 · [DeepSeek-Prover: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/abs/2405.14333) · [中文](../zh/fields/math.md#study-deepseek-prover)

Builds large synthetic Lean datasets through autoformalization, filtering and proof generation, then iteratively trains models to improve automated formal proving.

- **What carries forward.** Synthetic formal statements and proofs, plus fine-tuned proving models.
- **Evidence boundary.** A proof checker supplies local validity signals. Corpus coverage, translation quality and contamination controls still matter when interpreting generalization.

Compare with [DeepSeek-Prover-V2](#compare-deepseek-prover-deepseek-prover-v2)

<a name="study-lean-copilot"></a>

### Lean Copilot

2024 · [Lean Copilot: Large Language Models as Copilots for Theorem Proving in Lean](https://arxiv.org/abs/2404.12534) · [中文](../zh/fields/math.md#study-lean-copilot)

Integrates model inference into Lean workflows for tactic suggestions, goal completion and premise selection, with mathematicians choosing and correcting steps.

- **What carries forward.** Lean tools supporting local or cloud models and proofs developed through human–AI collaboration.
- **Evidence boundary.** 2024 is the preprint debut; publication followed in 2025. Assistance and partial automation do not establish unattended mathematical discovery.

<a name="study-leandojo"></a>

### LeanDojo

2023 · [LeanDojo: Theorem Proving with Retrieval-Augmented Language Models](https://arxiv.org/abs/2306.15626) · [中文](../zh/fields/math.md#study-leandojo)

Provides data and tools for interacting with Lean. ReProver retrieves relevant premises to generate tactics, with benchmark splits that test generalization to unseen premises.

- **What carries forward.** Lean interaction tools, proof corpora, a retriever and tactic-generation models.
- **Evidence boundary.** Results depend on the Lean library and split. Formal checking validates proofs of supplied statements, not the fidelity of informal-to-formal translation.

Compare with [DeepMath](#compare-deepmath-leandojo)

<a name="study-deepmath"></a>

### DeepMath

2016 · [DeepMath - Deep Sequence Models for Premise Selection](https://arxiv.org/abs/1606.04442) · [中文](../zh/fields/math.md#study-deepmath)

Deep sequence models select relevant premises from a large theorem library, helping an automated theorem prover search for proofs in formalized Mizar mathematics.

- **What carries forward.** Premise-selection models, training data and reusable formal premises.
- **Evidence boundary.** The neural model ranks premises; a symbolic prover establishes proofs. This is not general autonomous solution of informal mathematics.

Compare with [LeanDojo](#compare-deepmath-leandojo)

<a name="topic-program-search"></a>

## How are candidate algorithms selected and verified?

<a name="study-search-economics"></a>

### Program Search Economics

2026 · [The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve](https://arxiv.org/abs/2612.04951v1) · [中文](../zh/fields/math.md#study-search-economics)

Seven program-search methods ran in a shared environment. Their rankings changed when the budget counted computation instead of attempts.

- **What carries forward.** Each chain keeps scored programs that can serve as parents for subsequent edits.
- **Evidence boundary.** Ten of the 20 tasks showed saturation. Multi-seed comparisons covered six tasks, and rankings depended on the model and cost unit.

Compare with [AlphaEvolve](agents.md#compare-alphaevolve-search-economics) · Related fields · [Scientific agents](agents.md)

<a name="study-funsearch"></a>

### FunSearch

2024 · [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) · [中文](../zh/fields/math.md#study-funsearch)

Combines language models with program search, retaining executable programs to discover mathematical constructions.

- **What carries forward.** Executable programs and a population of candidate programs.
- **Evidence boundary.** A validated construction need not be globally optimal and does not directly establish continuing improvement of the research method.

Compare with [AlphaTensor](#compare-alphatensor-funsearch), [AlphaEvolve](#compare-funsearch-alphaevolve) · Related fields · [Scientific agents](agents.md)

<a name="study-alphadev"></a>

### AlphaDev

2023 · [Faster sorting algorithms discovered using deep reinforcement learning](https://doi.org/10.1038/s41586-023-06004-9) · [中文](../zh/fields/math.md#study-alphadev)

Discovers sorting routines through deep reinforcement learning, with results incorporated into a software library.

- **What carries forward.** Validated computational routines.
- **Evidence boundary.** Efficiency gains in a software library do not by themselves demonstrate recursive acceleration of the research process.

<a name="study-alphatensor"></a>

### AlphaTensor

2022 · [Discovering faster matrix multiplication algorithms with reinforcement learning](https://doi.org/10.1038/s41586-022-05172-4) · [中文](../zh/fields/math.md#study-alphatensor)

Uses reinforcement learning to search tensor decompositions for matrix multiplication, producing algebraically checkable algorithms.

- **What carries forward.** Search policies and executable matrix multiplication algorithms.
- **Evidence boundary.** Valid algorithms and infrastructure gains do not establish acceleration of the research system that produced them.

Compare with [FunSearch](#compare-alphatensor-funsearch), [AlphaGeometry](#compare-alphageometry-alphatensor)

<a name="topic-conjectures"></a>

## Who judges whether a conjecture is worth pursuing?

<a name="study-theorem-evolution-graph"></a>

### Theorem Evolution Graph

2026 · [Guiding AI Agents to Generate Conjectures by Encoding How Theorems Build on One Another](https://arxiv.org/abs/2611.19108v1) · [中文](../zh/fields/math.md#study-theorem-evolution-graph)

The search traces changes in theorem hypotheses and conclusions across papers, then proposes conjectures. A mathematician preferred the graph-guided proposal in eight of 12 blinded comparisons.

- **What carries forward.** The search builds a graph of theorems and their relationships for use when drafting a conjecture.
- **Evidence boundary.** The expert rated which conjecture was worth pursuing. Truth and lasting significance remain questions for proof, counterexample and follow-up.

Compare with [AlphaProof](#compare-alphaproof-theorem-evolution-graph) · [Survey, p. 45](../../paper/survey.pdf#page=45) · Related fields · [Scientific agents](agents.md)

## Paired readings

<a name="compare-alphatensor-funsearch"></a>

### Checkable program discovery

[AlphaTensor](#study-alphatensor) · [FunSearch](#study-funsearch)

Each finds a computational object that can be checked. Identify the operation count or objective being optimized before interpreting the scientific gain.

<a name="compare-funsearch-alphaevolve"></a>

### Program search and process editing

[FunSearch](#study-funsearch) · [AlphaEvolve](agents.md#study-alphaevolve)

FunSearch retains high-scoring programs. AlphaEvolve also changes meta-prompts. Testing the value of those updates requires a comparison of the search procedures.

<a name="compare-alphageometry-alphatensor"></a>

### Strong verification and bounded scope

[AlphaGeometry](#study-alphageometry) · [AlphaTensor](#study-alphatensor)

A geometry derivation and a matrix multiplication algorithm each admit a strong check. The accepted result has a different mathematical scope in each case.

<a name="compare-deepmath-leandojo"></a>

### Premise selection

[DeepMath](#study-deepmath) · [LeanDojo](#study-leandojo)

Selecting relevant premises can change a proof search. Compare what the retrieval step sees and whether the resulting proof passes the formal checker.

<a name="compare-deepseek-prover-deepseek-prover-v2"></a>

### Checkable training data

[DeepSeek-Prover](#study-deepseek-prover) · [DeepSeek-Prover-V2](#study-deepseek-prover-v2)

Compare training on synthetic formal proofs with a later approach using subgoal decomposition and reinforcement learning. Both processes can expose their outputs to a formal checker.

<a name="compare-deepseek-prover-v2-alphaproof"></a>

### Formal verification rewards

[DeepSeek-Prover-V2](#study-deepseek-prover-v2) · [AlphaProof](#study-alphaproof)

Both use a formal system to supply feedback or check an answer. Compare the human formalization work, training resources and search budget included in each result.

<a name="compare-alphageometry-alphageometry2"></a>

### Geometry representation & search

[AlphaGeometry](#study-alphageometry) · [AlphaGeometry2](#study-alphageometry2)

Changes to the formal language, available constructions and search procedure affect which geometry problems can receive a checked solution.

<a name="compare-alphaproof-theorem-evolution-graph"></a>

### Conjectures and proofs

[AlphaProof](#study-alphaproof) · [Theorem Evolution Graph](#study-theorem-evolution-graph)

Expert preferences about conjectures and formal checking of proofs evaluate different mathematical outcomes.

[Return to the full catalog](../atlas-index.md)
