<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# 数学

[领域总览](../atlas-index.md) · [按证据主张阅读（英文）](../../../docs/evidence-map.md) · [综述 §9，第 42 页](../../../paper/survey.pdf#page=42) · [English](../../fields/math.md)

**验证器检查了什么，后来的求解器能够继承什么？** 定理演化图用文献中的定理关系提出猜想，再请数学家盲评。另一项程序搜索研究发现，把比较预算从尝试次数换成计算成本，方法排名也会变化。

| 按问题浏览 | 研究数 |
| --- | ---: |
| [哪些信息引导证明器找出可验证的推导？](#topic-proof-search) | 8 |
| [怎样选择并验证候选算法？](#topic-program-search) | 4 |
| [如何判断一个猜想是否值得继续研究？](#topic-conjectures) | 1 |

[查看 8 组研究对照](#paired-readings)

![不同的研究路径会产生候选猜想、经过检查的证明和可以复用的策略。](../../../assets/fields/math.png)

<a name="topic-proof-search"></a>

## 哪些信息引导证明器找出可验证的推导？

<a name="study-alphageometry2"></a>

### AlphaGeometry2

2025 · [Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2](https://arxiv.org/abs/2502.03544) · [English](../../fields/math.md#study-alphageometry2)

扩展几何形式语言和符号引擎，以语言模型提出辅助构造，并让搜索树共享知识，提升奥数几何题的可覆盖范围与求解能力。

- **可继承的成果。** 几何专用模型、形式语言、搜索机制与符号证明。
- **证据边界。** 成绩依赖几何问题的可形式化范围和评测集合；“金牌水平”不表示所有数学领域达到同等能力。

对照阅读 [AlphaGeometry](#compare-alphageometry-alphageometry2)

<a name="study-alphaproof"></a>

### AlphaProof

2025 · [Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y) · [English](../../fields/math.md#study-alphaproof)

在 Lean 中通过强化学习训练形式证明系统，并在测试时从目标变体中学习。论文分析了其对 2024 年 IMO 题目的形式证明表现。

- **可继承的成果。** 强化学习模型、可检查证明与针对目标的测试时训练状态。
- **证据边界。** 2025 年论文中，问题由人工形式化，部分推理耗时数天。与限时竞赛比较时需计入这些条件。

对照阅读 [DeepSeek-Prover-V2](#compare-deepseek-prover-v2-alphaproof)、[Theorem Evolution Graph](#compare-alphaproof-theorem-evolution-graph)

<a name="study-deepseek-prover-v2"></a>

### DeepSeek-Prover-V2

2025 · [DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801) · [English](../../fields/math.md#study-deepseek-prover-v2)

将复杂证明分解为形式子目标，用合成证明冷启动并以形式验证奖励强化学习，连接高层数学推理与 Lean 证明执行。

- **可继承的成果。** 子目标分解训练数据、完整形式证明与强化学习后的模型。
- **证据边界。** miniF2F 与 PutnamBench 等结果是特定形式基准表现；不能直接外推为开放研究数学能力。

对照阅读 [DeepSeek-Prover](#compare-deepseek-prover-deepseek-prover-v2)、[AlphaProof](#compare-deepseek-prover-v2-alphaproof)

<a name="study-alphageometry"></a>

### AlphaGeometry

2024 · [Solving olympiad geometry without human demonstrations](https://doi.org/10.1038/s41586-023-06747-5) · [English](../../fields/math.md#study-alphageometry)

从合成定理和证明学习辅助构造，再由符号推理约束几何求解结果。

- **可继承的成果。** 从合成证明数据学习的构造能力。
- **证据边界。** 结论适用于可表示的几何问题片段，不能扩展为所有奥数或所有数学问题。

对照阅读 [AlphaTensor](#compare-alphageometry-alphatensor)、[AlphaGeometry2](#compare-alphageometry-alphageometry2)

<a name="study-deepseek-prover"></a>

### DeepSeek-Prover

2024 · [DeepSeek-Prover: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/abs/2405.14333) · [English](../../fields/math.md#study-deepseek-prover)

通过自动形式化、筛选和证明生成建立大规模合成 Lean 数据，迭代训练模型，提高自动形式证明的成功率。

- **可继承的成果。** 合成形式命题与证明，以及经过微调的证明模型。
- **证据边界。** 证明检查器提供局部有效性信号；合成语料覆盖、形式化质量和评测泄漏控制仍决定泛化解释。

对照阅读 [DeepSeek-Prover-V2](#compare-deepseek-prover-deepseek-prover-v2)

<a name="study-lean-copilot"></a>

### Lean Copilot

2024 · [Lean Copilot: Large Language Models as Copilots for Theorem Proving in Lean](https://arxiv.org/abs/2404.12534) · [English](../../fields/math.md#study-lean-copilot)

将模型推理直接接入 Lean 工作流，提供证明步骤建议、目标补全和前提检索，让数学家参与选择与修正。

- **可继承的成果。** 可接入本地或云端模型的 Lean 工具，以及人机协作生成的证明。
- **证据边界。** 2024 为预印本首发年，后于 2025 年发表；工具辅助和局部自动化不等于无人参与的数学发现。

<a name="study-leandojo"></a>

### LeanDojo

2023 · [LeanDojo: Theorem Proving with Retrieval-Augmented Language Models](https://arxiv.org/abs/2306.15626) · [English](../../fields/math.md#study-leandojo)

提供与 Lean 交互的数据和工具，并以 ReProver 检索相关前提来生成证明策略；基准特别评估对未见前提的泛化。

- **可继承的成果。** Lean 交互工具、证明语料、检索器和策略生成模型。
- **证据边界。** 基准覆盖特定 Lean 库与数据划分；形式检查保证所给命题的证明有效，不保证自然语言命题被忠实形式化。

对照阅读 [DeepMath](#compare-deepmath-leandojo)

<a name="study-deepmath"></a>

### DeepMath

2016 · [DeepMath - Deep Sequence Models for Premise Selection](https://arxiv.org/abs/1606.04442) · [English](../../fields/math.md#study-deepmath)

用深度序列模型从大量已知定理中选择相关前提，辅助自动定理证明器在 Mizar 形式化数学库中搜索证明。

- **可继承的成果。** 前提选择模型、训练数据与可复用证明前提。
- **证据边界。** 神经模型筛选前提，最终证明仍依赖符号证明器；这不是自然语言数学问题的通用自主求解。

对照阅读 [LeanDojo](#compare-deepmath-leandojo)

<a name="topic-program-search"></a>

## 怎样选择并验证候选算法？

<a name="study-search-economics"></a>

### Program Search Economics

2026 · [The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve](https://arxiv.org/abs/2612.04951v1) · [English](../../fields/math.md#study-search-economics)

在同一环境中比较七种程序搜索方法。以尝试次数计费与以计算成本计费时，方法排名发生了变化。

- **可继承的成果。** 每条搜索链保留已评分的候选程序，可从表现较好的程序继续修改。
- **证据边界。** 20 个任务中有 10 个接近饱和。多随机种子的比较集中在六个任务上，结论取决于成本单位与模型。

对照阅读 [AlphaEvolve](agents.md#compare-alphaevolve-search-economics) · 相关领域 · [科学智能体](agents.md)

<a name="study-funsearch"></a>

### FunSearch

2024 · [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) · [English](../../fields/math.md#study-funsearch)

结合语言模型与程序搜索，保留可执行程序来发现数学构造。

- **可继承的成果。** 可执行程序及候选程序库。
- **证据边界。** 构造通过验证不代表达到全局最优，也不能直接推断研究方法本身持续改进。

对照阅读 [AlphaTensor](#compare-alphatensor-funsearch)、[AlphaEvolve](#compare-funsearch-alphaevolve) · 相关领域 · [科学智能体](agents.md)

<a name="study-alphadev"></a>

### AlphaDev

2023 · [Faster sorting algorithms discovered using deep reinforcement learning](https://doi.org/10.1038/s41586-023-06004-9) · [English](../../fields/math.md#study-alphadev)

以强化学习发现排序计算例程，部分结果进入软件库。

- **可继承的成果。** 经过验证的计算例程。
- **证据边界。** 软件库层面的效率收益不能单独证明研究过程自身的递归加速。

<a name="study-alphatensor"></a>

### AlphaTensor

2022 · [Discovering faster matrix multiplication algorithms with reinforcement learning](https://doi.org/10.1038/s41586-022-05172-4) · [English](../../fields/math.md#study-alphatensor)

用强化学习搜索矩阵乘法对应的张量分解，得到可通过代数检查的算法。

- **可继承的成果。** 搜索策略与可执行的矩阵乘法算法。
- **证据边界。** 算法有效或计算基础设施获益，不等于生成这些算法的研究系统已经加速自我改进。

对照阅读 [FunSearch](#compare-alphatensor-funsearch)、[AlphaGeometry](#compare-alphageometry-alphatensor)

<a name="topic-conjectures"></a>

## 如何判断一个猜想是否值得继续研究？

<a name="study-theorem-evolution-graph"></a>

### Theorem Evolution Graph

2026 · [Guiding AI Agents to Generate Conjectures by Encoding How Theorems Build on One Another](https://arxiv.org/abs/2611.19108v1) · [English](../../fields/math.md#study-theorem-evolution-graph)

从种子论文的引文追踪定理的假设和结论如何改变，再据此提出猜想。一位参与盲评的数学家在 12 次选择中有 8 次更喜欢图引导的猜想。

- **可继承的成果。** 本轮从文献整理出的定理及其关系，供后续提出猜想时查阅。
- **证据边界。** 专家评估的是猜想是否值得追问。其真伪和最终数学价值仍需证明、反例与后续研究。

对照阅读 [AlphaProof](#compare-alphaproof-theorem-evolution-graph) · [综述第 45 页](../../../paper/survey.pdf#page=45) · 相关领域 · [科学智能体](agents.md)

<a name="paired-readings"></a>

## 对照阅读

<a name="compare-alphatensor-funsearch"></a>

### 可检查的程序发现

[AlphaTensor](#study-alphatensor) · [FunSearch](#study-funsearch)

两者提供可检查的数学或算法产物；连线不是引用关系。

<a name="compare-funsearch-alphaevolve"></a>

### 程序搜索与过程编辑

[FunSearch](#study-funsearch) · [AlphaEvolve](agents.md#study-alphaevolve)

本文把可执行程序保留与元提示共同演化并列，说明产物和过程的不同更新层级。

<a name="compare-alphageometry-alphatensor"></a>

### 强验证与受限范围

[AlphaGeometry](#study-alphageometry) · [AlphaTensor](#study-alphatensor)

两者都依赖强检查，但验证覆盖的对象和科学意义边界不同。

<a name="compare-deepmath-leandojo"></a>

### 前提选择

[DeepMath](#study-deepmath) · [LeanDojo](#study-leandojo)

两项工作都将相关前提筛选作为自动证明的关键接口；此线表示主题连续性，不主张直接技术继承。

<a name="compare-deepseek-prover-deepseek-prover-v2"></a>

### 可检验训练数据

[DeepSeek-Prover](#study-deepseek-prover) · [DeepSeek-Prover-V2](#study-deepseek-prover-v2)

将合成形式证明的训练路径与后续子目标分解和强化学习并置，展示研究问题的延续。

<a name="compare-deepseek-prover-v2-alphaproof"></a>

### 形式验证奖励

[DeepSeek-Prover-V2](#study-deepseek-prover-v2) · [AlphaProof](#study-alphaproof)

二者都利用形式系统提供奖励或检查信号，适合比较训练与测试时计算；不表示彼此依赖。

<a name="compare-alphageometry-alphageometry2"></a>

### 几何表达与搜索

[AlphaGeometry](#study-alphageometry) · [AlphaGeometry2](#study-alphageometry2)

两代几何系统可用于比较形式语言覆盖、辅助构造和搜索设计的演化。

<a name="compare-alphaproof-theorem-evolution-graph"></a>

### 猜想与证明

[AlphaProof](#study-alphaproof) · [Theorem Evolution Graph](#study-theorem-evolution-graph)

可以分别观察数学家如何选择问题，以及证明检查器如何核验命题。

[返回研究索引](../atlas-index.md)
