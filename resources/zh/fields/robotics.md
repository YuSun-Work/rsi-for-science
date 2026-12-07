<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# 机器人与自动化实验室

[领域总览](../atlas-index.md) · [按证据主张阅读（英文）](../../../docs/evidence-map.md) · [综述 §11，第 57 页](../../../paper/survey.pdf#page=57) · [English](../../fields/robotics.md)

**执行一次试验后，哪些信息能进入下一轮实验？** ASPIRE 把修复程序的经验存成技能库。在仿真测试中，冻结来自 90 项任务的经验后，未见任务的平均成功率为 30.5%，空库时为 4.7%。

| 按问题浏览 | 研究数 |
| --- | ---: |
| [实际执行后，哪项科学决策发生了变化？](#topic-lab-decisions) | 3 |
| [哪些经验能够迁移到新的机器人任务？](#topic-robot-policies) | 8 |
| [训练策略的开发流程在哪一步发生了变化？](#topic-training-procedures) | 4 |

[查看 7 组研究对照](#paired-readings)

![实验从拟议动作出发，经由实际执行和测量，最后决定哪些经验值得保留。](../../../assets/fields/robotics.png)

<a name="topic-lab-decisions"></a>

## 实际执行后，哪项科学决策发生了变化？

<a name="study-eve"></a>

### Eve

2015 · [Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) · [English](../../fields/robotics.md#study-eve)

将自动筛选、确认实验和计算模型结合成 Eve 药物发现平台，依据筛选结果规划后续测试，并研究被忽视热带病的药物重定位。

- **可继承的成果。** 活性筛选数据、候选化合物与用于后续实验选择的预测模型。
- **证据边界。** 体外模型与工程化检测系统中的活性不等于临床有效性；经济比较依赖论文设定的筛选条件。

相关领域 · [生命科学](bio.md)、[化学](chemistry.md)

<a name="study-robot-scientist"></a>

### Robot Scientist · Adam

2009 · [The automation of science](https://doi.org/10.1126/science.1165620) · [English](../../fields/robotics.md#study-robot-scientist)

将假设生成、实验选择、物理执行和假设排除连接起来，研究酵母功能基因组学。

- **可继承的成果。** 实验测量、被排除或保留的假设及后续实验决策状态。
- **证据边界。** 改变生物学假设不等于自主改变假设生成方法；本节点代表闭环实验的早期锚点。

对照阅读 [ENPIRE](#compare-robot-scientist-enpire)、[Robot Scientist · 2004](#compare-robot-scientist-2004-robot-scientist) · 相关领域 · [生命科学](bio.md)

<a name="study-robot-scientist-2004"></a>

### Robot Scientist · 2004

2004 · [Functional genomic hypothesis generation and experimentation by a robot scientist](https://www.nature.com/articles/nature02236) · [English](../../fields/robotics.md#study-robot-scientist-2004)

在酵母功能基因组任务中结合逻辑推理与机器人实验：生成基因功能假设，选择生长实验，读取结果并修订假设。

- **可继承的成果。** 经过实验约束的基因功能假设与实验记录。
- **证据边界。** 在人工设计的代谢模型、假设空间与实验接口内闭环；这是 2004 年研究，区别于 2009 年 Adam 工作。

对照阅读 [Robot Scientist · Adam](#compare-robot-scientist-2004-robot-scientist) · 相关领域 · [生命科学](bio.md)

<a name="topic-robot-policies"></a>

## 哪些经验能够迁移到新的机器人任务？

<a name="study-autort"></a>

### AutoRT

2024 · [AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents](https://arxiv.org/abs/2401.12963) · [English](../../fields/robotics.md#study-autort)

以视觉语言模型理解场景、语言模型提出任务，协调机器人群体收集操作数据，并结合自主策略与人工遥操作。

- **可继承的成果。** 多样化机器人操作轨迹、任务指令与数据收集流程。
- **证据边界。** 此处作为自动实验基础设施的比较节点；其任务是机器人数据收集，不能视为已验证的自主科学发现或全无人实验室。

<a name="study-octo"></a>

### Octo

2024 · [Octo: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213) · [English](../../fields/robotics.md#study-octo)

利用 Open X-Embodiment 轨迹训练开源通用策略，以语言或目标图像指定任务，并通过微调适配新的传感器和动作空间。

- **可继承的成果。** 开放预训练策略、扩散动作解码器和适配工具。
- **证据边界。** 机器人平台上的适配实验证据不等于对化学或生物实验室的有效性验证；仍需领域任务与安全约束适配。

对照阅读 [Open X-Embodiment](#compare-open-x-embodiment-octo)

<a name="study-pi0"></a>

### π₀

2024 · [π₀: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164v1) · [English](../../fields/robotics.md#study-pi0)

在预训练视觉语言模型上加入流匹配动作生成模块，学习连续动作序列，并探索跨机器人操作任务的预训练与微调。

- **可继承的成果。** 视觉语言动作模型与可微调的连续控制表示。
- **证据边界。** 2024 年 v1 预印本评估通用操作能力。科学应用还需检验相应的化学或生物学终点。

<a name="study-aloha"></a>

### ALOHA / ACT

2023 · [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705) · [English](../../fields/robotics.md#study-aloha)

构建低成本双臂遥操作平台，并用 ACT 动作分块 Transformer 从人类示范学习精细操作，缓解长序列执行中的误差累积。

- **可继承的成果。** 低成本硬件设计、示范数据与动作分块策略。
- **证据边界。** 实验为有限的操作任务，依赖人类示范；这里作为实验执行技术参照，不表示自主实验设计或科学推理。

<a name="study-open-x-embodiment"></a>

### Open X-Embodiment

2023 · [Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864) · [English](../../fields/robotics.md#study-open-x-embodiment)

标准化跨机构、多机器人形态的操作数据，训练 RT-X 模型并研究共享数据能否促进跨机器人技能迁移。

- **可继承的成果。** 共享多形态机器人数据集、格式约定与 RT-X 模型。
- **证据边界。** 2023 为预印本首发年；迁移结果取决于硬件、数据和任务覆盖，数据集本身不是新的科学发现。

对照阅读 [Octo](#compare-open-x-embodiment-octo)

<a name="study-robocat"></a>

### RoboCat

2023 · [RoboCat: A self-improving generalist agent for robotic manipulation](https://arxiv.org/abs/2306.11706v2) · [English](../../fields/robotics.md#study-robocat)

使用示范与自主采集片段进行再训练，将自生成经验反馈到通用操作策略。

- **可继承的成果。** 策略参数及采集数据。
- **证据边界。** 适配配方固定；综述记录的一轮比较支持保留能力收益，未比较旧、新改进器。

对照阅读 [ENPIRE](#compare-robocat-enpire)、[ASPIRE](#compare-robocat-aspire)

<a name="study-rt2"></a>

### RT-2

2023 · [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818) · [English](../../fields/robotics.md#study-rt2)

将动作编码为标记，联合微调视觉语言模型与机器人轨迹，在测试任务中将网络预训练的语义知识转移到控制。

- **可继承的成果。** 视觉语言动作模型与由机器人数据校准的动作表示。
- **证据边界。** 机器人任务中的语义泛化仍有待在未见的物理技能和实验室终点上检验。

对照阅读 [RT-1](#compare-rt1-rt2)

<a name="study-rt1"></a>

### RT-1

2022 · [RT-1: Robotics Transformer for Real-World Control at Scale](https://arxiv.org/abs/2212.06817) · [English](../../fields/robotics.md#study-rt1)

将视觉观察和自然语言指令映射为机器人动作，用多任务真实机器人数据训练共享 Transformer 控制策略。

- **可继承的成果。** 多任务机器人操作数据与可复用控制策略。
- **证据边界。** 属于通用机器人控制比较，不直接展示科学假设生成、实验设计或自主发现；能力受训练硬件与任务分布影响。

对照阅读 [RT-2](#compare-rt1-rt2)

<a name="topic-training-procedures"></a>

## 训练策略的开发流程在哪一步发生了变化？

<a name="study-aspire"></a>

### ASPIRE

2026 · [ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272v2) · [English](../../fields/robotics.md#study-aspire)

将机器人程序的修复经验存入技能库。测试时冻结技能库，使用 90 个来源任务的经验后，未见任务的平均成功率从空库的 4.7% 升到 30.5%。

- **可继承的成果。** 通过执行检查的程序修复说明，后续任务可检索并使用。
- **证据边界。** 这些比例来自仿真中的程序测试。要估计技能库构建过程本身的波动，需要独立重建多套库。

对照阅读 [RoboCat](#compare-robocat-aspire) · [综述第 61 页](../../../paper/survey.pdf#page=61) · 相关领域 · [科学智能体](agents.md)

<a name="study-enpire"></a>

### ENPIRE

2026 · [ENPIRE: Agentic robot policy self-improvement in the real world](https://arxiv.org/abs/2606.19980v2) · [English](../../fields/robotics.md#study-enpire)

先以人类反馈构建安全、复位和验证接口，再冻结接口，让智能体编辑策略开发代码与超参数。

- **可继承的成果。** 构建阶段的环境接口，以及策略改进阶段的开发程序。
- **证据边界。** 两个阶段须分开：不能把人类辅助构建误写为持续自主验证器演化；改进器收益仍需对应比较。

对照阅读 [Robot Scientist · Adam](#compare-robot-scientist-enpire)、[RoboCat](#compare-robocat-enpire) · 相关领域 · [科学智能体](agents.md)

<a name="study-dreureka"></a>

### DrEureka

2024 · [DrEureka: Language model guided sim-to-real transfer](https://arxiv.org/abs/2406.01967v1) · [English](../../fields/robotics.md#study-dreureka)

联合搜索奖励与域随机化配置，把语言模型辅助的训练配置用于仿真到现实迁移。

- **可继承的成果。** 奖励及随机化配置。
- **证据边界。** 使用硬件试验选择最佳策略是方法和成本的一部分，不能从评估账本中省略。

对照阅读 [Eureka](#compare-eureka-dreureka) · 相关领域 · [科学智能体](agents.md)

<a name="study-eureka"></a>

### Eureka

2024 · [Eureka: Human-level reward design via coding large language models](https://proceedings.iclr.cc/paper_files/paper/2024/hash/70c26937fbf3d4600b69a129031b66ec-Abstract-Conference.html) · [English](../../fields/robotics.md#study-eureka)

利用任务适应度和奖励分量反馈修订奖励代码，再由策略训练消费这些代码。

- **可继承的成果。** 奖励代码。
- **证据边界。** 基准适应度、语言模型和外层搜索规则保持固定；奖励修订本身不是奖励生成器改进的比较。

对照阅读 [DrEureka](#compare-eureka-dreureka) · 相关领域 · [科学智能体](agents.md)

<a name="paired-readings"></a>

## 对照阅读

<a name="compare-robot-scientist-enpire"></a>

### 物理反馈与流程边界

[Robot Scientist · Adam](#study-robot-scientist) · [ENPIRE](#study-enpire)

两者都涉及物理执行，但本文区分实验假设更新与策略开发程序编辑；此线为主题对照，不是已证实的技术继承。

<a name="compare-eureka-dreureka"></a>

### 奖励与训练分布

[Eureka](#study-eureka) · [DrEureka](#study-dreureka)

本文将奖励代码修订与进一步编辑随机化配置关联起来；同年节点的连线不编码先后时间。

<a name="compare-robocat-enpire"></a>

### 策略能力与开发程序

[RoboCat](#study-robocat) · [ENPIRE](#study-enpire)

本文对照固定配方下的策略更新和冻结接口下的策略开发程序编辑。

<a name="compare-robot-scientist-2004-robot-scientist"></a>

### 假设—实验闭环

[Robot Scientist · 2004](#study-robot-scientist-2004) · [Robot Scientist · Adam](#study-robot-scientist)

早期功能基因组机器人与 Adam 都围绕假设、实验和修订构建闭环，可用于追踪自动实验史。

<a name="compare-rt1-rt2"></a>

### 语言到机器人动作

[RT-1](#study-rt1) · [RT-2](#study-rt2)

对照多任务控制与视觉语言动作模型的表示变化；属于机器人基础设施而非科学结论的继承。

<a name="compare-open-x-embodiment-octo"></a>

### 共享数据与策略迁移

[Open X-Embodiment](#study-open-x-embodiment) · [Octo](#study-octo)

把跨形态数据基础设施与在其轨迹上训练的开放通用策略关联，便于理解数据复用。

<a name="compare-robocat-aspire"></a>

### 跨任务保留

[RoboCat](#study-robocat) · [ASPIRE](#study-aspire)

比较参数更新与可检索的修复说明分别给新任务带来了什么。

[返回研究索引](../atlas-index.md)
