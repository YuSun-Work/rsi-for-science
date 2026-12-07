<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# 物理

[领域总览](../atlas-index.md) · [按证据主张阅读（英文）](../../../docs/evidence-map.md) · [综述 §10，第 50 页](../../../paper/survey.pdf#page=50) · [English](../../fields/physics.md)

**哪些测量能区分同样符合已有数据的解释？** SINDy 在研究者给定的候选项中寻找动力学方程。一次拟合能否延续到新的初始条件，要靠另一段轨迹检验。

| 按问题浏览 | 研究数 |
| --- | ---: |
| [什么数据能够区分相互竞争的方程？](#topic-equations) | 4 |
| [从一个物理问题中学到的什么能用于下一个问题？](#topic-operators) | 6 |
| [如何检验一个实验设计的价值？](#topic-quantum) | 2 |

[查看 7 组研究对照](#paired-readings)

![两种弹簧模型在小位移条件下吻合，在更强激励下给出不同的预测。](../../../assets/fields/physics.png)

<a name="topic-equations"></a>

## 什么数据能够区分相互竞争的方程？

<a name="study-ai-newton"></a>

### AI-Newton

2026 · [AI-Newton: A concept-driven physical law discovery system without prior physical knowledge](https://doi.org/10.1103/dvvc-4rsr) · [English](../../fields/physics.md#study-ai-newton)

在 46 种模拟力学实验中整理可复用的物理概念，用更多实验检验并扩展候选关系。系统由此重新得到牛顿第二定律、能量守恒等已知规律。

- **可继承的成果。** 理论库保存已建立的概念和关系，后续搜索可直接调用。
- **证据边界。** 结论来自受控的经典力学模拟。跨实验复用概念的演示，尚未检验搜索程序本身的改进。

对照阅读 [SINDy](#compare-sindy-ai-newton)

<a name="study-ai-feynman"></a>

### AI Feynman

2020 · [AI Feynman: A physics-inspired method for symbolic regression](https://doi.org/10.1126/sciadv.aay2631) · [English](../../fields/physics.md#study-ai-feynman)

利用物理启发的结构假设进行符号回归，从数据恢复解析关系。

- **可继承的成果。** 恢复的符号表达式。
- **证据边界。** 恢复依赖所供结构与搜索假设；发现表达式不等同于验证新的物理定律。

对照阅读 [SINDy](#compare-sindy-ai-feynman)

<a name="study-ai-physicist"></a>

### AI Physicist

2019 · [Toward an artificial intelligence physicist for unsupervised learning](https://doi.org/10.1103/PhysRevE.100.033311) · [English](../../fields/physics.md#study-ai-physicist)

在理论库中存储、统一和复用理论，在不同玩具环境之间积累经验。

- **可继承的成果。** 可检索并再次使用的理论库。
- **证据边界。** 实验限于玩具环境；可复用的理论表征不自动意味着真实世界经验充分性。

对照阅读 [Voyager](#compare-ai-physicist-voyager) · 相关领域 · [科学智能体](agents.md)

<a name="study-sindy"></a>

### SINDy

2016 · [Discovering governing equations from data by sparse identification of nonlinear dynamical systems](https://doi.org/10.1073/pnas.1517384113) · [English](../../fields/physics.md#study-sindy)

在指定函数空间中用稀疏辨识从数据恢复非线性动力系统方程。

- **可继承的成果。** 稀疏方程及选定的模型结构。
- **证据边界。** 受候选函数空间约束；方程恢复本身不是新自然定律、因果效应或搜索假设修订的证明。

对照阅读 [AI Feynman](#compare-sindy-ai-feynman)、[AI-Newton](#compare-sindy-ai-newton)

<a name="topic-operators"></a>

## 从一个物理问题中学到的什么能用于下一个问题？

<a name="study-pdebench"></a>

### PDEBench

2022 · [PDEBench: An Extensive Benchmark for Scientific Machine Learning](https://papers.nips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html) · [English](../../fields/physics.md#study-pdebench)

提供多种 PDE 的数据、生成代码、基线与评估指标，使科学机器学习方法能够在不同方程、参数和正逆问题设置中进行可复现比较。

- **可继承的成果。** 可复用的数据集、问题配置、基线和评估协议。
- **证据边界。** 统一基准只能覆盖预设方程与数据分布；分数排名不能替代真实系统验证，更不能证明科学发现或递归自我改进。

<a name="study-deeponet"></a>

### DeepONet

2021 · [Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators](https://www.nature.com/articles/s42256-021-00302-5) · [English](../../fields/physics.md#study-deeponet)

以分支网络编码输入函数采样值，以主干网络编码查询位置，组合两者学习非线性算子，使一个模型可回答不同输入函数的解。

- **可继承的成果。** 分支—主干网络、学习到的算子表示和解查询能力。
- **证据边界。** 普适逼近定理不保证有限数据和优化条件下的误差或分布外可靠性；复用算子不等于自主知识更新或递归自我改进。

对照阅读 [Fourier Neural Operator](#compare-deeponet-fno) · 相关领域 · [地球与气候](earth.md)

<a name="study-fno"></a>

### Fourier Neural Operator

2020 · [Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895) · [English](../../fields/physics.md#study-fno)

在傅里叶空间参数化积分核，学习从输入函数到 PDE 解函数的算子映射，在 Burgers、Darcy 与 Navier–Stokes 任务上评估跨分辨率推断。

- **可继承的成果。** 可对同类方程的多个实例重复使用的神经算子。
- **证据边界。** 跨网格推断不等于跨物理机制泛化；边界、参数分布和长期滚动误差仍需独立验证，且不代表递归自我改进。

对照阅读 [PINNs](#compare-pinn-fno)、[DeepONet](#compare-deeponet-fno)、[FourCastNet](#compare-fno-fourcastnet) · 相关领域 · [地球与气候](earth.md)

<a name="study-gns"></a>

### Graph Network Simulator

2020 · [Learning to Simulate Complex Physics with Graph Networks](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html) · [English](../../fields/physics.md#study-gns)

把粒子体系建模为图，通过消息传递学习流体、刚体与可变形物体的动力学，并以训练噪声减轻长期滚动模拟误差。

- **可继承的成果。** 图动力学模拟器与可迁移到部分新初始条件的模型权重。
- **证据边界。** 更大粒子数或未见初始状态的测试不等于跨物理定律泛化；长时稳定性与守恒仍需检查，也不形成自主改进闭环。

<a name="study-pinn"></a>

### PINNs

2019 · [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045) · [English](../../fields/physics.md#study-pinn)

将已知偏微分方程残差、边界条件与观测数据共同写入训练损失，用神经网络求解正问题并估计逆问题中的未知参数。

- **可继承的成果。** 受物理方程约束的解函数近似或待估参数。
- **证据边界。** 损失包含方程不保证优化收敛、守恒精度或所有尺度上的正确性；求解已知方程不是自动发现新定律或递归自我改进。

对照阅读 [Fourier Neural Operator](#compare-pinn-fno) · 相关领域 · [地球与气候](earth.md)

<a name="study-deep-potential"></a>

### Deep Potential MD

2018 · [Deep Potential Molecular Dynamics: A Scalable Model with the Accuracy of Quantum Mechanics](https://doi.org/10.1103/PhysRevLett.120.143001) · [English](../../fields/physics.md#study-deep-potential)

用保持物理对称性的局部神经网络近似第一性原理势能，以可扩展计算代价模拟原子动力学，连接量子参考计算与更大规模模拟。

- **可继承的成果。** 由能量与力训练的局部势模型和分子动力学模拟能力。
- **证据边界。** “量子精度”指相对于所用参考方法与验证体系；不能据此宣称任意量子效应、相空间覆盖或自动自我改进。

相关领域 · [材料科学](materials.md)、[化学](chemistry.md)

<a name="topic-quantum"></a>

## 如何检验一个实验设计的价值？

<a name="study-pytheus"></a>

### PyTheus

2023 · [Digital Discovery of 100 diverse Quantum Experiments with PyTheus](https://doi.org/10.22331/q-2023-12-12-1204) · [English](../../fields/physics.md#study-pytheus)

通过图表示与搜索产生量子光学实验设计。

- **可继承的成果。** 图形式的实验设计。
- **证据边界。** 数字设计结果与实验室物理实现必须分开评估。

对照阅读 [MELVIN](#compare-melvin-pytheus)

<a name="study-melvin"></a>

### MELVIN

2016 · [Automated Search for new Quantum Experiments](https://doi.org/10.1103/PhysRevLett.116.090405) · [English](../../fields/physics.md#study-melvin)

保留较简单量子实验的解，用于加速更复杂实验设计的搜索。

- **可继承的成果。** 可复用的量子实验设计部件或解。
- **证据边界。** 在受限的实验设计空间内复用经验；计算设计与物理实现是不同证据。

对照阅读 [PyTheus](#compare-melvin-pytheus)

<a name="paired-readings"></a>

## 对照阅读

<a name="compare-melvin-pytheus"></a>

### 量子实验设计

[MELVIN](#study-melvin) · [PyTheus](#study-pytheus)

同属计算量子实验设计；连线组织主题发展，不断言直接继承。

<a name="compare-sindy-ai-feynman"></a>

### 方程与结构假设

[SINDy](#study-sindy) · [AI Feynman](#study-ai-feynman)

本文将两者用于说明方程恢复依赖搜索空间或结构假设。

<a name="compare-ai-physicist-voyager"></a>

### 可复用知识与技能

[AI Physicist](#study-ai-physicist) · [Voyager](agents.md#study-voyager)

理论库与技能库都展示被后续过程消费的持久状态，但领域与验证条件不同。

<a name="compare-pinn-fno"></a>

### 约束解与学习算子

[PINNs](#study-pinn) · [Fourier Neural Operator](#study-fno)

对比方程残差约束的实例求解与跨实例学习算子，不将时间先后视为技术依赖。

<a name="compare-deeponet-fno"></a>

### 算子架构对照

[DeepONet](#study-deeponet) · [Fourier Neural Operator](#study-fno)

比较分支—主干表示与傅里叶积分核两种函数空间学习方式。

<a name="compare-fno-fourcastnet"></a>

### 算子与天气场

[Fourier Neural Operator](#study-fno) · [FourCastNet](earth.md#study-fourcastnet)

连接函数场学习和天气应用，展示抽象方法与具体评估终点的关系。

<a name="compare-sindy-ai-newton"></a>

### 动力学关系的复用

[SINDy](#study-sindy) · [AI-Newton](#study-ai-newton)

SINDy 从给定的候选项中识别动力学。AI-Newton 还会把一个实验中建立的概念带进另一个实验。

[返回研究索引](../atlas-index.md)
