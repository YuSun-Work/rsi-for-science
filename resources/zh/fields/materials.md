<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# 材料科学

[领域总览](../atlas-index.md) · [按证据主张阅读（英文）](../../../docs/evidence-map.md) · [综述 §6，第 25 页](../../../paper/survey.pdf#page=25) · [English](../../fields/materials.md)

**怎样把预测结构与实际测得的材料性质联系起来？** XCAPE 从粉末衍射数据推测原子排布，新的结构指认仍待复验。SPARC 则用已有测量选择下一次实验，也挑出值得重测的数据。

| 按问题浏览 | 研究数 |
| --- | ---: |
| [学到的表征和势函数在哪些条件下可以迁移？](#topic-potentials) | 10 |
| [哪些证据支持候选晶体结构？](#topic-structures) | 4 |
| [测量如何改变一轮材料实验的走向？](#topic-measurements) | 3 |

[查看 8 组研究对照](#paired-readings)

![名义成分相同的试样也可能具有不同的物相、微观结构和实测性质。](../../../assets/fields/materials.png)

<a name="topic-potentials"></a>

## 学到的表征和势函数在哪些条件下可以迁移？

<a name="study-mattersim"></a>

### MatterSim

2024 · [MatterSim: A Deep Learning Atomistic Model Across Elements, Temperatures and Pressures](https://arxiv.org/abs/2405.04967) · [English](../../fields/materials.md#study-mattersim)

以主动学习选择的大规模第一性原理计算预训练原子模型，面向不同元素、温度与压力条件的动力学和热力学预测，并支持领域数据微调。

- **可继承的成果。** 广覆盖的预训练势模型、计算训练数据和可适配表示。
- **证据边界。** 2024 年预印本覆盖了多种情形。新的物相或化学体系需要另行验证；模型更新程序的改进也需单独检验。

对照阅读 [CHGNet](#compare-chgnet-mattersim) · 相关领域 · [物理](physics.md)、[能源](energy.md)

<a name="study-chgnet"></a>

### CHGNet

2023 · [CHGNet as a pretrained universal neural network potential for charge-informed atomistic modelling](https://www.nature.com/articles/s42256-023-00716-3) · [English](../../fields/materials.md#study-chgnet)

利用大规模 Materials Project 计算轨迹预训练原子势，并以磁矩信息约束表示，使模型能够在能量、力和应力之外考虑与电荷状态相关的变化。

- **可继承的成果。** 预训练通用原子势、原子表示及电荷相关预测线索。
- **证据边界。** 磁矩辅助表示不是完整电子结构或所有氧化态的显式求解；非平衡环境可靠性仍依赖训练覆盖，不构成递归自我改进。

对照阅读 [MatterSim](#compare-chgnet-mattersim) · 相关领域 · [物理](physics.md)、[能源](energy.md)

<a name="study-m3gnet"></a>

### M3GNet

2022 · [A universal graph deep learning interatomic potential for the periodic table](https://doi.org/10.1038/s43588-022-00349-3) · [English](../../fields/materials.md#study-m3gnet)

从弛豫数据学习能量、力与应力，构建可复用的原子间势。

- **可继承的成果。** 图网络势模型参数。
- **证据边界。** 使用主动学习新增 DFT 数据是该文提出的未来扩展，不应描述成已实现闭环。

相关领域 · [物理](physics.md)

<a name="study-mace"></a>

### MACE

2022 · [MACE: Higher Order Equivariant Message Passing Neural Networks for Fast and Accurate Force Fields](https://papers.neurips.cc/paper_files/paper/2022/hash/4a36c3c51af11ed9f34615b81edb5bbc-Abstract-Conference.html) · [English](../../fields/materials.md#study-mace)

通过高体阶等变消息表达多原子相互作用，以较少消息传递层提升力场的精度与效率；原始论文在分子动力学相关基准上比较。

- **可继承的成果。** 高体阶表示、可训练势函数和力预测模型。
- **证据边界。** 原始架构论文与后来更广泛的基础势模型应区分；基准优势不自动证明任意化学空间的可靠性或持续自我改进。

对照阅读 [NequIP](#compare-nequip-mace) · 相关领域 · [物理](physics.md)、[化学](chemistry.md)

<a name="study-nequip"></a>

### NequIP

2022 · [E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials](https://www.nature.com/articles/s41467-022-29939-5) · [English](../../fields/materials.md#study-nequip)

用遵循三维旋转与反射变换的等变特征学习原子相互作用，在多种原子体系中降低获得高精度势函数所需的参考训练数据。

- **可继承的成果。** 等变消息传递网络与由参考能量、力训练的势函数。
- **证据边界。** 对称性约束并不能保证训练分布之外的反应、长程作用或相稳定性准确；这不是自动改写自身学习算法的证据。

对照阅读 [SchNet](#compare-schnet-nequip)、[MACE](#compare-nequip-mace) · 相关领域 · [物理](physics.md)、[化学](chemistry.md)

<a name="study-alignn"></a>

### ALIGNN

2021 · [Atomistic Line Graph Neural Network for improved materials property predictions](https://www.nature.com/articles/s41524-021-00650-1) · [English](../../fields/materials.md#study-alignn)

同时在原子图与表示键角的线图上传递信息，将局部角度几何纳入材料性质预测，并在多个计算数据库任务上评估。

- **可继承的成果。** 对键长与键角敏感的结构表示和性质预测器。
- **证据边界。** 数据库内的精度提升仍需面对分布外结构和计算标签偏差；没有独立证明实验发现或递归自我改进。

相关领域 · [化学](chemistry.md)

<a name="study-megnet"></a>

### MEGNet

2019 · [Graph Networks as a Universal Machine Learning Framework for Molecules and Crystals](https://doi.org/10.1021/acs.chemmater.9b01294) · [English](../../fields/materials.md#study-megnet)

以原子、键与全局状态的图网络同时处理分子和晶体，并探索把形成能任务学到的元素表示迁移到数据更少的性质任务。

- **可继承的成果。** 图网络权重、元素嵌入和可迁移的性质表示。
- **证据边界。** 跨任务迁移的表现受参考数据和目标体系限制；统一框架不意味着对所有材料均有效或能自行产生验证实验。

对照阅读 [CGCNN](#compare-cgcnn-megnet) · 相关领域 · [化学](chemistry.md)

<a name="study-cgcnn"></a>

### CGCNN

2018 · [Crystal Graph Convolutional Neural Networks for an Accurate and Interpretable Prediction of Material Properties](https://doi.org/10.1103/PhysRevLett.120.145301) · [English](../../fields/materials.md#study-cgcnn)

把晶体表示为原子与键构成的周期图，直接学习形成能、带隙等性质，并用局部贡献辅助分析结构与性质的联系。

- **可继承的成果。** 晶体图编码器、性质预测器与可解释局部表示。
- **证据边界。** 预测标签主要来自计算数据；低预测误差不能确认材料可合成性、实验稳定性或自主改进能力。

对照阅读 [MEGNet](#compare-cgcnn-megnet)

<a name="study-schnet"></a>

### SchNet

2017 · [SchNet: A continuous-filter convolutional neural network for modeling quantum interactions](https://papers.nips.cc/paper_files/paper/2017/hash/303ed4c69846ab36c2904d3ba8573050-Abstract.html) · [English](../../fields/materials.md#study-schnet)

用连续滤波卷积从原子种类和几何位置学习量子相互作用，使能量预测及其可微分得到的力共享一个几何表示。

- **可继承的成果。** 学习到的原子表示、能量预测器与力场。
- **证据边界。** 对分子或材料基准的拟合不保证未见组成与反应路径上的可靠性；部署后并不因此自动更新学习机制。

对照阅读 [Neural potentials](#compare-behler-parrinello-schnet)、[NequIP](#compare-schnet-nequip) · 相关领域 · [化学](chemistry.md)、[物理](physics.md)

<a name="study-behler-parrinello"></a>

### Neural potentials

2007 · [Generalized Neural-Network Representation of High-Dimensional Potential-Energy Surfaces](https://doi.org/10.1103/PhysRevLett.98.146401) · [English](../../fields/materials.md#study-behler-parrinello)

将原子局部环境映射为神经网络能量贡献，以硅体系演示可扩展的第一性原理势能面近似，是机器学习原子势的重要早期节点。

- **可继承的成果。** 经参考计算训练的原子能量模型及其导出的力。
- **证据边界。** 硅体系上的精度不能自动推广到任意化学环境；拟合势能面也不等于发现新物理定律或递归自我改进。

对照阅读 [SchNet](#compare-behler-parrinello-schnet) · 相关领域 · [物理](physics.md)

<a name="topic-structures"></a>

## 哪些证据支持候选晶体结构？

<a name="study-xcape"></a>

### XCAPE

2026 · [Physics-Guided Crystal Structure Elucidation from Powder X-Ray Diffraction with Universal Machine-Learning Interatomic Potentials](https://arxiv.org/abs/2611.23760v1) · [English](../../fields/materials.md#study-xcape)

用粉末衍射和原子间势共同筛选晶体结构。模拟图谱上找回 77 个已知结构中的 71 个，实验图谱上找回全部 12 个参考结构。

- **可继承的成果。** 保留与测量相符的候选原子坐标，以及其衍射拟合度与能量估计。
- **证据边界。** 另外提出的 12 项新结构指认仍需实验检验。仅有峰位和相对强度的数据缺少全谱精修所需的信息。

对照阅读 [MatterGen](#compare-mattergen-xcape) · 相关领域 · [物理](physics.md)

<a name="study-mattergen"></a>

### MatterGen

2025 · [A generative model for inorganic materials design](https://doi.org/10.1038/s41586-025-08628-5) · [English](../../fields/materials.md#study-mattergen)

在性质条件下联合生成原子类型、坐标与晶格参数，连接候选生成与材料筛选。

- **可继承的成果。** 条件材料生成模型与候选晶体结构。
- **证据边界。** 专家选择的四个实验候选中有一个得到目标相关样品；预测有序结构与实测无序样品不可直接等同。

对照阅读 [DiffCSP](#compare-diffcsp-mattergen)、[XCAPE](#compare-mattergen-xcape)

<a name="study-diffcsp"></a>

### DiffCSP

2023 · [Crystal Structure Prediction by Joint Equivariant Diffusion](https://papers.nips.cc/paper_files/paper/2023/hash/38b787fc530d0b31825827e2cc306656-Abstract-Conference.html) · [English](../../fields/materials.md#study-diffcsp)

在给定组成条件下，联合扩散生成晶格和分数坐标，并把周期性与等变性纳入网络，使晶体结构预测成为几何生成任务。

- **可继承的成果。** 结构生成模型与按组成条件采样的晶体候选。
- **证据边界。** 生成结构仍需能量弛豫、稳定性检查与合成验证；生成分布的拟合不代表自主发现闭环或递归自我改进。

对照阅读 [MatterGen](#compare-diffcsp-mattergen)

<a name="study-gnome"></a>

### GNoME

2023 · [Scaling deep learning for materials discovery](https://doi.org/10.1038/s41586-023-06735-9) · [English](../../fields/materials.md#study-gnome)

DFT 结果进入后续训练与候选生成；六轮主动学习中形成能 MAE 从 21 降至 11 meV/atom。

- **可继承的成果。** 新 DFT 数据、更新模型与扩大后的稳定结构池。
- **证据边界。** 模型、数据量和结构池共同变化；计算稳定性不等同于成功合成或物理性质确认。

<a name="topic-measurements"></a>

## 测量如何改变一轮材料实验的走向？

<a name="study-sparc"></a>

### SPARC

2026 · [SPARC: Evidence-guided adaptive model composition for materials discovery](https://arxiv.org/abs/2611.19050v2) · [English](../../fields/materials.md#study-sparc)

用留折预测调整各模型对下一次实验的影响，并独立选出值得复测的历史测量。碱性析氧实验中，后续选取的 11 次实验有 8 次过电位低于 300 mV。

- **可继承的成果。** 历次测量和各模型在留出观测上的预测记录，用于更新组合权重。
- **证据边界。** 125 次初始实验和 11 次后续选点发生在不同阶段。归因于选点规则的增益仍需同期等预算对照。

对照阅读 [CAMEO](#compare-cameo-sparc) · 相关领域 · [能源](energy.md)

<a name="study-a-lab"></a>

### A-Lab

2023 · [An autonomous laboratory for the accelerated synthesis of inorganic materials](https://doi.org/10.1038/s41586-023-06734-w) · [作者更正](https://doi.org/10.1038/s41586-025-09992-y) · [English](../../fields/materials.md#study-a-lab)

将合成规划、机器人执行与 XRD 解释相连；失败产物更新反应记录并指导后续配方。

- **可继承的成果。** 成对反应记录、合成配方与产品表征。
- **证据边界。** 2026 更正后为 57 个目标中 36 个确认、4 个未决、17 个未获得；事后人工复核未参与原活动决策。

相关领域 · [机器人与自动化实验室](robotics.md)

<a name="study-cameo"></a>

### CAMEO

2020 · [On-the-fly closed-loop materials discovery via Bayesian active learning](https://doi.org/10.1038/s41467-020-19597-w) · [English](../../fields/materials.md#study-cameo)

在预先合成的组成库中主动选择 XRD 测量，以相和性质估计指导后续测点。

- **可继承的成果。** 相图、性质估计与主动学习状态。
- **证据边界。** 制备与光学采集发生在搜索前，光谱拟合依赖专家；对照重复来自事后模拟。

对照阅读 [SPARC](#compare-cameo-sparc)

<a name="paired-readings"></a>

## 对照阅读

<a name="compare-behler-parrinello-schnet"></a>

### 局部原子表示

[Neural potentials](#study-behler-parrinello) · [SchNet](#study-schnet)

比较局部环境描述与可学习几何表示；连接表示主题，不宣称直接技术继承。

<a name="compare-schnet-nequip"></a>

### 几何与对称性

[SchNet](#study-schnet) · [NequIP](#study-nequip)

比较连续几何滤波与等变张量特征在势函数中的作用。

<a name="compare-nequip-mace"></a>

### 等变势的表达能力

[NequIP](#study-nequip) · [MACE](#study-mace)

比较等变消息传递中体阶、训练效率与推理代价的设计选择。

<a name="compare-chgnet-mattersim"></a>

### 基础势的适用范围

[CHGNet](#study-chgnet) · [MatterSim](#study-mattersim)

比较预训练势模型的数据来源、电子信息与温压覆盖；不推断引用或因果关系。

<a name="compare-cgcnn-megnet"></a>

### 晶体性质图学习

[CGCNN](#study-cgcnn) · [MEGNet](#study-megnet)

共同研究结构到性质映射，可比较全局状态与跨任务迁移。

<a name="compare-diffcsp-mattergen"></a>

### 晶体生成与验证

[DiffCSP](#study-diffcsp) · [MatterGen](#study-mattergen)

共同生成材料候选，便于比较条件输入、结构约束与后续稳定性验证。

<a name="compare-mattergen-xcape"></a>

### 晶体候选与测量

[MatterGen](#study-mattergen) · [XCAPE](#study-xcape)

生成结构与从衍射测量反演结构，需要不同的物理证据。

<a name="compare-cameo-sparc"></a>

### 自适应选点

[CAMEO](#study-cameo) · [SPARC](#study-sparc)

两项材料实验都依赖过去的测量选择下一次观测。

[返回研究索引](../atlas-index.md)
