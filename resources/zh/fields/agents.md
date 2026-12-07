<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# 科学智能体

[领域总览](../atlas-index.md) · [按证据主张阅读（英文）](../../../docs/evidence-map.md) · [综述 §13，第 68 页](../../../paper/survey.pdf#page=68) · [English](../../fields/agents.md)

**后期系统是自己更善于解题，还是也能让同一个起始系统学到更多？** AIDE² 让两个版本从同一起点改进研究程序，每组运行三次，仍难判定哪个改进器更好。EvidenceTree 让读者追溯每项主张何时登记、之后见到了哪些验证结果。

| 按问题浏览 | 研究数 |
| --- | ---: |
| [哪些证据支持提出的假设或文献结论？](#topic-literature-hypotheses) | 4 |
| [如何独立检验计算研究的结果？](#topic-research-campaigns) | 5 |
| [智能体在完成一次任务后保留了什么？](#topic-skills-memory) | 2 |
| [产生后续修改的规则是怎样改变的？](#topic-improvers) | 5 |

[查看 10 组研究对照](#paired-readings)

![早期和后期改进程序分别修订同一起始研究系统的副本。另一项比较则改变产生这些程序的学习历史。](../../../assets/common-start.zh-CN.png)

<a name="topic-literature-hypotheses"></a>

## 哪些证据支持提出的假设或文献结论？

<a name="study-ai-co-scientist"></a>

### AI co-scientist

2025 · [Towards an AI co-scientist](https://arxiv.org/abs/2502.18864v1) · [English](../../fields/agents.md#study-ai-co-scientist)

智能体根据研究者给出的目标提出、讨论并排序假设。作者对其中部分假设进行了后续实验。

- **可继承的成果。** 带论证的研究假设、评审记录与迭代候选。
- **证据边界。** 2025 年 v1 报告检验了选定假设。有关更广泛自主发现或持久方法改进的主张还需要独立的纵向检验。

对照阅读 [ResearchAgent](#compare-researchagent-ai-co-scientist) · 相关领域 · [生命科学](bio.md)

<a name="study-paperqa2"></a>

### PaperQA2

2024 · [Language agents achieve superhuman synthesis of scientific knowledge](https://arxiv.org/abs/2409.13740) · [English](../../fields/agents.md#study-paperqa2)

扩展文献搜索、证据综合与矛盾识别流程，在 LitQA2 及论文报告的人机评测中分析科研知识综合能力。

- **可继承的成果。** 可追溯的文献综合、潜在矛盾与评测数据。
- **证据边界。** 标题中的比较限于特定任务与参与者；发现文献陈述相互矛盾并不能决定哪项科学主张为真。

对照阅读 [PaperQA](#compare-paperqa-paperqa2)

<a name="study-researchagent"></a>

### ResearchAgent

2024 · [ResearchAgent: Iterative Research Idea Generation over Scientific Literature with Large Language Models](https://arxiv.org/abs/2404.07738) · [English](../../fields/agents.md#study-researchagent)

以核心论文、学术图谱和实体知识扩展研究背景，利用评审智能体反复修订研究问题、方法和实验设想。

- **可继承的成果。** 研究想法、背景证据和多轮评审反馈。
- **证据边界。** 2024 为预印本首发年，NAACL 论文发表于 2025；人类或模型对想法的评分不是实验确认的科学结果。

对照阅读 [AI co-scientist](#compare-researchagent-ai-co-scientist)

<a name="study-paperqa"></a>

### PaperQA

2023 · [PaperQA: Retrieval-Augmented Generative Agent for Scientific Research](https://arxiv.org/abs/2312.07559) · [English](../../fields/agents.md#study-paperqa)

将全文检索、相关性判断和检索增强生成组合为科研问答智能体，并通过 LitQA 评估需要科学文献支持的问题。

- **可继承的成果。** 检索证据、带引文回答与文献问答评测。
- **证据边界。** 存在引用不代表每个陈述都被正确支持；科学问答能力不等于提出和验证新科学结论。

对照阅读 [PaperQA2](#compare-paperqa-paperqa2)

<a name="topic-research-campaigns"></a>

## 如何独立检验计算研究的结果？

<a name="study-evidence-tree"></a>

### EvidenceTree

2026 · [EvidenceTree: An Auditable Confirmation Harness for Adaptive Scientific Agents](https://arxiv.org/abs/2612.02770v1) · [English](../../fields/agents.md#study-evidence-tree)

先登记待检验的主张，再开放留出结果。研究者在 Iris 超参数搜索中用 150 组配对试验追踪错误确认。

- **可继承的成果。** 保存检验方案、误差预算和历次结果，读者可以重放确认过程。
- **证据边界。** 该实验中未出现错误确认，但检验功效较低。结论依赖检验假设和留出数据的独立性。

对照阅读 [The AI Scientist](#compare-ai-scientist-evidence-tree)

<a name="study-agent-laboratory"></a>

### Agent Laboratory

2025 · [Agent Laboratory: Using LLM Agents as Research Assistants](https://arxiv.org/abs/2501.04227) · [English](../../fields/agents.md#study-agent-laboratory)

从研究者提出的问题出发，组织文献综述、计算实验和报告写作，并允许用户在各阶段反馈和干预。

- **可继承的成果。** 实验代码、评估输出、报告草稿与研究者修订意见。
- **证据边界。** 主要评估机器学习计算研究，未证明自动化湿实验能力；人类反馈仍是报告质量的重要条件。

<a name="study-ai-scientist-v2"></a>

### AI Scientist-v2

2025 · [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) · [English](../../fields/agents.md#study-ai-scientist-v2)

以实验管理器和智能体树搜索生成研究方向、运行计算实验、分析结果并撰写论文，减少对人工预设代码模板的依赖。

- **可继承的成果。** 实验代码、结果日志、搜索分支和论文草稿。
- **证据边界。** 人类选择了初始研究想法；三篇投稿中一篇达到工作坊接收门槛，后按计划撤稿。审稿结果不等于独立复现或通用自主科研能力。

对照阅读 [The AI Scientist](#compare-ai-scientist-ai-scientist-v2)

<a name="study-kosmos"></a>

### Kosmos

2025 · [Kosmos: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) · [English](../../fields/agents.md#study-kosmos)

围绕用户目标与数据集，用共享结构化世界模型协调文献搜索、数据分析和假设迭代，并将报告陈述连接到代码或原始文献。

- **可继承的成果。** 共享研究状态、分析代码、证据链接与报告。
- **证据边界。** 论文案例和陈述准确率不证明所有发现成立；协作者估计的时间节省不是受控加速实验，运行内记忆不等于权重自改进。

<a name="study-ai-scientist"></a>

### The AI Scientist

2024 · [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292v1) · [English](../../fields/agents.md#study-ai-scientist)

将自动化扩展到实验实现、结果报告和评审，使端到端研究工作流成为可测试对象。

- **可继承的成果。** 实验代码、研究输出及工作流产物；持续继承能力需另行检验。
- **证据边界。** 有说服力的论文或被接收的论文是工作流结果，不单独证明跨任务的持久研究能力。

对照阅读 [Darwin Gödel Machine](#compare-ai-scientist-dgm)、[AI Scientist-v2](#compare-ai-scientist-ai-scientist-v2)、[EvidenceTree](#compare-ai-scientist-evidence-tree)

<a name="topic-skills-memory"></a>

## 智能体在完成一次任务后保留了什么？

<a name="study-reflexion"></a>

### Reflexion

2023 · [Reflexion: language agents with verbal reinforcement learning](https://doi.org/10.52202/075280-0377) · [English](../../fields/agents.md#study-reflexion)

把反馈保留为可供后续尝试使用的文本经验。

- **可继承的成果。** 语言反馈与反思记忆。
- **证据边界。** 记忆内容带来的收益不等同于记忆构建规则本身变得更好。

对照阅读 [Voyager](#compare-reflexion-voyager)

<a name="study-voyager"></a>

### Voyager

2023 · [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291v2) · [English](../../fields/agents.md#study-voyager)

将经历转化为可执行技能库，后续任务检索并消费先前技能。

- **可继承的成果。** 可执行技能库。
- **证据边界。** 技能库扩大支持内容累积；不能单独识别更好的技能学习规则，数字环境结果也不是湿实验验证。

对照阅读 [AI Physicist](physics.md#compare-ai-physicist-voyager)、[Reflexion](#compare-reflexion-voyager) · 相关领域 · [机器人与自动化实验室](robotics.md)

<a name="topic-improvers"></a>

## 产生后续修改的规则是怎样改变的？

<a name="study-aide-squared"></a>

### AIDE²

2026 · [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457v1) · [English](../../fields/agents.md#study-aide-squared)

让研究智能体改写自身代码，并比较新旧版本在共同起点上改进同一研究程序的能力。

- **可继承的成果。** 被选中的研究智能体代码，包括调整后的搜索策略与记忆管理。
- **证据边界。** 共同起点试验每组只有三个随机种子。两组终点均值接近，作者认为改进器孰优仍无定论。

对照阅读 [Darwin Gödel Machine](#compare-dgm-aide-squared)、[Organon](#compare-aide-squared-organon) · [综述第 65 页](../../../paper/survey.pdf#page=65)

<a name="study-organon"></a>

### Organon

2026 · [Organon: From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046v1) · [English](../../fields/agents.md#study-organon)

在 AHC026 算法竞赛任务上，系统分析了历次候选程序的表现，随后调整父代选择规则，并在同一次搜索中实际使用了新规则。

- **可继承的成果。** 候选程序、运行记录以及已经启用的搜索和选择规则。
- **证据边界。** 多种修改同时发生。这条运行轨迹能定位规则何时开始起作用，但缺少单独关闭该修改的对照。

对照阅读 [AIDE²](#compare-aide-squared-organon) · [综述第 65 页](../../../paper/survey.pdf#page=65) · 相关领域 · [数学](math.md)

<a name="study-alphaevolve"></a>

### AlphaEvolve

2025 · [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131v1) · [English](../../fields/agents.md#study-alphaevolve)

在程序发现过程中共同演化元提示；综述提取张量分解消融作为有边界的过程组合比较。

- **可继承的成果。** 程序候选及共同演化的元提示。
- **证据边界。** 该消融不能识别所有组件的独立贡献，也不能建立无限改进的结论。

对照阅读 [FunSearch](math.md#compare-funsearch-alphaevolve)、[Program Search Economics](#compare-alphaevolve-search-economics) · 相关领域 · [数学](math.md)

<a name="study-dgm"></a>

### Darwin Gödel Machine

2025 · [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954v3) · [English](../../fields/agents.md#study-dgm)

让演化中的智能体生成后续修改，并与始终由初始元智能体修改的对照比较。

- **可继承的成果。** 可执行智能体程序及搜索存档。
- **证据边界。** 综述记录的完整运行与基线实际成本不同，因此支持过程组合的比较，不能视为总成本匹配的独立改进器效应。

对照阅读 [STOP](#compare-stop-dgm)、[The AI Scientist](#compare-ai-scientist-dgm)、[AIDE²](#compare-dgm-aide-squared)

<a name="study-stop"></a>

### STOP

2024 · [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304v3) · [English](../../fields/agents.md#study-stop)

让改进程序作用于自身实现，比较后续计算任务上的改进效用；综述同时记录正向和退化结果。

- **可继承的成果。** 可执行的改进程序。
- **证据边界。** 选定快照的迁移不代表完整生成过程在新任务上的期望表现；终点仍是计算任务而非经验科学发现。

对照阅读 [Darwin Gödel Machine](#compare-stop-dgm) · 相关领域 · [数学](math.md)

<a name="paired-readings"></a>

## 对照阅读

<a name="compare-reflexion-voyager"></a>

### 文本记忆与可执行记忆

[Reflexion](#study-reflexion) · [Voyager](#study-voyager)

Reflexion 将文字反馈带入后续尝试，Voyager 则保存可供新任务检索的可执行技能。

<a name="compare-stop-dgm"></a>

### 改进器与返回路径

[STOP](#study-stop) · [Darwin Gödel Machine](#study-dgm)

两者用不同对照触及改进过程，需保留任务、快照与实际成本的差别。

<a name="compare-ai-scientist-dgm"></a>

### 工作流自动化与方法继承

[The AI Scientist](#study-ai-scientist) · [Darwin Gödel Machine](#study-dgm)

主题连线对比自动化科研产物与可执行过程的修改；不表示AI Scientist是DGM的前身。

<a name="compare-paperqa-paperqa2"></a>

### 文献证据综合

[PaperQA](#study-paperqa) · [PaperQA2](#study-paperqa2)

将科研问答与多证据综合、矛盾识别放在同一条证据检索主题路径。

<a name="compare-researchagent-ai-co-scientist"></a>

### 假设与评审

[ResearchAgent](#study-researchagent) · [AI co-scientist](#study-ai-co-scientist)

比较文献驱动构思和多智能体假设评审；连线不表示已经建立相同的实验验证能力。

<a name="compare-ai-scientist-ai-scientist-v2"></a>

### 计算实验规划

[The AI Scientist](#study-ai-scientist) · [AI Scientist-v2](#study-ai-scientist-v2)

比较自动计算研究流程中的模板化执行与树搜索实验规划，保持验证边界可见。

<a name="compare-alphaevolve-search-economics"></a>

### 搜索成本

[AlphaEvolve](#study-alphaevolve) · [Program Search Economics](math.md#study-search-economics)

阅读演化搜索的结果时，可对照预算计量单位如何影响排名。

<a name="compare-ai-scientist-evidence-tree"></a>

### 实验确认

[The AI Scientist](#study-ai-scientist) · [EvidenceTree](#study-evidence-tree)

从自动生成实验的流程，追踪确认数据何时首次对智能体开放。

<a name="compare-dgm-aide-squared"></a>

### 改进器的比较

[Darwin Gödel Machine](#study-dgm) · [AIDE²](#study-aide-squared)

两项工作都保留智能体的代码修改，AIDE² 进一步比较不同版本作为改进器的能力。

<a name="compare-aide-squared-organon"></a>

### 改进器与运行轨迹

[AIDE²](#study-aide-squared) · [Organon](#study-organon)

AIDE² 从共同起点比较两个改进器。Organon 的运行日志则记录一条规则如何进入后续搜索。

[返回研究索引](../atlas-index.md)
