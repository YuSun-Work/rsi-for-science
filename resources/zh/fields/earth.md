<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# 地球与气候

[领域总览](../atlas-index.md) · [按证据主张阅读（英文）](../../../docs/evidence-map.md) · [综述 §8，第 38 页](../../../paper/survey.pdf#page=38) · [English](../../fields/earth.md)

**用什么观测验证预报，又是谁决定了观测地点？** GenCast 生成多条可能的天气轨迹。即使平均误差很小，还要看预报为高风险的事件实际发生了多少次，才能评估它给出的概率。

| 按问题浏览 | 研究数 |
| --- | ---: |
| [预报所针对的目标是什么？](#topic-weather) | 7 |
| [模型如何处理不确定性或物理过程？](#topic-uncertainty) | 3 |
| [系统能够主动选择采集哪些观测？](#topic-sampling) | 2 |

[查看 2 组研究对照](#paired-readings)

![在不断变化的环境中，观测选择与验证地点共同决定能够得出怎样的结论。](../../../assets/fields/earth.png)

<a name="topic-weather"></a>

## 预报所针对的目标是什么？

<a name="study-aardvark"></a>

### Aardvark Weather

2025 · [End-to-end data-driven weather prediction](https://www.nature.com/articles/s41586-025-08897-0) · [English](../../fields/earth.md#study-aardvark)

以端到端学习流程把卫星与地面等观测转换为全球网格和站点预报，探索在部署时减少对传统数值预报中间产品的依赖。

- **可继承的成果。** 观测编码、天气演化与局地预测的联合学习流程。
- **证据边界。** 训练仍使用再分析信息，不能描述为完全摆脱物理模型；分辨率与目标设置影响比较，也没有证明递归自我改进。

<a name="study-climax"></a>

### ClimaX

2023 · [ClimaX: A foundation model for weather and climate](https://proceedings.mlr.press/v202/nguyen23a.html) · [English](../../fields/earth.md#study-climax)

用适配异构变量与空间网格的编码和聚合机制在气候模拟数据上预训练，再微调到不同天气和气候任务，探索地球系统基础模型。

- **可继承的成果。** 预训练参数、跨变量表示与可微调的预测模型。
- **证据边界。** 迁移效果仍依赖目标数据与微调设置；基础模型称谓并不意味着即插即用的普适预测或持续自主改进。

<a name="study-fuxi"></a>

### FuXi

2023 · [FuXi: a cascade machine learning forecasting system for 15-day global weather forecast](https://www.nature.com/articles/s41612-023-00512-1) · [English](../../fields/earth.md#study-fuxi)

把十五日预报拆为不同预测时段的级联模型，降低长时效误差累积，并探索扰动生成集合预报以描述天气不确定性。

- **可继承的成果。** 分时段预报网络、级联推理流程和集合生成方案。
- **证据边界。** 论文中针对具体指标的比较不能推广为所有极端事件的可靠预测；级联推理不是模型自行改进训练机制。

<a name="study-graphcast"></a>

### GraphCast

2023 · [Learning skillful medium-range global weather forecasting](https://doi.org/10.1126/science.adi2336) · [English](../../fields/earth.md#study-graphcast)

通过多尺度网格上的图神经网络学习全球大气演化，从再分析状态生成高分辨率十日预报，并对多类天气变量与事件进行比较。

- **可继承的成果。** 预训练天气状态转移模型与图网格表示。
- **证据边界。** 确定性预报能力不等于完整的不确定性校准，也不能直接推导气候变化情景下的可靠性或递归自我改进。

对照阅读 [GenCast](#compare-graphcast-gencast)

<a name="study-pangu-weather"></a>

### Pangu-Weather

2023 · [Accurate medium-range global weather forecasting with 3D neural networks](https://www.nature.com/articles/s41586-023-06185-3) · [English](../../fields/earth.md#study-pangu-weather)

以三维地球特定神经网络联合表示垂直大气状态，并通过分层时间聚合减少逐步滚动误差，推进高分辨率中期全球预报。

- **可继承的成果。** 多个时间步长的预报网络和全球大气状态表示。
- **证据边界。** 再分析输入下的中期预报评估不验证原始观测端到端流程或长期气候外推，也不构成自动改进算法的证据。

<a name="study-earthformer"></a>

### Earthformer

2022 · [Earthformer: Exploring Space-Time Transformers for Earth System Forecasting](https://papers.nips.cc/paper_files/paper/2022/hash/a2affd71d15e8fedffe18d0219f4837a-Abstract-Conference.html) · [English](../../fields/earth.md#study-earthformer)

以时空立方块内的注意力与全局向量连接局部和远程变化，在降水临近预报及 ENSO 预测等任务中检验时空 Transformer。

- **可继承的成果。** 时空注意力架构与针对具体地球系统任务训练的模型。
- **证据边界。** 跨任务架构适用性不意味着所有时间尺度和物理过程均被验证；任务模型仍需训练与评估，并非自主发现或递归自我改进。

<a name="study-fourcastnet"></a>

### FourCastNet

2022 · [FourCastNet: A Global Data-driven High-resolution Weather Model using Adaptive Fourier Neural Operators](https://arxiv.org/abs/2202.11214) · [English](../../fields/earth.md#study-fourcastnet)

将自适应傅里叶神经算子用于全球高分辨率短中期天气预报，展示快速生成多日预测与大量集合成员的潜力。

- **可继承的成果。** 基于再分析数据学习的预报模型与快速推理能力。
- **证据边界。** 短时效、特定变量上的比较不能概括所有天气情形；推理速度也不包含完整训练与数据成本，且不是持续自我改进。

对照阅读 [Fourier Neural Operator](physics.md#compare-fno-fourcastnet) · 相关领域 · [物理](physics.md)、[能源](energy.md)

<a name="topic-uncertainty"></a>

## 模型如何处理不确定性或物理过程？

<a name="study-aurora"></a>

### Aurora

2025 · [A foundation model for the Earth system](https://doi.org/10.1038/s41586-025-09005-y) · [English](../../fields/earth.md#study-aurora)

将预训练地球系统模型适应到多个预测任务，展示可复用的大气预测能力。

- **可继承的成果。** 预训练及微调后的模型权重。
- **证据边界。** 74% 指匹配或超越 CAMS 的目标比例，不是误差降低 74%；CAMS 分析是同化产品而非独立直接测量。

<a name="study-gencast"></a>

### GenCast

2024 · [Probabilistic weather forecasting with machine learning](https://doi.org/10.1038/s41586-024-08252-9) · [English](../../fields/earth.md#study-gencast)

用生成式模型产生多条全球天气轨迹，将中期预报从单一状态预测扩展为十五日概率集合，并检验分布和事件相关的预报指标。

- **可继承的成果。** 概率预报模型、采样机制与天气轨迹集合。
- **证据边界。** 年份按 2024 年在线发表记录；期刊卷期为 2025 年。集合评估依赖目标与时段，不能据此宣称气候外推或递归自我改进。

对照阅读 [GraphCast](#compare-graphcast-gencast)

<a name="study-neuralgcm"></a>

### NeuralGCM

2024 · [Neural general circulation models for weather and climate](https://doi.org/10.1038/s41586-024-07744-y) · [English](../../fields/earth.md#study-neuralgcm)

将物理动力学与学习到的参数化结合，用于天气和气候的条件模拟。

- **可继承的成果。** 学习参数化与物理模拟器。
- **证据边界。** 稳定性结果使用给定海温与海冰边界；初始化重复不是独立学习活动，也不证明递归改进。

相关领域 · [物理](physics.md)

<a name="topic-sampling"></a>

## 系统能够主动选择采集哪些观测？

<a name="study-ocean-adaptive-sampling"></a>

### Adaptive ocean sampling

2026 · [Closed-Loop Adaptive Sampling on a Generative Ocean Model](https://arxiv.org/abs/2611.05776v1) · [English](../../fields/earth.md#study-ocean-adaptive-sampling)

在两个海区的再分析数据上模拟观测。系统用预报集合的分散程度选下一批测点，再把采样值同化进海洋状态估计。

- **可继承的成果。** 经观测更新的海洋状态影响下一批预报和测点。
- **证据边界。** 在加利福尼亚洋流区的温度试验中，20 艘和 50 艘模拟艇采用规则覆盖路线时平均误差更小。预报分歧小的区域也可能有大误差。

对照阅读 [Adaptive AUV](#compare-adaptive-auv-ocean-adaptive-sampling) · [综述第 40 页](../../../paper/survey.pdf#page=40) · 相关领域 · [机器人与自动化实验室](robotics.md)

<a name="study-adaptive-auv"></a>

### Adaptive AUV

2024 · [Efficient 3D real-time adaptive AUV sampling of a river plume front](https://doi.org/10.3389/fmars.2023.1319719) · [English](../../fields/earth.md#study-adaptive-auv)

将海洋模型空间先验与现场盐度测量结合，以不确定性准则选择后续航点。

- **可继承的成果。** 盐度观测与更新的空间后验。
- **证据边界。** 包含模拟重复及一次约 1.5 小时的双艇现场任务；未证明采样算法在跨任务间改进。

对照阅读 [Adaptive ocean sampling](#compare-adaptive-auv-ocean-adaptive-sampling) · 相关领域 · [机器人与自动化实验室](robotics.md)

<a name="paired-readings"></a>

## 对照阅读

<a name="compare-graphcast-gencast"></a>

### 确定性与概率预报

[GraphCast](#study-graphcast) · [GenCast](#study-gencast)

对比单一路径误差与天气集合校准；不暗示后者完全替代前者。

<a name="compare-adaptive-auv-ocean-adaptive-sampling"></a>

### 观测点的选择

[Adaptive AUV](#study-adaptive-auv) · [Adaptive ocean sampling](#study-ocean-adaptive-sampling)

一项研究记录了海上试验，另一项用区域再分析模拟多种采样路线。两种环境可检验选点策略的不同条件。

[返回研究索引](../atlas-index.md)
