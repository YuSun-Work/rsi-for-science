<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# 生命科学

[领域总览](../atlas-index.md) · [按证据主张阅读（英文）](../../../docs/evidence-map.md) · [综述 §4，第 14 页](../../../paper/survey.pdf#page=14) · [English](../../fields/bio.md)

**研究检验了哪一种生物学终点，结论在什么条件下成立？** 一张预测结构能帮助研究者决定下一步测什么。分子能否结合、细胞如何响应，还需要在相应条件下测量。

| 按问题浏览 | 研究数 |
| --- | ---: |
| [哪些结构预测可以独立验证？](#topic-structures) | 7 |
| [提出设计之后，哪些结果经过了实验检验？](#topic-designs) | 7 |
| [哪些结果可以迁移到新的细胞环境？](#topic-cell-context) | 6 |
| [哪些反馈改变了生物医学研究流程？](#topic-biomedical-workflows) | 4 |

[查看 6 组研究对照](#paired-readings)

![同一个生物学观测可能有多种解释。后续研究可以继承观测结果、解释工具，或修订工具的规则。](../../../assets/fields/bio.png)

<a name="topic-structures"></a>

## 哪些结构预测可以独立验证？

<a name="study-boltz2"></a>

### Boltz-2

2025 · [Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction](https://www.biorxiv.org/content/10.1101/2025.06.14.659707v1) · [English](../../fields/bio.md#study-boltz2)

将生物分子结构建模与结合亲和力预测结合，并通过实验测定数据和计算基准评估面向分子设计的应用。

- **可继承的成果。** 结构与亲和力预测模型、可条件化推理流程及预测候选。
- **证据边界。** 2025 年 v1 预印本利用已有实验和计算数据回顾性评估亲和力。新候选的实际表现还需前瞻实验检验。

相关领域 · [化学](chemistry.md)

<a name="study-alphafold3"></a>

### AlphaFold 3

2024 · [Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w) · [English](../../fields/bio.md#study-alphafold3)

预测生物分子相互作用结构，为后续实验决策提供结构信息。

- **可继承的成果。** 可复用的结构预测参数与预测结果。
- **证据边界。** 预测结构不能替代亲和力、选择性或细胞功能的实验终点。

对照阅读 [AlphaFold 2](#compare-alphafold2-alphafold3)

<a name="study-openfold"></a>

### OpenFold

2024 · [OpenFold: retraining AlphaFold2 yields new insights into its learning mechanisms and capacity for generalization](https://doi.org/10.1038/s41592-024-02272-z) · [English](../../fields/bio.md#study-openfold)

提供可重新训练的 AlphaFold2 开源实现，通过训练与留出分析研究结构学习机制和跨折叠类别泛化。

- **可继承的成果。** 可训练代码、模型权重、训练流程与用于分析的模型变体。
- **证据边界。** 可复现地重新训练模型促进方法研究，但这依然是研究者组织的训练流程；它本身不构成系统自主修改并验证自身方法的证据。

<a name="study-esmfold"></a>

### ESM-2 / ESMFold

2023 · [Evolutionary-scale prediction of atomic-level protein structure with a language model](https://doi.org/10.1126/science.ade2574) · [English](../../fields/bio.md#study-esmfold)

通过大规模蛋白质序列语言建模学习结构信息，直接预测原子级结构，并扩展到宏基因组蛋白质图谱。

- **可继承的成果。** ESM-2 序列表示、ESMFold 结构预测模型与结构图谱。
- **证据边界。** 直接序列预测减少对显式多序列比对的依赖；大规模预测图谱中的结构与功能仍不能被视作全部经过实验验证。

对照阅读 [ESM3](#compare-esmfold-esm3)

<a name="study-alphafold2"></a>

### AlphaFold 2

2021 · [Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2) · [English](../../fields/bio.md#study-alphafold2)

端到端联合处理序列关系和几何结构，在 CASP14 中展示高精度预测，并使用高置信预测进行自蒸馏。

- **可继承的成果。** 结构预测模型参数、自蒸馏训练流程与蛋白质结构结果。
- **证据边界。** 结构预测精度不等于对动态、结合或细胞功能的完整解释；训练中的自蒸馏也不等于部署后的持续自我改进。

对照阅读 [AlphaFold · CASP13](#compare-alphafold1-alphafold2)、[AlphaFold 3](#compare-alphafold2-alphafold3)

<a name="study-rosettafold"></a>

### RoseTTAFold

2021 · [Accurate prediction of protein structures and interactions using a three-track neural network](https://doi.org/10.1126/science.abj8754) · [English](../../fields/bio.md#study-rosettafold)

通过序列、残基距离和三维坐标三条信息轨道联合推理，支持单体、复合物预测及实验结构解释。

- **可继承的成果。** 三轨网络参数、可复用结构建模流程与结构预测。
- **证据边界。** 模型循环交换表示以改善结构，并不证明它会跨任务积累新方法；预测相互作用也仍需要实验检验。

<a name="study-alphafold1"></a>

### AlphaFold · CASP13

2020 · [Improved protein structure prediction using potentials from deep learning](https://doi.org/10.1038/s41586-019-1923-7) · [English](../../fields/bio.md#study-alphafold1)

学习残基之间的距离分布并构建结构势能，通过优化生成三维结构，是 CASP13 阶段的关键进展。

- **可继承的成果。** 距离预测网络、学习得到的结构势能与预测结构。
- **证据边界。** 2020 年期刊论文检验了盲测结构预测，生物功能需要单独验证。

对照阅读 [AlphaFold 2](#compare-alphafold1-alphafold2)

<a name="topic-designs"></a>

## 提出设计之后，哪些结果经过了实验检验？

<a name="study-evo2"></a>

### Evo 2

2026 · [Genome modelling and design across all domains of life with Evo 2](https://doi.org/10.1038/s41586-026-10176-5) · [English](../../fields/bio.md#study-evo2)

支持基因组尺度的序列预测与设计，是生物实验决策的可复用组件。

- **可继承的成果。** 基因组序列模型的学习参数。
- **证据边界。** 模型输出的科学价值取决于使用它的决策与随后测量的实验终点。

对照阅读 [Evo](#compare-evo1-evo2)

<a name="study-esm3"></a>

### ESM3

2025 · [Simulating 500 million years of evolution with a language model](https://doi.org/10.1126/science.ads0018) · [English](../../fields/bio.md#study-esm3)

联合建模蛋白质序列、结构与功能条件，支持多模态可控生成，并实验构建具有荧光功能的新蛋白质。

- **可继承的成果。** 多模态生成模型、条件提示与实验测试的蛋白质设计。
- **证据边界。** 2025 年期刊论文以年为单位表达估算的进化序列距离，实验检验的是所生成的蛋白。

对照阅读 [ESM-2 / ESMFold](#compare-esmfold-esm3)

<a name="study-virtual-lab"></a>

### Virtual Lab

2025 · [The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) · [English](../../fields/bio.md#study-virtual-lab)

研究报告了对多智能体流程所提候选物的实验评估。

- **可继承的成果。** 设计流程、候选与实验评估记录。
- **证据边界。** 有用的科学产出本身不能证明保留经验提升了后续研究能力。

相关领域 · [科学智能体](agents.md)

<a name="study-evo1"></a>

### Evo

2024 · [Sequence modeling and design from molecular to genome scale with Evo](https://doi.org/10.1126/science.ado9336) · [English](../../fields/bio.md#study-evo1)

研究用预测任务和选定的实验终点评估基因组尺度模型。

- **可继承的成果。** 模型参数、序列表征和候选设计。
- **证据边界。** 训练和主要验证集中于原核生物及噬菌体；生成具有统计合理性的长序列不等于构建出可存活的完整生物。

对照阅读 [Evo 2](#compare-evo1-evo2)

<a name="study-progen"></a>

### ProGen

2023 · [Large language models generate functional protein sequences across diverse families](https://doi.org/10.1038/s41587-022-01618-2) · [English](../../fields/bio.md#study-progen)

利用条件化自回归语言模型生成蛋白质序列，并在选定酶家族中通过实验测试生成序列的功能。

- **可继承的成果。** 序列生成模型、家族条件与经过测试的候选序列。
- **证据边界。** 被测试家族中的功能结果不能直接推广到所有蛋白质；模型生成与家族微调是设计机制，不构成开放式自我改进的证明。

<a name="study-rfdiffusion"></a>

### RFdiffusion

2023 · [De novo design of protein structure and function with RFdiffusion](https://doi.org/10.1038/s41586-023-06415-8) · [English](../../fields/bio.md#study-rfdiffusion)

生成蛋白质结构，为设计与实验筛选提供候选。

- **可继承的成果。** 预训练结构生成模型与候选结构。
- **证据边界。** 结构合理性本身不能证明表达、结合或功能，也不是持续学习的证据。

对照阅读 [ProteinMPNN](#compare-proteinmpnn-rfdiffusion)

<a name="study-proteinmpnn"></a>

### ProteinMPNN

2022 · [Robust deep learning-based protein sequence design using ProteinMPNN](https://doi.org/10.1126/science.add2187) · [English](../../fields/bio.md#study-proteinmpnn)

以蛋白质骨架为条件生成氨基酸序列，支持多链与对称性设计，并通过结构及功能实验检验设计结果。

- **可继承的成果。** 骨架条件化序列模型、采样流程与设计序列。
- **证据边界。** 指定骨架下的序列设计成功不能保证任意目标的表达、稳定性或功能；部署时生成更多候选不等于模型自行学习。

对照阅读 [RFdiffusion](#compare-proteinmpnn-rfdiffusion)

<a name="topic-cell-context"></a>

## 哪些结果可以迁移到新的细胞环境？

<a name="study-biodiscoveryagent"></a>

### BioDiscoveryAgent

2025 · [BioDiscoveryAgent: An AI Agent for Designing Genetic Perturbation Experiments](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4252dc94531833029000f85dc5fac792-Abstract-Conference.html) · [English](../../fields/bio.md#study-biodiscoveryagent)

通过逐次揭示既有实验数据集的扰动结果，研究智能体如何选择后续基因扰动。

- **可继承的成果。** 已观察扰动结果与后续候选选择上下文。
- **证据边界。** 这是回顾性数据重放；不包含前瞻实验的执行失败、测量延迟与批次变化。

相关领域 · [科学智能体](agents.md)

<a name="study-scfoundation"></a>

### scFoundation

2024 · [Large-scale foundation model on single-cell transcriptomics](https://doi.org/10.1038/s41592-024-02305-7) · [English](../../fields/bio.md#study-scfoundation)

在大规模单细胞表达数据上训练基础模型，覆盖表达增强、细胞注释、药物反应及扰动响应等下游任务。

- **可继承的成果。** 细胞与基因表示、预训练权重及下游适配模型。
- **证据边界。** 多任务基准结果依赖样本、批次和细胞背景；预测扰动或药物反应不应被展示为所有条件下经过前瞻实验验证的因果结论。

<a name="study-scgpt"></a>

### scGPT

2024 · [scGPT: toward building a foundation model for single-cell multi-omics using generative AI](https://doi.org/10.1038/s41592-024-02201-0) · [English](../../fields/bio.md#study-scgpt)

以可复用表征支持细胞注释、数据整合与扰动预测。

- **可继承的成果。** 单细胞多组学表征与预训练参数。
- **证据边界。** 表征迁移不等于系统从自身实验中学习；细胞状态与测量条件需要保留。

对照阅读 [scGen](#compare-scgen-scgpt)

<a name="study-geneformer"></a>

### Geneformer

2023 · [Transfer learning enables predictions in network biology](https://doi.org/10.1038/s41586-023-06139-9) · [English](../../fields/bio.md#study-geneformer)

以大规模单细胞转录组预训练支撑低数据网络生物学任务，并用心肌微组织实验评估部分疾病相关候选靶点。

- **可继承的成果。** 单细胞预训练表示、任务微调模型与候选调控因子。
- **证据边界。** 注意力或计算扰动提供候选关系，不能单独证明普遍的因果调控；实验支持需要限定到实际测试的细胞与疾病背景。

<a name="study-enformer"></a>

### Enformer

2021 · [Effective gene expression prediction from sequence by integrating long-range interactions](https://doi.org/10.1038/s41592-021-01252-x) · [English](../../fields/bio.md#study-enformer)

以注意力机制整合较长 DNA 上下文，预测基因表达和相关实验轨迹，帮助分析远程调控与非编码变异。

- **可继承的成果。** 序列到实验轨迹的预测模型、调控表示与变异效应预测。
- **证据边界。** 实验轨迹预测和特征归因提供调控线索，不自动等同于因果机制；新细胞背景和未见变异的结论仍需独立评估。

<a name="study-scgen"></a>

### scGen

2019 · [scGen predicts single-cell perturbation responses](https://doi.org/10.1038/s41592-019-0494-8) · [English](../../fields/bio.md#study-scgen)

利用变分自编码器和潜空间运算预测单细胞扰动响应，研究跨细胞类型、数据研究与物种的迁移。

- **可继承的成果。** 潜空间表达模型、扰动向量与预测的细胞响应。
- **证据边界。** 在指定留出背景中的预测成功不代表任意药物组合或细胞状态都可外推；计算响应预测与因果实验仍是不同的证据。

对照阅读 [scGPT](#compare-scgen-scgpt)

<a name="topic-biomedical-workflows"></a>

## 哪些反馈改变了生物医学研究流程？

<a name="study-biomni"></a>

### Biomni

2026 · [Autonomous biomedical research with an artificial intelligence agent](https://doi.org/10.1126/science.adz4351) · [English](../../fields/bio.md#study-biomni)

通过检索式规划与代码执行协调生物医学工具。

- **可继承的成果。** 检索上下文、工具调用与计算分析产物。
- **证据边界。** 这里的即时反馈主要来自计算执行与分析，不能自动视作湿实验反馈学习。

相关领域 · [科学智能体](agents.md)

<a name="study-robin"></a>

### Robin

2026 · [A multi-agent system for automating scientific discovery](https://doi.org/10.1038/s41586-026-10652-y) · [English](../../fields/bio.md#study-robin)

智能体提出治疗假设，人类研究者执行实验；结果返回并指导后续探索。

- **可继承的成果。** 治疗假设、分析记录与返回的实验结果。
- **证据边界。** 干性年龄相关黄斑变性案例仍属临床前研究；实验反馈路径本身不等于已证明方法自我改进。

相关领域 · [科学智能体](agents.md)

<a name="study-sciencebuddy"></a>

### ScienceBuddy

2026 · [ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents](https://arxiv.org/abs/2609.17523v1) · [English](../../fields/bio.md#study-sciencebuddy)

在科学问答与交互任务上，固定任务模型与反思模块、只更新指令和技能后，验证准确率从 31.1% 升至 51.1%。

- **可继承的成果。** 适应后的指令、技能与 harness 程序文本。
- **证据边界。** 收益针对科学问答和交互任务，不是生物发现率提高；各项编辑的独立贡献未完全分离。

相关领域 · [科学智能体](agents.md)

<a name="study-stella"></a>

### STELLA · v1

2025 · [STELLA: Self-Evolving LLM Agent for Biomedical Research](https://arxiv.org/abs/2507.02004v1) · [English](../../fields/bio.md#study-stella)

将成功工作流蒸馏为推理模板，并将生成的工具加入可扩展工具库。

- **可继承的成果。** 推理模板与 Tool Ocean 中的可执行工具。
- **证据边界。** 2025 年 v1 预印本中的试验预算不同，检验改进程序本身的收益还需要一项预算相当的比较。

相关领域 · [科学智能体](agents.md)

<a name="paired-readings"></a>

## 对照阅读

<a name="compare-alphafold1-alphafold2"></a>

### 结构预测阶段

[AlphaFold · CASP13](#study-alphafold1) · [AlphaFold 2](#study-alphafold2)

用同一结构预测问题对照两个阶段；此连线为主题导航，不单独证明方法继承。

<a name="compare-alphafold2-alphafold3"></a>

### 从蛋白质到相互作用

[AlphaFold 2](#study-alphafold2) · [AlphaFold 3](#study-alphafold3)

连接蛋白质结构与更广泛生物分子相互作用终点；用于主题对照。

<a name="compare-proteinmpnn-rfdiffusion"></a>

### 序列与骨架设计

[ProteinMPNN](#study-proteinmpnn) · [RFdiffusion](#study-rfdiffusion)

一个以骨架为条件设计序列，另一个生成结构骨架；对照互补设计对象，不把连线作为已核实的引用链。

<a name="compare-esmfold-esm3"></a>

### 蛋白质语言模型

[ESM-2 / ESMFold](#study-esmfold) · [ESM3](#study-esm3)

对照语言表示驱动的结构预测和多模态可控生成。

<a name="compare-evo1-evo2"></a>

### 基因组模型扩展

[Evo](#study-evo1) · [Evo 2](#study-evo2)

连接基因组建模的两个阶段，强调训练范围与验证终点的比较。

<a name="compare-scgen-scgpt"></a>

### 单细胞扰动建模

[scGen](#study-scgen) · [scGPT](#study-scgpt)

将潜空间扰动预测与基础模型路线放在同一问题背景下；不表示直接因果继承。

[返回研究索引](../atlas-index.md)
