<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# 化学

[领域总览](../atlas-index.md) · [按证据主张阅读（英文）](../../../docs/evidence-map.md) · [综述 §5，第 20 页](../../../paper/survey.pdf#page=20) · [English](../../fields/chemistry.md)

**一次测量怎样改变下一项化学研究决策？** 有些研究预测反应产物，有些把预测送进实验室，再用实测性质更新模型。沿着后者的记录，可以看到哪一次测量改变了下一轮的选择。

| 按问题浏览 | 研究数 |
| --- | ---: |
| [分子预测模型学到了什么？](#topic-prediction) | 6 |
| [怎样检验候选分子和合成路线？](#topic-molecules) | 5 |
| [哪些观测改变了下一次实验？](#topic-experiments) | 5 |
| [化学研究流程中的哪些部分可以复用？](#topic-workflows) | 6 |

[查看 5 组研究对照](#paired-readings)

![反应记录把产物鉴定和性质测量与依赖这些结果的后续决策联系起来。](../../../assets/fields/chemistry.png)

<a name="topic-prediction"></a>

## 分子预测模型学到了什么？

<a name="study-unimol"></a>

### Uni-Mol

2023 · [Uni-Mol: A Universal 3D Molecular Representation Learning Framework](https://iclr.cc/virtual/2023/poster/11617) · [English](../../fields/chemistry.md#study-unimol)

用原子类型与坐标预训练分子和蛋白口袋模型，支持性质、构象及配体—口袋距离预测。

- **可继承的成果。** 三维分子与蛋白口袋表征。
- **证据边界。** 结果依赖构象质量；结合几何不等于实验测得的亲和力、选择性与活性。

相关领域 · [生命科学](bio.md)

<a name="study-chemberta2"></a>

### ChemBERTa-2

2022 · [ChemBERTa-2: Towards Chemical Foundation Models](https://arxiv.org/abs/2209.01712v1) · [English](../../fields/chemistry.md#study-chemberta2)

以规范 SMILES 编码分子，对比掩码词元预训练与 200 个 RDKit 描述符回归预训练。

- **可继承的成果。** 可迁移的分子表征参数。
- **证据边界。** 骨架划分后的迁移效果依任务变化；仅有结构的输入未规定实验测定与合成语境。

<a name="study-molecular-transformer"></a>

### Molecular Transformer

2019 · [Molecular Transformer: A Model for Uncertainty-Calibrated Chemical Reaction Prediction](https://doi.org/10.1021/acscentsci.9b00576) · [English](../../fields/chemistry.md#study-molecular-transformer)

把反应物到产物的映射表述为 SMILES 序列翻译，利用注意力网络预测反应结果并评估预测置信度。

- **可继承的成果。** 反应预测模型、产物候选与可供下游使用的置信度。
- **证据边界。** 预测产物及其置信度不等于完整实验程序、收率或实际可行性；论文中的校准结论应限定在其评测数据范围内。

对照阅读 [ChemCrow](#compare-molecular-transformer-chemcrow)

<a name="study-moleculenet"></a>

### MoleculeNet

2018 · [MoleculeNet: a benchmark for molecular machine learning](https://pubs.rsc.org/en/content/articlehtml/2018/sc/c7sc02664a) · [English](../../fields/chemistry.md#study-moleculenet)

整理多类分子数据集、划分方法和指标，结合 DeepChem 实现，为性质预测方法提供可比较的评测基础。

- **可继承的成果。** 标准化数据处理、任务划分、评价指标与基线实现。
- **证据边界。** 按 2018 年期刊卷期归档，在线发表为 2017 年。基准性能依赖数据稀缺、类别不平衡和划分方式，不能直接代表临床效用。

相关领域 · [生命科学](bio.md)

<a name="study-mpnn"></a>

### MPNN

2017 · [Neural Message Passing for Quantum Chemistry](https://proceedings.mlr.press/v70/gilmer17a.html) · [English](../../fields/chemistry.md#study-mpnn)

用消息传递与图级读出统一多种分子图网络，学习分子量子化学性质的预测映射。

- **可继承的成果。** 消息传递抽象、图网络参数与量子性质代理模型。
- **证据边界。** 模型近似训练数据对应的量子化学性质；在选定分子基准上的误差不能直接推广到任意化学空间、反应机制或电子结构问题。

对照阅读 [Neural fingerprints](#compare-neural-fingerprints-mpnn) · 相关领域 · [材料科学](materials.md)、[物理](physics.md)

<a name="study-neural-fingerprints"></a>

### Neural fingerprints

2015 · [Convolutional Networks on Graphs for Learning Molecular Fingerprints](https://proceedings.neurips.cc/paper/2015/hash/f9be311e65d81a9ad8150a60844bb94c-Abstract.html) · [English](../../fields/chemistry.md#study-neural-fingerprints)

把固定分子指纹中的离散操作转为可微图卷积，从分子图端到端学习适用于性质预测的表示。

- **可继承的成果。** 可学习的分子图表示及与目标任务联合训练的模型。
- **证据边界。** 监督性质预测的改进依赖数据和划分方式；可学习指纹属于表示方法，不能单凭基准成绩证明实际合成或药物发现成功。

对照阅读 [MPNN](#compare-neural-fingerprints-mpnn)

<a name="topic-molecules"></a>

## 怎样检验候选分子和合成路线？

<a name="study-graphaf"></a>

### GraphAF

2020 · [GraphAF: a Flow-based Autoregressive Model for Molecular Graph Generation](https://iclr.cc/virtual_2020/poster_S1esMkHYPr.html) · [English](../../fields/chemistry.md#study-graphaf)

将流模型与自回归图生成结合，逐步添加原子和键并检查价态，同时支持奖励导向的分子性质优化。

- **可继承的成果。** 图生成密度模型、生成策略与优化后的候选分子。
- **证据边界。** 价态检查保证的是指定图规则下的合法性，不能替代合成路线、稳定性或安全性检验；性质优化仍取决于所用奖励。

对照阅读 [GuacaMol](#compare-guacamol-graphaf)

<a name="study-gentrl"></a>

### GENTRL

2019 · [Deep learning enables rapid identification of potent DDR1 kinase inhibitors](https://doi.org/10.1038/s41587-019-0224-x) · [English](../../fields/chemistry.md#study-gentrl)

以生成式张量强化学习设计 DDR1 激酶抑制剂，将候选生成连接到生化、细胞和部分动物药代实验。

- **可继承的成果。** 面向目标的生成模型、候选分子与实验测定结果。
- **证据边界。** 这是针对特定靶点的临床前证据，不代表临床疗效或通用药物发现能力；快速完成工作流也不等于方法持续自我改进。

相关领域 · [生命科学](bio.md)

<a name="study-guacamol"></a>

### GuacaMol

2019 · [GuacaMol: Benchmarking Models for de Novo Molecular Design](https://doi.org/10.1021/acs.jcim.8b00839) · [English](../../fields/chemistry.md#study-guacamol)

为分子生成建立分布学习与目标导向任务，统一评估分子有效性、新颖性、分布匹配和目标优化。

- **可继承的成果。** 公开任务定义、评价函数、基线与可重复的比较流程。
- **证据边界。** 化学表示有效性或高目标分数不能自动保证可合成性、实测活性或安全性；这些指标是生成模型的评测代理。

对照阅读 [GraphAF](#compare-guacamol-graphaf)

<a name="study-neural-retrosynthesis"></a>

### Neural retrosynthesis

2018 · [Planning chemical syntheses with deep neural networks and symbolic AI](https://doi.org/10.1038/nature25978) · [English](../../fields/chemistry.md#study-neural-retrosynthesis)

以神经网络指导反应扩展与筛选，将蒙特卡洛树搜索用于多步逆合成，并通过专家比较评价生成路线。

- **可继承的成果。** 反应策略网络、路线搜索程序与候选合成路线。
- **证据边界。** 专家认为合理的路线不等于每一步都经前瞻实验验证；搜索树中的递归扩展也不是系统递归改进自身方法。

<a name="study-reinvent"></a>

### REINVENT

2017 · [Molecular de-novo design through deep reinforcement learning](https://doi.org/10.1186/s13321-017-0235-x) · [English](../../fields/chemistry.md#study-reinvent)

在预训练 SMILES 生成模型上加入奖励引导，通过强化学习把分子生成偏向用户定义的目标，同时保留先验化学表示。

- **可继承的成果。** 预训练先验、奖励适配后的生成策略与候选分子。
- **证据边界。** 奖励函数中的预测活性或性质属于优化代理；策略提高这些分数不等于候选已完成实验验证，也不证明奖励本身被改进。

<a name="topic-experiments"></a>

## 哪些观测改变了下一次实验？

<a name="study-color-formulation-testbed"></a>

### Color formulation testbed

2026 · [A Physical Testbed for Self-Driving Laboratories: Comparing Bayesian and Agentic Optimization in a Minimal Closed-Loop Color Formulation Task](https://arxiv.org/abs/2611.11690v1) · [English](../../fields/chemistry.md#study-color-formulation-testbed)

在同一台真实设备上，比较两种优化器用多少次配色实验能达到目标吸收光谱。团队完成了六轮独立实验，各含 48 次配制与测量。

- **可继承的成果。** 当轮得到的配方与光谱进入实验历史，用来选择下一次配比。
- **证据边界。** 报告的迭代节省取决于颜色目标。这些简单混合实验没有测试优化器能否在新化学反应上继续提高效率。

对照阅读 [ChemOS](#compare-chemos-color-formulation-testbed) · 相关领域 · [机器人与自动化实验室](robotics.md)

<a name="study-koscher"></a>

### Molecular discovery loop

2023 · [Autonomous, multiproperty-driven molecular discovery: From predictions to measurements and back](https://doi.org/10.1126/science.adi1407) · [English](../../fields/chemistry.md#study-koscher)

连接分子生成、多步合成、纯化和测量；新增测量重训性质预测器并影响后续设计。

- **可继承的成果。** 实验测量、更新的性质预测集成与不确定性。
- **证据边界。** 误差降低限于探索过的骨架族；未用等预算冻结预测器对照分离重训的发现效率贡献。

相关领域 · [机器人与自动化实验室](robotics.md)

<a name="study-bayesian-reaction-optimization"></a>

### Bayesian reaction optimization

2021 · [Bayesian reaction optimization as a tool for chemical synthesis](https://doi.org/10.1038/s41586-021-03213-y) · [English](../../fields/chemistry.md#study-bayesian-reaction-optimization)

将贝叶斯优化用于反应条件选择，结合实验数据和与化学专家的比较，研究有限实验预算下的优化效率。

- **可继承的成果。** 反应实验数据、更新的代理模型与条件选择程序。
- **证据边界。** 对给定反应目标的高效搜索不能保证跨反应迁移；固定贝叶斯优化规则下的后验更新，也不同于学习新的优化方法。

相关领域 · [机器人与自动化实验室](robotics.md)

<a name="study-mobile-chemist"></a>

### Mobile chemist

2020 · [A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) · [English](../../fields/chemistry.md#study-mobile-chemist)

贝叶斯搜索指导 688 次实验，在声明的搜索空间内得到相对初始配方六倍活性的光催化剂配方。

- **可继承的成果。** 活性测量与贝叶斯搜索状态。
- **证据边界。** 结果展示固定搜索方法的化学收益，不能据此声称优化方法本身递归改进。

对照阅读 [ChemOS](#compare-chemos-mobile-chemist) · 相关领域 · [机器人与自动化实验室](robotics.md)、[能源](energy.md)

<a name="study-granda"></a>

### Reactivity search

2018 · [Controlling an organic synthesis robot with machine learning to search for new reactivity](https://doi.org/10.1038/s41586-018-0307-8) · [English](../../fields/chemistry.md#study-granda)

累积反应记录重新拟合 LDA 预测器，重新排序尚未实验的组合；NMR 与 IR 支持反应性判别。

- **可继承的成果。** 反应性记录与更新的 LDA 模型。
- **证据边界。** 回顾性评估不等于冻结预测器的活动对照；2019 更正修改了化合物 22 的结构与机制解释。

相关领域 · [机器人与自动化实验室](robotics.md)

<a name="topic-workflows"></a>

## 化学研究流程中的哪些部分可以复用？

<a name="study-admet-evo"></a>

### ADMET-EvO

2026 · [ADMET-EvO: a self-evolving scientific agent for sustained research across heterogeneous tasks](https://arxiv.org/abs/2609.10121v2) · [English](../../fields/chemistry.md#study-admet-evo)

以终点契约定义实验语境、测量与评估划分；证据判定指导训练数据、表征和预测模型的干预。

- **可继承的成果。** 预测配方与支持、拒绝或未决的干预证据。
- **证据边界。** 报告的拟合耗时减少属于选中配方的效率，不是端到端研究成本或连续改进器之间的增益。

相关领域 · [生命科学](bio.md)、[科学智能体](agents.md)

<a name="study-molrsi"></a>

### MolRSI

2026 · [Molrsi: A recursive self-improving ai agent for molecular discovery](https://arxiv.org/abs/2610.39714v2) · [English](../../fields/chemistry.md#study-molrsi)

用解法、修订与执行记忆指导预测工作流搜索；等目标搜索预算的对照支持经验包的跨任务收益。

- **可继承的成果。** 可执行配置、修改结果、失败修复与资源记录。
- **证据边界。** 组件效应仍耦合；抗菌数据集高度共享分子，不能由此推出向新化合物集合迁移。

相关领域 · [生命科学](bio.md)、[科学智能体](agents.md)

<a name="study-chemcrow"></a>

### ChemCrow

2024 · [Augmenting large language models with chemistry tools](https://doi.org/10.1038/s42256-024-00832-8) · [English](../../fields/chemistry.md#study-chemcrow)

将大语言模型与化学专用工具连接，支持化学任务规划和执行，并展示包含合成与分子发现的实例。

- **可继承的成果。** 工具接口、任务执行轨迹以及化学工作流输出。
- **证据边界。** 工具调用与示例任务完成证明的是特定工作流能力；若没有持久更新及独立测试，不能据此认定系统获得可迁移的自我改进。

对照阅读 [Molecular Transformer](#compare-molecular-transformer-chemcrow) · 相关领域 · [科学智能体](agents.md)、[机器人与自动化实验室](robotics.md)

<a name="study-coscientist"></a>

### Coscientist

2023 · [Autonomous chemical research with large language models](https://doi.org/10.1038/s41586-023-06792-0) · [English](../../fields/chemistry.md#study-coscientist)

把自然语言指令与检索到的文档连接到实验室操作，形成化学规划和执行接口。

- **可继承的成果。** 操作计划、文档上下文与执行记录。
- **证据边界。** 工具协调与自动执行不能单独证明保留能力或改进器的增益。

相关领域 · [科学智能体](agents.md)、[机器人与自动化实验室](robotics.md)

<a name="study-chemos"></a>

### ChemOS

2020 · [ChemOS: An orchestration software to democratize autonomous discovery](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0229862) · [English](../../fields/chemistry.md#study-chemos)

以模块化软件连接实验设备、优化算法和数据管理，支持不同自动化程度的远程及分布式发现工作流。

- **可继承的成果。** 实验编排接口、运行记录与可复用的优化工作流。
- **证据边界。** 2020 年期刊论文描述实验记录如何进入优化器。每次部署都需要独立检验其科学终点。

对照阅读 [Mobile chemist](#compare-chemos-mobile-chemist)、[Color formulation testbed](#compare-chemos-color-formulation-testbed) · 相关领域 · [机器人与自动化实验室](robotics.md)、[科学智能体](agents.md)、[材料科学](materials.md)

<a name="study-chempiler"></a>

### Chempiler

2019 · [Organic synthesis in a modular robotic system driven by a chemical programming language](https://doi.org/10.1126/science.aav2211) · [English](../../fields/chemistry.md#study-chempiler)

将化学步骤与可用硬件图结合，编译为模块化设备命令。

- **可继承的成果。** 包含反应、后处理、分离与纯化步骤的程序文件。
- **证据边界。** 程序可复用性依赖硬件与接口兼容；执行自动化不等于学习过程已改进。

相关领域 · [机器人与自动化实验室](robotics.md)

<a name="paired-readings"></a>

## 对照阅读

<a name="compare-neural-fingerprints-mpnn"></a>

### 学习分子图表示

[Neural fingerprints](#study-neural-fingerprints) · [MPNN](#study-mpnn)

对照可学习指纹与消息传递抽象，展示分子表示方法的组织方式。

<a name="compare-molecular-transformer-chemcrow"></a>

### 预测与工具工作流

[Molecular Transformer](#study-molecular-transformer) · [ChemCrow](#study-chemcrow)

对照单项反应预测能力与智能体编排能力；不声称该节点就是 ChemCrow 内部的具体工具。

<a name="compare-guacamol-graphaf"></a>

### 生成任务与评价

[GuacaMol](#study-guacamol) · [GraphAF](#study-graphaf)

将分子生成模型放入分布学习和目标优化的评价语境；主题关系不等同于已验证的直接引用。

<a name="compare-chemos-mobile-chemist"></a>

### 实验反馈与编排

[ChemOS](#study-chemos) · [Mobile chemist](#study-mobile-chemist)

对照软件编排和机器人实验两种闭环组成方式，不声称二者存在软件依赖。

<a name="compare-chemos-color-formulation-testbed"></a>

### 实物闭环

[ChemOS](#study-chemos) · [Color formulation testbed](#study-color-formulation-testbed)

两项工作把测量交回选点程序。配色平台还在同一设备上比较了两种选点规则。

[返回研究索引](../atlas-index.md)
