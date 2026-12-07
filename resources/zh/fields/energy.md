<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# 能源

[领域总览](../atlas-index.md) · [按证据主张阅读（英文）](../../../docs/evidence-map.md) · [综述 §7，第 33 页](../../../paper/survey.pdf#page=33) · [English](../../fields/energy.md)

**做出决策时，哪些结果已经可以观测？** 一块电池的完整寿命可能要很久才能测出。快充研究用早期循环估计寿命、挑选下一批协议，再用更长的循环测试检验入选方案。

| 按问题浏览 | 研究数 |
| --- | ---: |
| [搜索过程中何时能知道电池寿命？](#topic-batteries) | 3 |
| [研究检验了哪一种材料或器件性质？](#topic-energy-materials) | 4 |
| [预测与反馈控制分别检验什么？](#topic-forecasts-control) | 3 |

[查看 2 组研究对照](#paired-readings)

![早期的电池测量能够指导方案筛选，此时完整的寿命测试仍在进行。](../../../assets/fields/energy.png)

<a name="topic-batteries"></a>

## 搜索过程中何时能知道电池寿命？

<a name="study-discovery-learning-battery"></a>

### Discovery Learning

2026 · [Discovery Learning predicts battery cycle life from minimal experiments](https://www.nature.com/articles/s41586-025-09951-7) · [English](../../fields/energy.md#study-discovery-learning-battery)

结合主动学习、物理引导特征与零样本迁移，从历史设计和少量早期循环实验估计新电池设计的寿命，并以工业软包电池数据验证。

- **可继承的成果。** 可迁移寿命模型、实验选择流程和跨设计电池验证数据。
- **证据边界。** 节省时间与能耗的估计依赖论文中的成本假设；少量实验下的预测仍受化学体系和协议限制，也不是通用递归自我改进。

<a name="study-battery-optimization"></a>

### Battery optimization

2020 · [Closed-loop optimization of fast-charging protocols for batteries with machine learning](https://doi.org/10.1038/s41586-020-1994-5) · [English](../../fields/energy.md#study-battery-optimization)

把早期寿命预测与贝叶斯优化结合，在四批电池实验中搜索快速充电协议。

- **可继承的成果。** 实验测量与更新的高斯过程后验。
- **证据边界。** 早期寿命预测器为预训练；16 天搜索不包含预测器训练与后续验证，优化器本身未被修改。

对照阅读 [Early battery lifetime](#compare-battery-lifetime-battery-optimization) · 相关领域 · [材料科学](materials.md)

<a name="study-battery-lifetime"></a>

### Early battery lifetime

2019 · [Data-driven prediction of battery cycle life before capacity degradation](https://www.nature.com/articles/s41560-019-0356-8) · [English](../../fields/energy.md#study-battery-lifetime)

从电池早期循环的电压曲线提取退化相关信号，在容量明显下降前预测循环寿命，为减少漫长电池测试提供数据驱动路径。

- **可继承的成果。** 早期循环特征、寿命预测器及受控电池测试数据。
- **证据边界。** 验证集中于特定磷酸铁锂—石墨电池与快充协议；早期寿命预测不等于闭环优化，更不证明跨电化学体系迁移或递归自我改进。

对照阅读 [Battery optimization](#compare-battery-lifetime-battery-optimization)

<a name="topic-energy-materials"></a>

## 研究检验了哪一种材料或器件性质？

<a name="study-clio"></a>

### Clio

2022 · [Autonomous optimization of non-aqueous Li-ion battery electrolytes via robotic experimentation and machine learning coupling](https://doi.org/10.1038/s41467-022-32938-1) · [English](../../fields/energy.md#study-clio)

将机器人电导率测量与 Dragonfly 贝叶斯优化连接，两天内完成 42 次评价。

- **可继承的成果。** 电解液电导率观察与优化状态。
- **证据边界。** 软包电池验证独立于优化闭环，且人工灌液；六倍加速来自模拟对照而非重复物理竞赛。

相关领域 · [化学](chemistry.md)、[机器人与自动化实验室](robotics.md)

<a name="study-oc22"></a>

### Open Catalyst 2022

2022 · [The Open Catalyst 2022 (OC22) Dataset and Challenges for Oxide Electrocatalysts](https://arxiv.org/abs/2206.08917) · [English](../../fields/energy.md#study-oc22)

把开放催化评估扩展到氧化物电催化剂，以氧化物表面及吸附体系的 DFT 数据定义总能量、力与结构任务，强调复杂化学环境下的迁移。

- **可继承的成果。** 氧化物电催化数据集、评估任务和可复现实验划分。
- **证据边界。** 氧化物的电荷、磁性和反应环境使泛化更困难；计算能量预测不能替代操作条件下的电催化验证或证明递归自我改进。

对照阅读 [Open Catalyst 2020](#compare-oc20-oc22) · 相关领域 · [化学](chemistry.md)、[材料科学](materials.md)

<a name="study-oc20"></a>

### Open Catalyst 2020

2021 · [Open Catalyst 2020 (OC20) Dataset and Community Challenges](https://doi.org/10.1021/acscatal.0c04525) · [English](../../fields/energy.md#study-oc20)

以大规模吸附物—催化剂表面的 DFT 弛豫计算构建开放任务，比较能量、力及弛豫结构预测，并明确测试未见吸附物和催化剂组合。

- **可继承的成果。** 催化表面计算数据、任务定义与域外评估划分。
- **证据边界。** 2021 年期刊论文通过参考计算检验预测，催化活性与选择性还需物理测量。

对照阅读 [Open Catalyst 2022](#compare-oc20-oc22) · 相关领域 · [化学](chemistry.md)、[材料科学](materials.md)

<a name="study-ada-lab"></a>

### Ada thin-film lab

2020 · [Self-driving laboratory for accelerated discovery of thin-film materials](https://doi.org/10.1126/sciadv.aaz8867) · [English](../../fields/energy.md#study-ada-lab)

用机器人薄膜制备、表征与实验选择组成闭环，优化有机空穴传输材料的制备条件与迁移率，展示面向光伏材料的自主实验迭代。

- **可继承的成果。** 实验数据、代理模型、优化后的工艺条件与自动化实验流程。
- **证据边界。** 薄膜迁移率不是完整太阳能器件效率或寿命；闭环可在既定目标与设备内选实验，但不证明改进自身学习规则。

相关领域 · [材料科学](materials.md)、[机器人与自动化实验室](robotics.md)

<a name="topic-forecasts-control"></a>

## 预测与反馈控制分别检验什么？

<a name="study-windfm"></a>

### WindFM

2025 · [WindFM: An Open-Source Foundation Model for Zero-Shot Wind Power Forecasting](https://arxiv.org/abs/2509.06311v1) · [English](../../fields/energy.md#study-windfm)

在大规模风场数据上预训练，评估未见站点及分布外地点的概率风电预测。

- **可继承的成果。** 跨站点预测模型与不确定性估计能力。
- **证据边界。** 站点迁移不证明从自身物理实验结果学习；本文引用的是研究预印本。

相关领域 · [地球与气候](earth.md)

<a name="study-timesfm"></a>

### TimesFM

2024 · [A decoder-only foundation model for time-series forecasting](https://proceedings.mlr.press/v235/das24c.html) · [English](../../fields/energy.md#study-timesfm)

用可复用的时序预测能力连接电力数据与下游能源预测任务。

- **可继承的成果。** 预训练时序预测参数。
- **证据边界。** 预训练已包含电力数据，不能把所有能源基准都视为未见；预测能力不识别干预效果。

<a name="study-tcv"></a>

### TCV plasma control

2022 · [Magnetic control of tokamak plasmas through deep reinforcement learning](https://doi.org/10.1038/s41586-021-04301-9) · [English](../../fields/energy.md#study-tcv)

在模拟中训练等离子体控制策略，再部署到 TCV 托卡马克，展示物理控制能力。

- **可继承的成果。** 训练后的控制策略。
- **证据边界。** 部署时策略网络权重不再微调；运行反馈控制不能等同于在线模型更新或研究方法改进。

相关领域 · [物理](physics.md)

<a name="paired-readings"></a>

## 对照阅读

<a name="compare-battery-lifetime-battery-optimization"></a>

### 寿命预测与实验决策

[Early battery lifetime](#study-battery-lifetime) · [Battery optimization](#study-battery-optimization)

比较早期寿命代理与闭环快充优化，区分预测能力和策略选择。

<a name="compare-oc20-oc22"></a>

### 催化泛化评估

[Open Catalyst 2020](#study-oc20) · [Open Catalyst 2022](#study-oc22)

比较吸附物—表面基准与氧化物体系的任务定义、参考计算及域外评估。

[返回研究索引](../atlas-index.md)
