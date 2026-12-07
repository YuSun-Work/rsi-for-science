<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# Scientific agents

[All fields](../atlas-index.md) · [Evidence by claim](../../docs/evidence-map.md) · [Survey §13, p. 68](../../paper/survey.pdf#page=68) · [中文](../zh/fields/agents.md)

**Do later systems solve a task better, or teach a starting researcher more?** AIDE² compared two improvers from the same starting researcher. Three runs per arm left their relative performance unresolved. EvidenceTree records when each claim was registered and which confirmation results followed.

| Browse by question | Studies |
| --- | ---: |
| [What supports a proposed hypothesis or literature claim?](#topic-literature-hypotheses) | 4 |
| [How is a computational research result confirmed?](#topic-research-campaigns) | 5 |
| [What is reused after an agent finishes a task?](#topic-skills-memory) | 2 |
| [What changed the rule for generating future changes?](#topic-improvers) | 5 |

[Read 10 study comparisons](#paired-readings)

![An earlier and a later improver each revise a copy of a common starting researcher. A separate comparison varies the histories that produced the improvers.](../../assets/common-start.png)

<a name="topic-literature-hypotheses"></a>

## What supports a proposed hypothesis or literature claim?

<a name="study-ai-co-scientist"></a>

### AI co-scientist

2025 · [Towards an AI co-scientist](https://arxiv.org/abs/2502.18864v1) · [中文](../zh/fields/agents.md#study-ai-co-scientist)

Agents generate, debate and rank hypotheses against researcher-provided goals. The authors report experimental follow-up on selected hypotheses.

- **What carries forward.** Research hypotheses with rationale, review records and iteratively refined candidates.
- **Evidence boundary.** The 2025 v1 report evaluates selected hypotheses. A broader autonomous-discovery or durable method-change claim would need independent longitudinal tests.

Compare with [ResearchAgent](#compare-researchagent-ai-co-scientist) · Related fields · [Life sciences](bio.md)

<a name="study-paperqa2"></a>

### PaperQA2

2024 · [Language agents achieve superhuman synthesis of scientific knowledge](https://arxiv.org/abs/2409.13740) · [中文](../zh/fields/agents.md#study-paperqa2)

Expands literature search, evidence synthesis and contradiction identification, evaluating scientific knowledge synthesis with LitQA2 and the paper’s human–AI comparisons.

- **What carries forward.** Traceable literature syntheses, potential contradictions and evaluation data.
- **Evidence boundary.** The title’s comparison is bounded by the tested tasks and participants. Identifying conflicting statements does not decide which scientific claim is true.

Compare with [PaperQA](#compare-paperqa-paperqa2)

<a name="study-researchagent"></a>

### ResearchAgent

2024 · [ResearchAgent: Iterative Research Idea Generation over Scientific Literature with Large Language Models](https://arxiv.org/abs/2404.07738) · [中文](../zh/fields/agents.md#study-researchagent)

Expands a seed paper with academic-graph and entity knowledge, then uses reviewing agents to iteratively refine research questions, methods and experimental ideas.

- **What carries forward.** Research ideas, contextual evidence and iterative reviewer feedback.
- **Evidence boundary.** 2024 is the preprint debut; the NAACL paper appeared in 2025. Human or model ratings of ideas are not experimentally confirmed scientific findings.

Compare with [AI co-scientist](#compare-researchagent-ai-co-scientist)

<a name="study-paperqa"></a>

### PaperQA

2023 · [PaperQA: Retrieval-Augmented Generative Agent for Scientific Research](https://arxiv.org/abs/2312.07559) · [中文](../zh/fields/agents.md#study-paperqa)

Combines full-text retrieval, relevance assessment and retrieval-augmented generation in a scientific question-answering agent, evaluated with literature-dependent LitQA questions.

- **What carries forward.** Retrieved evidence, cited answers and literature-question benchmarks.
- **Evidence boundary.** A citation does not guarantee correct support for every statement. Scientific question answering is distinct from generating and validating new findings.

Compare with [PaperQA2](#compare-paperqa-paperqa2)

<a name="topic-research-campaigns"></a>

## How is a computational research result confirmed?

<a name="study-evidence-tree"></a>

### EvidenceTree

2026 · [EvidenceTree: An Auditable Confirmation Harness for Adaptive Scientific Agents](https://arxiv.org/abs/2612.02770v1) · [中文](../zh/fields/agents.md#study-evidence-tree)

The system registers a claim before revealing held-out results. The authors tracked false confirmations across 150 matched hyperparameter-search episodes on Iris.

- **What carries forward.** A ledger retains test plans, error allocations and outcomes so that the confirmation history can be replayed.
- **Evidence boundary.** The study observed no false confirmations in this experiment. Power was low, and validity depends on the test assumptions and protected outcomes.

Compare with [The AI Scientist](#compare-ai-scientist-evidence-tree)

<a name="study-agent-laboratory"></a>

### Agent Laboratory

2025 · [Agent Laboratory: Using LLM Agents as Research Assistants](https://arxiv.org/abs/2501.04227) · [中文](../zh/fields/agents.md#study-agent-laboratory)

Organizes literature review, computational experimentation and report writing around a researcher’s idea, with user feedback and intervention throughout the workflow.

- **What carries forward.** Experiment code, evaluation outputs, draft reports and researcher revisions.
- **Evidence boundary.** Evaluation primarily concerns computational machine-learning research, not automated wet-lab capability. Human feedback remains an important condition for report quality.

<a name="study-ai-scientist-v2"></a>

### AI Scientist-v2

2025 · [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · [中文](../zh/fields/agents.md#study-ai-scientist-v2)

Uses an experiment manager and agentic tree search to propose directions, run computational experiments, analyze results and write manuscripts, reducing reliance on manually prepared code templates.

- **What carries forward.** Experiment code, result logs, search branches and manuscript drafts.
- **Evidence boundary.** Humans selected initial ideas. One of three submissions met a workshop acceptance threshold and was subsequently withdrawn as planned. Review outcomes are not independent replication or general autonomous research capability.

Compare with [The AI Scientist](#compare-ai-scientist-ai-scientist-v2)

<a name="study-kosmos"></a>

### Kosmos

2025 · [Kosmos: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) · [中文](../zh/fields/agents.md#study-kosmos)

Coordinates literature search, data analysis and hypothesis iteration around a user goal and dataset using a shared structured world model, linking report statements to code or primary literature.

- **What carries forward.** Shared research state, analysis code, evidence links and reports.
- **Evidence boundary.** Case studies and statement-accuracy estimates do not validate every discovery. Collaborator time estimates are not controlled speedup experiments, and within-run memory is not weight self-improvement.

<a name="study-ai-scientist"></a>

### The AI Scientist

2024 · [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292v1) · [中文](../zh/fields/agents.md#study-ai-scientist)

Extends automation to experiment implementation, reporting, and review, making end-to-end research workflows testable.

- **What carries forward.** Experimental code, research outputs, and workflow artifacts; persistent inherited capability requires separate testing.
- **Evidence boundary.** A convincing or accepted paper is a workflow outcome, not by itself evidence of persistent research capability across tasks.

Compare with [Darwin Gödel Machine](#compare-ai-scientist-dgm), [AI Scientist-v2](#compare-ai-scientist-ai-scientist-v2), [EvidenceTree](#compare-ai-scientist-evidence-tree)

<a name="topic-skills-memory"></a>

## What is reused after an agent finishes a task?

<a name="study-reflexion"></a>

### Reflexion

2023 · [Reflexion: language agents with verbal reinforcement learning](https://doi.org/10.52202/075280-0377) · [中文](../zh/fields/agents.md#study-reflexion)

Retains feedback as textual experience for subsequent attempts.

- **What carries forward.** Verbal feedback and reflection memory.
- **Evidence boundary.** Benefits from retained memory content do not establish that the memory-building rule itself improved.

Compare with [Voyager](#compare-reflexion-voyager)

<a name="study-voyager"></a>

### Voyager

2023 · [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291v2) · [中文](../zh/fields/agents.md#study-voyager)

Turns experience into an executable skill library that later tasks retrieve and consume.

- **What carries forward.** An executable skill library.
- **Evidence boundary.** A growing skill library supports content accumulation, not an isolated improvement in the skill-learning rule; digital-environment results are not wet-lab validation.

Compare with [AI Physicist](physics.md#compare-ai-physicist-voyager), [Reflexion](#compare-reflexion-voyager) · Related fields · [Robotics and labs](robotics.md)

<a name="topic-improvers"></a>

## What changed the rule for generating future changes?

<a name="study-aide-squared"></a>

### AIDE²

2026 · [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457v1) · [中文](../zh/fields/agents.md#study-aide-squared)

A research agent edits its own code. A separate experiment compares an evolved agent and a human-engineered agent as improvers of the same starting researcher.

- **What carries forward.** Accepted agent code carries revised search strategies and memory management into later rounds.
- **Evidence boundary.** With three seeds per arm, the common-start test reached similar mean endpoints. The authors judged the comparison of improvers inconclusive.

Compare with [Darwin Gödel Machine](#compare-dgm-aide-squared), [Organon](#compare-aide-squared-organon) · [Survey, p. 65](../../paper/survey.pdf#page=65)

<a name="study-organon"></a>

### Organon

2026 · [Organon: From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046v1) · [中文](../zh/fields/agents.md#study-organon)

In the AHC026 algorithm-design task, the agent examined the performance of candidate programs, changed its rule for choosing parents and used that rule in later attempts within the same search.

- **What carries forward.** Candidate programs, run histories and the search and selection rules put into use.
- **Evidence boundary.** Several revisions were active together. The run log dates the rule change, while its individual contribution remains unmeasured.

Compare with [AIDE²](#compare-aide-squared-organon) · [Survey, p. 65](../../paper/survey.pdf#page=65) · Related fields · [Mathematics](math.md)

<a name="study-alphaevolve"></a>

### AlphaEvolve

2025 · [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131v1) · [中文](../zh/fields/agents.md#study-alphaevolve)

Co-evolves meta-prompts during program discovery; the survey extracts a tensor-decomposition ablation as a bounded process-package comparison.

- **What carries forward.** Candidate programs and co-evolved meta-prompts.
- **Evidence boundary.** The ablation does not isolate every component’s contribution or establish unlimited improvement.

Compare with [FunSearch](math.md#compare-funsearch-alphaevolve), [Program Search Economics](#compare-alphaevolve-search-economics) · Related fields · [Mathematics](math.md)

<a name="study-dgm"></a>

### Darwin Gödel Machine

2025 · [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954v3) · [中文](../zh/fields/agents.md#study-dgm)

Allows evolving agents to generate later modifications and compares this with a control that retains the initial meta-agent as modifier.

- **What carries forward.** Executable agent programs and the search archive.
- **Evidence boundary.** Reported realized costs differ between complete and baseline runs, supporting a process-package contrast rather than an isolated cost-matched improver effect.

Compare with [STOP](#compare-stop-dgm), [The AI Scientist](#compare-ai-scientist-dgm), [AIDE²](#compare-dgm-aide-squared)

<a name="study-stop"></a>

### STOP

2024 · [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304v3) · [中文](../zh/fields/agents.md#study-stop)

Applies an improver program to its own implementation and compares downstream computational utility; the survey records both positive and degrading variants.

- **What carries forward.** Executable improvement procedures.
- **Evidence boundary.** Transfer of a selected snapshot is not the expected performance of rerunning the entire generation process on new tasks; endpoints remain computational.

Compare with [Darwin Gödel Machine](#compare-stop-dgm) · Related fields · [Mathematics](math.md)

## Paired readings

<a name="compare-reflexion-voyager"></a>

### Textual and executable memory

[Reflexion](#study-reflexion) · [Voyager](#study-voyager)

Reflexion carries textual feedback into later attempts. Voyager stores executable skills that can be retrieved for new tasks.

<a name="compare-stop-dgm"></a>

### Improvers and return paths

[STOP](#study-stop) · [Darwin Gödel Machine](#study-dgm)

Read the control arms side by side. Different tasks, starting snapshots and realized costs affect the meaning of reported improvement.

<a name="compare-ai-scientist-dgm"></a>

### Workflow automation and method inheritance

[The AI Scientist](#study-ai-scientist) · [Darwin Gödel Machine](#study-dgm)

A computational report documents the outcome of an automated research workflow. An inherited code edit in DGM can also change the procedure that produces a later agent.

<a name="compare-paperqa-paperqa2"></a>

### Literature evidence synthesis

[PaperQA](#study-paperqa) · [PaperQA2](#study-paperqa2)

Track the unit of evidence from a retrieved passage through a multi-source answer to a possible contradiction between papers.

<a name="compare-researchagent-ai-co-scientist"></a>

### Hypotheses & review

[ResearchAgent](#study-researchagent) · [AI co-scientist](#study-ai-co-scientist)

Compare how ideas are derived from literature and how agents review hypotheses. Check which proposals received subsequent experimental assessment.

<a name="compare-ai-scientist-ai-scientist-v2"></a>

### Computational experiment planning

[The AI Scientist](#study-ai-scientist) · [AI Scientist-v2](#study-ai-scientist-v2)

Compare template-driven execution with tree-search planning and identify which stage supplies independent evidence for the final claim.

<a name="compare-alphaevolve-search-economics"></a>

### Search cost

[AlphaEvolve](#study-alphaevolve) · [Program Search Economics](math.md#study-search-economics)

The budget study provides context for interpreting reported gains from evolutionary program search.

<a name="compare-ai-scientist-evidence-tree"></a>

### Confirmation

[The AI Scientist](#study-ai-scientist) · [EvidenceTree](#study-evidence-tree)

These works invite comparison of experiment generation and the timing of access to confirmation data.

<a name="compare-dgm-aide-squared"></a>

### Comparing improvers

[Darwin Gödel Machine](#study-dgm) · [AIDE²](#study-aide-squared)

Both retain edits to agent code. AIDE² also tests versions in the role of the improver.

<a name="compare-aide-squared-organon"></a>

### Improver comparisons and run logs

[AIDE²](#study-aide-squared) · [Organon](#study-organon)

AIDE² compares two improvers from a common start. The Organon trace follows a particular rule into subsequent search.

[Return to the full catalog](../atlas-index.md)
