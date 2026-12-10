<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/masthead/research-loop.png">
    <img src="assets/masthead/research-loop.gif" alt="RSI for Science 动态刊头。光标沿示意的反馈路径经过科学知识 K、研究能力 C 和更新程序 U。" width="100%">
  </picture>
</p>

<h1 align="center">科学研究的递归自我改进</h1>

<p align="center"><strong>从自动化发现到学会如何发现</strong></p>

<p align="center">一轮实验究竟改变了什么？是科学知识（K）、下一轮可复用的研究能力（C），还是更新这种能力的程序（U）？</p>

<p align="center">
  <a href="paper/survey-reviewed.pdf"><img src="assets/navigation/paper.zh.svg" alt="阅读综述 PDF" height="32"></a>&nbsp;<a href="https://sciaporia.github.io/ai4science-atlas/"><img src="assets/navigation/atlas.zh.svg" alt="打开 ARBOR 交互图谱" height="32"></a>
  <a href="paper/survey.bib"><img src="assets/navigation/cite.zh.svg" alt="获取论文 BibTeX 引用" height="32"></a>&nbsp;<a href="README.md"><img src="assets/navigation/language.zh.svg" alt="Read in English" height="32"></a>
</p>

**2026 年 12 月 10 日修订版。** [阅读修订稿](paper/survey-reviewed.pdf) · [证据表、可填写模板和新版书目](docs/edition-notes.md#10-december-2026-manuscript-revision)。下方导读的页码沿用 [12 月 7 日原稿](paper/survey.pdf)。

<p align="center">
  <strong><a href="#study-directory">按领域查论文</a>&nbsp;&nbsp;&nbsp;<a href="#mechanisms">改进机制</a> &nbsp; <a href="#evidence">证据图谱</a>&nbsp;&nbsp;&nbsp;<a href="#evaluation">实验评估</a></strong>
</p>

<p align="center">
  <img src="assets/navigation/scope.zh.svg" alt="141 项研究、30 个子方向、35 个证据比较" width="348">
</p>

<a name="按研究领域查阅"></a>

<!-- BEGIN STUDY DIRECTORY -->

<a name="study-directory"></a>

## 按领域与子方向查阅文献

ARBOR 收录的 **141 项研究**在这里各按一个主领域列出。前七个领域对应综述讨论的七个学科，另设“机器人与自动化实验室”和“科学智能体”两个跨学科分支。12 月 7 日版论文的[242 条参考文献](paper/references.bib)还涵盖理论基础、评估方法和研究议程。

点击子方向即可跳到对应论文。论文全名链接至原文，研究简称链接至中文解读，可查看研究保留了什么，以及作者怎样检验其价值。

| 领域 | 子方向 |
| --- | --- |
| [生命科学](#field-bio) | [蛋白质结构与分子相互作用](#subfield-bio-structures) · [蛋白质与基因组设计](#subfield-bio-designs) · [基因组、细胞状态与扰动](#subfield-bio-cell-context) · [生物医学研究智能体](#subfield-bio-biomedical-workflows) |
| [化学](#field-chemistry) | [分子表征与反应预测](#subfield-chemistry-prediction) · [分子设计与逆合成](#subfield-chemistry-molecules) · [闭环化学实验](#subfield-chemistry-experiments) · [化学工具与可复用工作流](#subfield-chemistry-workflows) |
| [材料科学](#field-materials) | [性质预测与原子间势](#subfield-materials-potentials) · [晶体生成与结构测定](#subfield-materials-structures) · [材料表征与实验选择](#subfield-materials-measurements) |
| [能源](#field-energy) | [电池寿命与充电策略](#subfield-energy-batteries) · [能源材料与器件优化](#subfield-energy-energy-materials) · [预测与物理控制](#subfield-energy-forecasts-control) |
| [地球与气候](#field-earth) | [天气预报](#subfield-earth-weather) · [不确定性与地球系统动力学](#subfield-earth-uncertainty) · [海洋自适应采样](#subfield-earth-sampling) |
| [数学](#field-math) | [自动定理证明](#subfield-math-proof-search) · [算法发现与程序搜索](#subfield-math-program-search) · [猜想生成与筛选](#subfield-math-conjectures) |
| [物理](#field-physics) | [方程与物理规律发现](#subfield-physics-equations) · [神经算子与物理模拟](#subfield-physics-operators) · [量子实验设计](#subfield-physics-quantum) |
| [机器人与自动化实验室](#field-robotics) · 跨学科 | [自动化实验室与科学决策](#subfield-robotics-lab-decisions) · [机器人策略与跨任务迁移](#subfield-robotics-robot-policies) · [策略开发与技能习得](#subfield-robotics-training-procedures) |
| [科学智能体](#field-agents) · 跨学科 | [文献推理与假设生成](#subfield-agents-literature-hypotheses) · [计算研究与结果验证](#subfield-agents-research-campaigns) · [经验、记忆与可复用技能](#subfield-agents-skills-memory) · [自我修改与改进程序评估](#subfield-agents-improvers) |

<a name="field-bio"></a>

### 生命科学

24 项研究 · [领域详解](resources/zh/fields/bio.md) · [返回领域总览](#study-directory)

<a name="subfield-bio-structures"></a>

#### 蛋白质结构与分子相互作用

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-boltz2"></a>2025 · **[Boltz-2](resources/zh/fields/bio.md#study-boltz2)**<br>[Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction](https://www.biorxiv.org/content/10.1101/2025.06.14.659707v1) | 将生物分子结构建模与结合亲和力预测结合，并通过实验测定数据和计算基准评估面向分子设计的应用。 |
| <a name="paper-alphafold3"></a>2024 · **[AlphaFold 3](resources/zh/fields/bio.md#study-alphafold3)**<br>[Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w) | 预测生物分子相互作用结构，为后续实验决策提供结构信息。 |
| <a name="paper-openfold"></a>2024 · **[OpenFold](resources/zh/fields/bio.md#study-openfold)**<br>[OpenFold: retraining AlphaFold2 yields new insights into its learning mechanisms and capacity for generalization](https://doi.org/10.1038/s41592-024-02272-z) | 提供可重新训练的 AlphaFold2 开源实现，通过训练与留出分析研究结构学习机制和跨折叠类别泛化。 |
| <a name="paper-esmfold"></a>2023 · **[ESM-2 / ESMFold](resources/zh/fields/bio.md#study-esmfold)**<br>[Evolutionary-scale prediction of atomic-level protein structure with a language model](https://doi.org/10.1126/science.ade2574) | 通过大规模蛋白质序列语言建模学习结构信息，直接预测原子级结构，并扩展到宏基因组蛋白质图谱。 |
| <a name="paper-alphafold2"></a>2021 · **[AlphaFold 2](resources/zh/fields/bio.md#study-alphafold2)**<br>[Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2) | 端到端联合处理序列关系和几何结构，在 CASP14 中展示高精度预测，并使用高置信预测进行自蒸馏。 |
| <a name="paper-rosettafold"></a>2021 · **[RoseTTAFold](resources/zh/fields/bio.md#study-rosettafold)**<br>[Accurate prediction of protein structures and interactions using a three-track neural network](https://doi.org/10.1126/science.abj8754) | 通过序列、残基距离和三维坐标三条信息轨道联合推理，支持单体、复合物预测及实验结构解释。 |
| <a name="paper-alphafold1"></a>2020 · **[AlphaFold · CASP13](resources/zh/fields/bio.md#study-alphafold1)**<br>[Improved protein structure prediction using potentials from deep learning](https://doi.org/10.1038/s41586-019-1923-7) | 学习残基之间的距离分布并构建结构势能，通过优化生成三维结构，是 CASP13 阶段的关键进展。 |

<a name="subfield-bio-designs"></a>

#### 蛋白质与基因组设计

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-evo2"></a>2026 · **[Evo 2](resources/zh/fields/bio.md#study-evo2)**<br>[Genome modelling and design across all domains of life with Evo 2](https://doi.org/10.1038/s41586-026-10176-5) | 支持基因组尺度的序列预测与设计，是生物实验决策的可复用组件。 |
| <a name="paper-esm3"></a>2025 · **[ESM3](resources/zh/fields/bio.md#study-esm3)**<br>[Simulating 500 million years of evolution with a language model](https://doi.org/10.1126/science.ads0018) | 联合建模蛋白质序列、结构与功能条件，支持多模态可控生成，并实验构建具有荧光功能的新蛋白质。 |
| <a name="paper-virtual-lab"></a>2025 · **[Virtual Lab](resources/zh/fields/bio.md#study-virtual-lab)**<br>[The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) | 研究报告了对多智能体流程所提候选物的实验评估。 |
| <a name="paper-evo1"></a>2024 · **[Evo](resources/zh/fields/bio.md#study-evo1)**<br>[Sequence modeling and design from molecular to genome scale with Evo](https://doi.org/10.1126/science.ado9336) | 研究用预测任务和选定的实验终点评估基因组尺度模型。 |
| <a name="paper-progen"></a>2023 · **[ProGen](resources/zh/fields/bio.md#study-progen)**<br>[Large language models generate functional protein sequences across diverse families](https://doi.org/10.1038/s41587-022-01618-2) | 利用条件化自回归语言模型生成蛋白质序列，并在选定酶家族中通过实验测试生成序列的功能。 |
| <a name="paper-rfdiffusion"></a>2023 · **[RFdiffusion](resources/zh/fields/bio.md#study-rfdiffusion)**<br>[De novo design of protein structure and function with RFdiffusion](https://doi.org/10.1038/s41586-023-06415-8) | 生成蛋白质结构，为设计与实验筛选提供候选。 |
| <a name="paper-proteinmpnn"></a>2022 · **[ProteinMPNN](resources/zh/fields/bio.md#study-proteinmpnn)**<br>[Robust deep learning-based protein sequence design using ProteinMPNN](https://doi.org/10.1126/science.add2187) | 以蛋白质骨架为条件生成氨基酸序列，支持多链与对称性设计，并通过结构及功能实验检验设计结果。 |

<a name="subfield-bio-cell-context"></a>

#### 基因组、细胞状态与扰动

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-biodiscoveryagent"></a>2025 · **[BioDiscoveryAgent](resources/zh/fields/bio.md#study-biodiscoveryagent)**<br>[BioDiscoveryAgent: An AI Agent for Designing Genetic Perturbation Experiments](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4252dc94531833029000f85dc5fac792-Abstract-Conference.html) | 通过逐次揭示既有实验数据集的扰动结果，研究智能体如何选择后续基因扰动。 |
| <a name="paper-scfoundation"></a>2024 · **[scFoundation](resources/zh/fields/bio.md#study-scfoundation)**<br>[Large-scale foundation model on single-cell transcriptomics](https://doi.org/10.1038/s41592-024-02305-7) | 在大规模单细胞表达数据上训练基础模型，覆盖表达增强、细胞注释、药物反应及扰动响应等下游任务。 |
| <a name="paper-scgpt"></a>2024 · **[scGPT](resources/zh/fields/bio.md#study-scgpt)**<br>[scGPT: toward building a foundation model for single-cell multi-omics using generative AI](https://doi.org/10.1038/s41592-024-02201-0) | 以可复用表征支持细胞注释、数据整合与扰动预测。 |
| <a name="paper-geneformer"></a>2023 · **[Geneformer](resources/zh/fields/bio.md#study-geneformer)**<br>[Transfer learning enables predictions in network biology](https://doi.org/10.1038/s41586-023-06139-9) | 以大规模单细胞转录组预训练支撑低数据网络生物学任务，并用心肌微组织实验评估部分疾病相关候选靶点。 |
| <a name="paper-enformer"></a>2021 · **[Enformer](resources/zh/fields/bio.md#study-enformer)**<br>[Effective gene expression prediction from sequence by integrating long-range interactions](https://doi.org/10.1038/s41592-021-01252-x) | 以注意力机制整合较长 DNA 上下文，预测基因表达和相关实验轨迹，帮助分析远程调控与非编码变异。 |
| <a name="paper-scgen"></a>2019 · **[scGen](resources/zh/fields/bio.md#study-scgen)**<br>[scGen predicts single-cell perturbation responses](https://doi.org/10.1038/s41592-019-0494-8) | 利用变分自编码器和潜空间运算预测单细胞扰动响应，研究跨细胞类型、数据研究与物种的迁移。 |

<a name="subfield-bio-biomedical-workflows"></a>

#### 生物医学研究智能体

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-biomni"></a>2026 · **[Biomni](resources/zh/fields/bio.md#study-biomni)**<br>[Autonomous biomedical research with an artificial intelligence agent](https://doi.org/10.1126/science.adz4351) | 通过检索式规划与代码执行协调生物医学工具。 |
| <a name="paper-robin"></a>2026 · **[Robin](resources/zh/fields/bio.md#study-robin)**<br>[A multi-agent system for automating scientific discovery](https://doi.org/10.1038/s41586-026-10652-y) | 智能体提出治疗假设，人类研究者执行实验；结果返回并指导后续探索。 |
| <a name="paper-sciencebuddy"></a>2026 · **[ScienceBuddy](resources/zh/fields/bio.md#study-sciencebuddy)**<br>[ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents](https://arxiv.org/abs/2609.17523v1) | 在科学问答与交互任务上，固定任务模型与反思模块、只更新指令和技能后，验证准确率从 31.1% 升至 51.1%。 |
| <a name="paper-stella"></a>2025 · **[STELLA · v1](resources/zh/fields/bio.md#study-stella)**<br>[STELLA: Self-Evolving LLM Agent for Biomedical Research](https://arxiv.org/abs/2507.02004v1) | 将成功工作流蒸馏为推理模板，并将生成的工具加入可扩展工具库。 |

<a name="field-chemistry"></a>

### 化学

22 项研究 · [领域详解](resources/zh/fields/chemistry.md) · [返回领域总览](#study-directory)

<a name="subfield-chemistry-prediction"></a>

#### 分子表征与反应预测

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-unimol"></a>2023 · **[Uni-Mol](resources/zh/fields/chemistry.md#study-unimol)**<br>[Uni-Mol: A Universal 3D Molecular Representation Learning Framework](https://iclr.cc/virtual/2023/poster/11617) | 用原子类型与坐标预训练分子和蛋白口袋模型，支持性质、构象及配体—口袋距离预测。 |
| <a name="paper-chemberta2"></a>2022 · **[ChemBERTa-2](resources/zh/fields/chemistry.md#study-chemberta2)**<br>[ChemBERTa-2: Towards Chemical Foundation Models](https://arxiv.org/abs/2209.01712v1) | 以规范 SMILES 编码分子，对比掩码词元预训练与 200 个 RDKit 描述符回归预训练。 |
| <a name="paper-molecular-transformer"></a>2019 · **[Molecular Transformer](resources/zh/fields/chemistry.md#study-molecular-transformer)**<br>[Molecular Transformer: A Model for Uncertainty-Calibrated Chemical Reaction Prediction](https://doi.org/10.1021/acscentsci.9b00576) | 把反应物到产物的映射表述为 SMILES 序列翻译，利用注意力网络预测反应结果并评估预测置信度。 |
| <a name="paper-moleculenet"></a>2018 · **[MoleculeNet](resources/zh/fields/chemistry.md#study-moleculenet)**<br>[MoleculeNet: a benchmark for molecular machine learning](https://pubs.rsc.org/en/content/articlehtml/2018/sc/c7sc02664a) | 整理多类分子数据集、划分方法和指标，结合 DeepChem 实现，为性质预测方法提供可比较的评测基础。 |
| <a name="paper-mpnn"></a>2017 · **[MPNN](resources/zh/fields/chemistry.md#study-mpnn)**<br>[Neural Message Passing for Quantum Chemistry](https://proceedings.mlr.press/v70/gilmer17a.html) | 用消息传递与图级读出统一多种分子图网络，学习分子量子化学性质的预测映射。 |
| <a name="paper-neural-fingerprints"></a>2015 · **[Neural fingerprints](resources/zh/fields/chemistry.md#study-neural-fingerprints)**<br>[Convolutional Networks on Graphs for Learning Molecular Fingerprints](https://proceedings.neurips.cc/paper/2015/hash/f9be311e65d81a9ad8150a60844bb94c-Abstract.html) | 把固定分子指纹中的离散操作转为可微图卷积，从分子图端到端学习适用于性质预测的表示。 |

<a name="subfield-chemistry-molecules"></a>

#### 分子设计与逆合成

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-graphaf"></a>2020 · **[GraphAF](resources/zh/fields/chemistry.md#study-graphaf)**<br>[GraphAF: a Flow-based Autoregressive Model for Molecular Graph Generation](https://iclr.cc/virtual_2020/poster_S1esMkHYPr.html) | 将流模型与自回归图生成结合，逐步添加原子和键并检查价态，同时支持奖励导向的分子性质优化。 |
| <a name="paper-gentrl"></a>2019 · **[GENTRL](resources/zh/fields/chemistry.md#study-gentrl)**<br>[Deep learning enables rapid identification of potent DDR1 kinase inhibitors](https://doi.org/10.1038/s41587-019-0224-x) | 以生成式张量强化学习设计 DDR1 激酶抑制剂，将候选生成连接到生化、细胞和部分动物药代实验。 |
| <a name="paper-guacamol"></a>2019 · **[GuacaMol](resources/zh/fields/chemistry.md#study-guacamol)**<br>[GuacaMol: Benchmarking Models for de Novo Molecular Design](https://doi.org/10.1021/acs.jcim.8b00839) | 为分子生成建立分布学习与目标导向任务，统一评估分子有效性、新颖性、分布匹配和目标优化。 |
| <a name="paper-neural-retrosynthesis"></a>2018 · **[Neural retrosynthesis](resources/zh/fields/chemistry.md#study-neural-retrosynthesis)**<br>[Planning chemical syntheses with deep neural networks and symbolic AI](https://doi.org/10.1038/nature25978) | 以神经网络指导反应扩展与筛选，将蒙特卡洛树搜索用于多步逆合成，并通过专家比较评价生成路线。 |
| <a name="paper-reinvent"></a>2017 · **[REINVENT](resources/zh/fields/chemistry.md#study-reinvent)**<br>[Molecular de-novo design through deep reinforcement learning](https://doi.org/10.1186/s13321-017-0235-x) | 在预训练 SMILES 生成模型上加入奖励引导，通过强化学习把分子生成偏向用户定义的目标，同时保留先验化学表示。 |

<a name="subfield-chemistry-experiments"></a>

#### 闭环化学实验

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-color-formulation-testbed"></a>2026 · **[Color formulation testbed](resources/zh/fields/chemistry.md#study-color-formulation-testbed)**<br>[A Physical Testbed for Self-Driving Laboratories: Comparing Bayesian and Agentic Optimization in a Minimal Closed-Loop Color Formulation Task](https://arxiv.org/abs/2611.11690v1) | 在同一台真实设备上，比较两种优化器用多少次配色实验能达到目标吸收光谱。团队完成了六轮独立实验，各含 48 次配制与测量。 |
| <a name="paper-koscher"></a>2023 · **[Molecular discovery loop](resources/zh/fields/chemistry.md#study-koscher)**<br>[Autonomous, multiproperty-driven molecular discovery: From predictions to measurements and back](https://doi.org/10.1126/science.adi1407) | 连接分子生成、多步合成、纯化和测量；新增测量重训性质预测器并影响后续设计。 |
| <a name="paper-bayesian-reaction-optimization"></a>2021 · **[Bayesian reaction optimization](resources/zh/fields/chemistry.md#study-bayesian-reaction-optimization)**<br>[Bayesian reaction optimization as a tool for chemical synthesis](https://doi.org/10.1038/s41586-021-03213-y) | 将贝叶斯优化用于反应条件选择，结合实验数据和与化学专家的比较，研究有限实验预算下的优化效率。 |
| <a name="paper-mobile-chemist"></a>2020 · **[Mobile chemist](resources/zh/fields/chemistry.md#study-mobile-chemist)**<br>[A mobile robotic chemist](https://doi.org/10.1038/s41586-020-2442-2) | 贝叶斯搜索指导 688 次实验，在声明的搜索空间内得到相对初始配方六倍活性的光催化剂配方。 |
| <a name="paper-granda"></a>2018 · **[Reactivity search](resources/zh/fields/chemistry.md#study-granda)**<br>[Controlling an organic synthesis robot with machine learning to search for new reactivity](https://doi.org/10.1038/s41586-018-0307-8) | 累积反应记录重新拟合 LDA 预测器，重新排序尚未实验的组合；NMR 与 IR 支持反应性判别。 |

<a name="subfield-chemistry-workflows"></a>

#### 化学工具与可复用工作流

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-admet-evo"></a>2026 · **[ADMET-EvO](resources/zh/fields/chemistry.md#study-admet-evo)**<br>[ADMET-EvO: a self-evolving scientific agent for sustained research across heterogeneous tasks](https://arxiv.org/abs/2609.10121v2) | 以终点契约定义实验语境、测量与评估划分；证据判定指导训练数据、表征和预测模型的干预。 |
| <a name="paper-molrsi"></a>2026 · **[MoLRSI](resources/zh/fields/chemistry.md#study-molrsi)**<br>[MoLRSI: A Recursive Self-Improving AI agent for Molecular Discovery](https://arxiv.org/abs/2610.39714v2) | 用解法、修订与执行记忆指导预测工作流搜索；等目标搜索预算的对照支持经验包的跨任务收益。 |
| <a name="paper-chemcrow"></a>2024 · **[ChemCrow](resources/zh/fields/chemistry.md#study-chemcrow)**<br>[Augmenting large language models with chemistry tools](https://doi.org/10.1038/s42256-024-00832-8) | 将大语言模型与化学专用工具连接，支持化学任务规划和执行，并展示包含合成与分子发现的实例。 |
| <a name="paper-coscientist"></a>2023 · **[Coscientist](resources/zh/fields/chemistry.md#study-coscientist)**<br>[Autonomous chemical research with large language models](https://doi.org/10.1038/s41586-023-06792-0) | 把自然语言指令与检索到的文档连接到实验室操作，形成化学规划和执行接口。 |
| <a name="paper-chemos"></a>2020 · **[ChemOS](resources/zh/fields/chemistry.md#study-chemos)**<br>[ChemOS: An orchestration software to democratize autonomous discovery](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0229862) | 以模块化软件连接实验设备、优化算法和数据管理，支持不同自动化程度的远程及分布式发现工作流。 |
| <a name="paper-chempiler"></a>2019 · **[Chempiler](resources/zh/fields/chemistry.md#study-chempiler)**<br>[Organic synthesis in a modular robotic system driven by a chemical programming language](https://doi.org/10.1126/science.aav2211) | 将化学步骤与可用硬件图结合，编译为模块化设备命令。 |

<a name="field-materials"></a>

### 材料科学

17 项研究 · [领域详解](resources/zh/fields/materials.md) · [返回领域总览](#study-directory)

<a name="subfield-materials-potentials"></a>

#### 性质预测与原子间势

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-mattersim"></a>2024 · **[MatterSim](resources/zh/fields/materials.md#study-mattersim)**<br>[MatterSim: A Deep Learning Atomistic Model Across Elements, Temperatures and Pressures](https://arxiv.org/abs/2405.04967) | 以主动学习选择的大规模第一性原理计算预训练原子模型，面向不同元素、温度与压力条件的动力学和热力学预测，并支持领域数据微调。 |
| <a name="paper-chgnet"></a>2023 · **[CHGNet](resources/zh/fields/materials.md#study-chgnet)**<br>[CHGNet as a pretrained universal neural network potential for charge-informed atomistic modelling](https://www.nature.com/articles/s42256-023-00716-3) | 利用大规模 Materials Project 计算轨迹预训练原子势，并以磁矩信息约束表示，使模型能够在能量、力和应力之外考虑与电荷状态相关的变化。 |
| <a name="paper-m3gnet"></a>2022 · **[M3GNet](resources/zh/fields/materials.md#study-m3gnet)**<br>[A universal graph deep learning interatomic potential for the periodic table](https://doi.org/10.1038/s43588-022-00349-3) | 从弛豫数据学习能量、力与应力，构建可复用的原子间势。 |
| <a name="paper-mace"></a>2022 · **[MACE](resources/zh/fields/materials.md#study-mace)**<br>[MACE: Higher Order Equivariant Message Passing Neural Networks for Fast and Accurate Force Fields](https://papers.neurips.cc/paper_files/paper/2022/hash/4a36c3c51af11ed9f34615b81edb5bbc-Abstract-Conference.html) | 通过高体阶等变消息表达多原子相互作用，以较少消息传递层提升力场的精度与效率；原始论文在分子动力学相关基准上比较。 |
| <a name="paper-nequip"></a>2022 · **[NequIP](resources/zh/fields/materials.md#study-nequip)**<br>[E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials](https://www.nature.com/articles/s41467-022-29939-5) | 用遵循三维旋转与反射变换的等变特征学习原子相互作用，在多种原子体系中降低获得高精度势函数所需的参考训练数据。 |
| <a name="paper-alignn"></a>2021 · **[ALIGNN](resources/zh/fields/materials.md#study-alignn)**<br>[Atomistic Line Graph Neural Network for improved materials property predictions](https://www.nature.com/articles/s41524-021-00650-1) | 同时在原子图与表示键角的线图上传递信息，将局部角度几何纳入材料性质预测，并在多个计算数据库任务上评估。 |
| <a name="paper-megnet"></a>2019 · **[MEGNet](resources/zh/fields/materials.md#study-megnet)**<br>[Graph Networks as a Universal Machine Learning Framework for Molecules and Crystals](https://doi.org/10.1021/acs.chemmater.9b01294) | 以原子、键与全局状态的图网络同时处理分子和晶体，并探索把形成能任务学到的元素表示迁移到数据更少的性质任务。 |
| <a name="paper-cgcnn"></a>2018 · **[CGCNN](resources/zh/fields/materials.md#study-cgcnn)**<br>[Crystal Graph Convolutional Neural Networks for an Accurate and Interpretable Prediction of Material Properties](https://doi.org/10.1103/PhysRevLett.120.145301) | 把晶体表示为原子与键构成的周期图，直接学习形成能、带隙等性质，并用局部贡献辅助分析结构与性质的联系。 |
| <a name="paper-schnet"></a>2017 · **[SchNet](resources/zh/fields/materials.md#study-schnet)**<br>[SchNet: A continuous-filter convolutional neural network for modeling quantum interactions](https://papers.nips.cc/paper_files/paper/2017/hash/303ed4c69846ab36c2904d3ba8573050-Abstract.html) | 用连续滤波卷积从原子种类和几何位置学习量子相互作用，使能量预测及其可微分得到的力共享一个几何表示。 |
| <a name="paper-behler-parrinello"></a>2007 · **[Neural potentials](resources/zh/fields/materials.md#study-behler-parrinello)**<br>[Generalized Neural-Network Representation of High-Dimensional Potential-Energy Surfaces](https://doi.org/10.1103/PhysRevLett.98.146401) | 将原子局部环境映射为神经网络能量贡献，以硅体系演示可扩展的第一性原理势能面近似，是机器学习原子势的重要早期节点。 |

<a name="subfield-materials-structures"></a>

#### 晶体生成与结构测定

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-xcape"></a>2026 · **[XCAPE](resources/zh/fields/materials.md#study-xcape)**<br>[Physics-Guided Crystal Structure Elucidation from Powder X-Ray Diffraction with Universal Machine-Learning Interatomic Potentials](https://arxiv.org/abs/2611.23760v1) | 用粉末衍射和原子间势共同筛选晶体结构。模拟图谱上找回 77 个已知结构中的 71 个，实验图谱上找回全部 12 个参考结构。 |
| <a name="paper-mattergen"></a>2025 · **[MatterGen](resources/zh/fields/materials.md#study-mattergen)**<br>[A generative model for inorganic materials design](https://doi.org/10.1038/s41586-025-08628-5) | 在性质条件下联合生成原子类型、坐标与晶格参数，连接候选生成与材料筛选。 |
| <a name="paper-diffcsp"></a>2023 · **[DiffCSP](resources/zh/fields/materials.md#study-diffcsp)**<br>[Crystal Structure Prediction by Joint Equivariant Diffusion](https://papers.nips.cc/paper_files/paper/2023/hash/38b787fc530d0b31825827e2cc306656-Abstract-Conference.html) | 在给定组成条件下，联合扩散生成晶格和分数坐标，并把周期性与等变性纳入网络，使晶体结构预测成为几何生成任务。 |
| <a name="paper-gnome"></a>2023 · **[GNoME](resources/zh/fields/materials.md#study-gnome)**<br>[Scaling deep learning for materials discovery](https://doi.org/10.1038/s41586-023-06735-9) | DFT 结果进入后续训练与候选生成；六轮主动学习中形成能 MAE 从 21 降至 11 meV/atom。 |

<a name="subfield-materials-measurements"></a>

#### 材料表征与实验选择

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-sparc"></a>2026 · **[SPARC](resources/zh/fields/materials.md#study-sparc)**<br>[SPARC: Evidence-guided adaptive model composition for materials discovery](https://arxiv.org/abs/2611.19050v2) | 用留折预测调整各模型对下一次实验的影响，并独立选出值得复测的历史测量。碱性析氧实验中，后续选取的 11 次实验有 8 次过电位低于 300 mV。 |
| <a name="paper-a-lab"></a>2023 · **[A-Lab](resources/zh/fields/materials.md#study-a-lab)**<br>[An autonomous laboratory for the accelerated synthesis of inorganic materials](https://doi.org/10.1038/s41586-023-06734-w) · [作者更正](https://doi.org/10.1038/s41586-025-09992-y) | 将合成规划、机器人执行与 XRD 解释相连；失败产物更新反应记录并指导后续配方。 |
| <a name="paper-cameo"></a>2020 · **[CAMEO](resources/zh/fields/materials.md#study-cameo)**<br>[On-the-fly closed-loop materials discovery via Bayesian active learning](https://doi.org/10.1038/s41467-020-19597-w) | 在预先合成的组成库中主动选择 XRD 测量，以相和性质估计指导后续测点。 |

<a name="field-energy"></a>

### 能源

10 项研究 · [领域详解](resources/zh/fields/energy.md) · [返回领域总览](#study-directory)

<a name="subfield-energy-batteries"></a>

#### 电池寿命与充电策略

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-discovery-learning-battery"></a>2026 · **[Discovery Learning](resources/zh/fields/energy.md#study-discovery-learning-battery)**<br>[Discovery Learning predicts battery cycle life from minimal experiments](https://www.nature.com/articles/s41586-025-09951-7) | 结合主动学习、物理引导特征与零样本迁移，从历史设计和少量早期循环实验估计新电池设计的寿命，并以工业软包电池数据验证。 |
| <a name="paper-battery-optimization"></a>2020 · **[Battery optimization](resources/zh/fields/energy.md#study-battery-optimization)**<br>[Closed-loop optimization of fast-charging protocols for batteries with machine learning](https://doi.org/10.1038/s41586-020-1994-5) | 把早期寿命预测与贝叶斯优化结合，在四批电池实验中搜索快速充电协议。 |
| <a name="paper-battery-lifetime"></a>2019 · **[Early battery lifetime](resources/zh/fields/energy.md#study-battery-lifetime)**<br>[Data-driven prediction of battery cycle life before capacity degradation](https://www.nature.com/articles/s41560-019-0356-8) | 从电池早期循环的电压曲线提取退化相关信号，在容量明显下降前预测循环寿命，为减少漫长电池测试提供数据驱动路径。 |

<a name="subfield-energy-energy-materials"></a>

#### 能源材料与器件优化

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-clio"></a>2022 · **[Clio](resources/zh/fields/energy.md#study-clio)**<br>[Autonomous optimization of non-aqueous Li-ion battery electrolytes via robotic experimentation and machine learning coupling](https://doi.org/10.1038/s41467-022-32938-1) | 将机器人电导率测量与 Dragonfly 贝叶斯优化连接，两天内完成 42 次评价。 |
| <a name="paper-oc22"></a>2022 · **[Open Catalyst 2022](resources/zh/fields/energy.md#study-oc22)**<br>[The Open Catalyst 2022 (OC22) Dataset and Challenges for Oxide Electrocatalysts](https://arxiv.org/abs/2206.08917) | 把开放催化评估扩展到氧化物电催化剂，以氧化物表面及吸附体系的 DFT 数据定义总能量、力与结构任务，强调复杂化学环境下的迁移。 |
| <a name="paper-oc20"></a>2021 · **[Open Catalyst 2020](resources/zh/fields/energy.md#study-oc20)**<br>[Open Catalyst 2020 (OC20) Dataset and Community Challenges](https://doi.org/10.1021/acscatal.0c04525) | 以大规模吸附物—催化剂表面的 DFT 弛豫计算构建开放任务，比较能量、力及弛豫结构预测，并明确测试未见吸附物和催化剂组合。 |
| <a name="paper-ada-lab"></a>2020 · **[Ada thin-film lab](resources/zh/fields/energy.md#study-ada-lab)**<br>[Self-driving laboratory for accelerated discovery of thin-film materials](https://doi.org/10.1126/sciadv.aaz8867) | 用机器人薄膜制备、表征与实验选择组成闭环，优化有机空穴传输材料的制备条件与迁移率，展示面向光伏材料的自主实验迭代。 |

<a name="subfield-energy-forecasts-control"></a>

#### 预测与物理控制

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-windfm"></a>2025 · **[WindFM](resources/zh/fields/energy.md#study-windfm)**<br>[WindFM: An Open-Source Foundation Model for Zero-Shot Wind Power Forecasting](https://arxiv.org/abs/2509.06311v1) | 在大规模风场数据上预训练，评估未见站点及分布外地点的概率风电预测。 |
| <a name="paper-timesfm"></a>2024 · **[TimesFM](resources/zh/fields/energy.md#study-timesfm)**<br>[A decoder-only foundation model for time-series forecasting](https://proceedings.mlr.press/v235/das24c.html) | 用可复用的时序预测能力连接电力数据与下游能源预测任务。 |
| <a name="paper-tcv"></a>2022 · **[TCV plasma control](resources/zh/fields/energy.md#study-tcv)**<br>[Magnetic control of tokamak plasmas through deep reinforcement learning](https://doi.org/10.1038/s41586-021-04301-9) | 在模拟中训练等离子体控制策略，再部署到 TCV 托卡马克，展示物理控制能力。 |

<a name="field-earth"></a>

### 地球与气候

12 项研究 · [领域详解](resources/zh/fields/earth.md) · [返回领域总览](#study-directory)

<a name="subfield-earth-weather"></a>

#### 天气预报

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-aardvark"></a>2025 · **[Aardvark Weather](resources/zh/fields/earth.md#study-aardvark)**<br>[End-to-end data-driven weather prediction](https://www.nature.com/articles/s41586-025-08897-0) | 以端到端学习流程把卫星与地面等观测转换为全球网格和站点预报，探索在部署时减少对传统数值预报中间产品的依赖。 |
| <a name="paper-climax"></a>2023 · **[ClimaX](resources/zh/fields/earth.md#study-climax)**<br>[ClimaX: A foundation model for weather and climate](https://proceedings.mlr.press/v202/nguyen23a.html) | 用适配异构变量与空间网格的编码和聚合机制在气候模拟数据上预训练，再微调到不同天气和气候任务，探索地球系统基础模型。 |
| <a name="paper-fuxi"></a>2023 · **[FuXi](resources/zh/fields/earth.md#study-fuxi)**<br>[FuXi: a cascade machine learning forecasting system for 15-day global weather forecast](https://www.nature.com/articles/s41612-023-00512-1) | 把十五日预报拆为不同预测时段的级联模型，降低长时效误差累积，并探索扰动生成集合预报以描述天气不确定性。 |
| <a name="paper-graphcast"></a>2023 · **[GraphCast](resources/zh/fields/earth.md#study-graphcast)**<br>[Learning skillful medium-range global weather forecasting](https://doi.org/10.1126/science.adi2336) | 通过多尺度网格上的图神经网络学习全球大气演化，从再分析状态生成高分辨率十日预报，并对多类天气变量与事件进行比较。 |
| <a name="paper-pangu-weather"></a>2023 · **[Pangu-Weather](resources/zh/fields/earth.md#study-pangu-weather)**<br>[Accurate medium-range global weather forecasting with 3D neural networks](https://www.nature.com/articles/s41586-023-06185-3) | 以三维地球特定神经网络联合表示垂直大气状态，并通过分层时间聚合减少逐步滚动误差，推进高分辨率中期全球预报。 |
| <a name="paper-earthformer"></a>2022 · **[Earthformer](resources/zh/fields/earth.md#study-earthformer)**<br>[Earthformer: Exploring Space-Time Transformers for Earth System Forecasting](https://papers.nips.cc/paper_files/paper/2022/hash/a2affd71d15e8fedffe18d0219f4837a-Abstract-Conference.html) | 以时空立方块内的注意力与全局向量连接局部和远程变化，在降水临近预报及 ENSO 预测等任务中检验时空 Transformer。 |
| <a name="paper-fourcastnet"></a>2022 · **[FourCastNet](resources/zh/fields/earth.md#study-fourcastnet)**<br>[FourCastNet: A Global Data-driven High-resolution Weather Model using Adaptive Fourier Neural Operators](https://arxiv.org/abs/2202.11214) | 将自适应傅里叶神经算子用于全球高分辨率短中期天气预报，展示快速生成多日预测与大量集合成员的潜力。 |

<a name="subfield-earth-uncertainty"></a>

#### 不确定性与地球系统动力学

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-aurora"></a>2025 · **[Aurora](resources/zh/fields/earth.md#study-aurora)**<br>[A foundation model for the Earth system](https://doi.org/10.1038/s41586-025-09005-y) | 将预训练地球系统模型适应到多个预测任务，展示可复用的大气预测能力。 |
| <a name="paper-gencast"></a>2024 · **[GenCast](resources/zh/fields/earth.md#study-gencast)**<br>[Probabilistic weather forecasting with machine learning](https://doi.org/10.1038/s41586-024-08252-9) | 用生成式模型产生多条全球天气轨迹，将中期预报从单一状态预测扩展为十五日概率集合，并检验分布和事件相关的预报指标。 |
| <a name="paper-neuralgcm"></a>2024 · **[NeuralGCM](resources/zh/fields/earth.md#study-neuralgcm)**<br>[Neural general circulation models for weather and climate](https://doi.org/10.1038/s41586-024-07744-y) | 将物理动力学与学习到的参数化结合，用于天气和气候的条件模拟。 |

<a name="subfield-earth-sampling"></a>

#### 海洋自适应采样

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-ocean-adaptive-sampling"></a>2026 · **[Adaptive ocean sampling](resources/zh/fields/earth.md#study-ocean-adaptive-sampling)**<br>[Closed-Loop Adaptive Sampling on a Generative Ocean Model](https://arxiv.org/abs/2611.05776v1) | 在两个海区的再分析数据上模拟观测。系统用预报集合的分散程度选下一批测点，再把采样值同化进海洋状态估计。 |
| <a name="paper-adaptive-auv"></a>2024 · **[Adaptive AUV](resources/zh/fields/earth.md#study-adaptive-auv)**<br>[Efficient 3D real-time adaptive AUV sampling of a river plume front](https://doi.org/10.3389/fmars.2023.1319719) | 将海洋模型空间先验与现场盐度测量结合，以不确定性准则选择后续航点。 |

<a name="field-math"></a>

### 数学

13 项研究 · [领域详解](resources/zh/fields/math.md) · [返回领域总览](#study-directory)

<a name="subfield-math-proof-search"></a>

#### 自动定理证明

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-alphageometry2"></a>2025 · **[AlphaGeometry2](resources/zh/fields/math.md#study-alphageometry2)**<br>[Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2](https://arxiv.org/abs/2502.03544) | 扩展几何形式语言和符号引擎，以语言模型提出辅助构造，并让搜索树共享知识，提升奥数几何题的可覆盖范围与求解能力。 |
| <a name="paper-alphaproof"></a>2025 · **[AlphaProof](resources/zh/fields/math.md#study-alphaproof)**<br>[Olympiad-level formal mathematical reasoning with reinforcement learning](https://www.nature.com/articles/s41586-025-09833-y) | 在 Lean 中通过强化学习训练形式证明系统，并在测试时从目标变体中学习。论文分析了其对 2024 年 IMO 题目的形式证明表现。 |
| <a name="paper-deepseek-prover-v2"></a>2025 · **[DeepSeek-Prover-V2](resources/zh/fields/math.md#study-deepseek-prover-v2)**<br>[DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801) | 将复杂证明分解为形式子目标，用合成证明冷启动并以形式验证奖励强化学习，连接高层数学推理与 Lean 证明执行。 |
| <a name="paper-alphageometry"></a>2024 · **[AlphaGeometry](resources/zh/fields/math.md#study-alphageometry)**<br>[Solving olympiad geometry without human demonstrations](https://doi.org/10.1038/s41586-023-06747-5) | 从合成定理和证明学习辅助构造，再由符号推理约束几何求解结果。 |
| <a name="paper-deepseek-prover"></a>2024 · **[DeepSeek-Prover](resources/zh/fields/math.md#study-deepseek-prover)**<br>[DeepSeek-Prover: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/abs/2405.14333) | 通过自动形式化、筛选和证明生成建立大规模合成 Lean 数据，迭代训练模型，提高自动形式证明的成功率。 |
| <a name="paper-lean-copilot"></a>2024 · **[Lean Copilot](resources/zh/fields/math.md#study-lean-copilot)**<br>[Lean Copilot: Large Language Models as Copilots for Theorem Proving in Lean](https://arxiv.org/abs/2404.12534) | 将模型推理直接接入 Lean 工作流，提供证明步骤建议、目标补全和前提检索，让数学家参与选择与修正。 |
| <a name="paper-leandojo"></a>2023 · **[LeanDojo](resources/zh/fields/math.md#study-leandojo)**<br>[LeanDojo: Theorem Proving with Retrieval-Augmented Language Models](https://arxiv.org/abs/2306.15626) | 提供与 Lean 交互的数据和工具，并以 ReProver 检索相关前提来生成证明策略；基准特别评估对未见前提的泛化。 |
| <a name="paper-deepmath"></a>2016 · **[DeepMath](resources/zh/fields/math.md#study-deepmath)**<br>[DeepMath - Deep Sequence Models for Premise Selection](https://arxiv.org/abs/1606.04442) | 用深度序列模型从大量已知定理中选择相关前提，辅助自动定理证明器在 Mizar 形式化数学库中搜索证明。 |

<a name="subfield-math-program-search"></a>

#### 算法发现与程序搜索

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-search-economics"></a>2026 · **[Program Search Economics](resources/zh/fields/math.md#study-search-economics)**<br>[The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve](https://arxiv.org/abs/2612.04951v1) | 在同一环境中比较七种程序搜索方法。以尝试次数计费与以计算成本计费时，方法排名发生了变化。 |
| <a name="paper-funsearch"></a>2024 · **[FunSearch](resources/zh/fields/math.md#study-funsearch)**<br>[Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) | 结合语言模型与程序搜索，保留可执行程序来发现数学构造。 |
| <a name="paper-alphadev"></a>2023 · **[AlphaDev](resources/zh/fields/math.md#study-alphadev)**<br>[Faster sorting algorithms discovered using deep reinforcement learning](https://doi.org/10.1038/s41586-023-06004-9) | 以强化学习发现排序计算例程，部分结果进入软件库。 |
| <a name="paper-alphatensor"></a>2022 · **[AlphaTensor](resources/zh/fields/math.md#study-alphatensor)**<br>[Discovering faster matrix multiplication algorithms with reinforcement learning](https://doi.org/10.1038/s41586-022-05172-4) | 用强化学习搜索矩阵乘法对应的张量分解，得到可通过代数检查的算法。 |

<a name="subfield-math-conjectures"></a>

#### 猜想生成与筛选

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-theorem-evolution-graph"></a>2026 · **[Theorem Evolution Graph](resources/zh/fields/math.md#study-theorem-evolution-graph)**<br>[Guiding AI Agents to Generate Conjectures by Encoding How Theorems Build on One Another](https://arxiv.org/abs/2611.19108v1) | 从种子论文的引文追踪定理的假设和结论如何改变，再据此提出猜想。一位参与盲评的数学家在 12 次选择中有 8 次更喜欢图引导的猜想。 |

<a name="field-physics"></a>

### 物理

12 项研究 · [领域详解](resources/zh/fields/physics.md) · [返回领域总览](#study-directory)

<a name="subfield-physics-equations"></a>

#### 方程与物理规律发现

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-ai-newton"></a>2026 · **[AI-Newton](resources/zh/fields/physics.md#study-ai-newton)**<br>[AI-Newton: A concept-driven physical law discovery system without prior physical knowledge](https://doi.org/10.1103/dvvc-4rsr) | 在 46 种模拟力学实验中整理可复用的物理概念，用更多实验检验并扩展候选关系。系统由此重新得到牛顿第二定律、能量守恒等已知规律。 |
| <a name="paper-ai-feynman"></a>2020 · **[AI Feynman](resources/zh/fields/physics.md#study-ai-feynman)**<br>[AI Feynman: A physics-inspired method for symbolic regression](https://doi.org/10.1126/sciadv.aay2631) | 利用物理启发的结构假设进行符号回归，从数据恢复解析关系。 |
| <a name="paper-ai-physicist"></a>2019 · **[AI Physicist](resources/zh/fields/physics.md#study-ai-physicist)**<br>[Toward an artificial intelligence physicist for unsupervised learning](https://doi.org/10.1103/PhysRevE.100.033311) | 在理论库中存储、统一和复用理论，在不同玩具环境之间积累经验。 |
| <a name="paper-sindy"></a>2016 · **[SINDy](resources/zh/fields/physics.md#study-sindy)**<br>[Discovering governing equations from data by sparse identification of nonlinear dynamical systems](https://doi.org/10.1073/pnas.1517384113) | 在指定函数空间中用稀疏辨识从数据恢复非线性动力系统方程。 |

<a name="subfield-physics-operators"></a>

#### 神经算子与物理模拟

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-pdebench"></a>2022 · **[PDEBench](resources/zh/fields/physics.md#study-pdebench)**<br>[PDEBench: An Extensive Benchmark for Scientific Machine Learning](https://papers.nips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html) | 提供多种 PDE 的数据、生成代码、基线与评估指标，使科学机器学习方法能够在不同方程、参数和正逆问题设置中进行可复现比较。 |
| <a name="paper-deeponet"></a>2021 · **[DeepONet](resources/zh/fields/physics.md#study-deeponet)**<br>[Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators](https://www.nature.com/articles/s42256-021-00302-5) | 以分支网络编码输入函数采样值，以主干网络编码查询位置，组合两者学习非线性算子，使一个模型可回答不同输入函数的解。 |
| <a name="paper-fno"></a>2020 · **[Fourier Neural Operator](resources/zh/fields/physics.md#study-fno)**<br>[Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895) | 在傅里叶空间参数化积分核，学习从输入函数到 PDE 解函数的算子映射，在 Burgers、Darcy 与 Navier–Stokes 任务上评估跨分辨率推断。 |
| <a name="paper-gns"></a>2020 · **[Graph Network Simulator](resources/zh/fields/physics.md#study-gns)**<br>[Learning to Simulate Complex Physics with Graph Networks](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html) | 把粒子体系建模为图，通过消息传递学习流体、刚体与可变形物体的动力学，并以训练噪声减轻长期滚动模拟误差。 |
| <a name="paper-pinn"></a>2019 · **[PINNs](resources/zh/fields/physics.md#study-pinn)**<br>[Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045) | 将已知偏微分方程残差、边界条件与观测数据共同写入训练损失，用神经网络求解正问题并估计逆问题中的未知参数。 |
| <a name="paper-deep-potential"></a>2018 · **[Deep Potential MD](resources/zh/fields/physics.md#study-deep-potential)**<br>[Deep Potential Molecular Dynamics: A Scalable Model with the Accuracy of Quantum Mechanics](https://doi.org/10.1103/PhysRevLett.120.143001) | 用保持物理对称性的局部神经网络近似第一性原理势能，以可扩展计算代价模拟原子动力学，连接量子参考计算与更大规模模拟。 |

<a name="subfield-physics-quantum"></a>

#### 量子实验设计

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-pytheus"></a>2023 · **[PyTheus](resources/zh/fields/physics.md#study-pytheus)**<br>[Digital Discovery of 100 diverse Quantum Experiments with PyTheus](https://doi.org/10.22331/q-2023-12-12-1204) | 通过图表示与搜索产生量子光学实验设计。 |
| <a name="paper-melvin"></a>2016 · **[MELVIN](resources/zh/fields/physics.md#study-melvin)**<br>[Automated Search for new Quantum Experiments](https://doi.org/10.1103/PhysRevLett.116.090405) | 保留较简单量子实验的解，用于加速更复杂实验设计的搜索。 |

<a name="field-robotics"></a>

### 机器人与自动化实验室

15 项研究 · [领域详解](resources/zh/fields/robotics.md) · [返回领域总览](#study-directory)

<a name="subfield-robotics-lab-decisions"></a>

#### 自动化实验室与科学决策

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-eve"></a>2015 · **[Eve](resources/zh/fields/robotics.md#study-eve)**<br>[Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://doi.org/10.1098/rsif.2014.1289) | 将自动筛选、确认实验和计算模型结合成 Eve 药物发现平台，依据筛选结果规划后续测试，并研究被忽视热带病的药物重定位。 |
| <a name="paper-robot-scientist"></a>2009 · **[Robot Scientist · Adam](resources/zh/fields/robotics.md#study-robot-scientist)**<br>[The Automation of Science](https://doi.org/10.1126/science.1165620) | 将假设生成、实验选择、物理执行和假设排除连接起来，研究酵母功能基因组学。 |
| <a name="paper-robot-scientist-2004"></a>2004 · **[Robot Scientist · 2004](resources/zh/fields/robotics.md#study-robot-scientist-2004)**<br>[Functional genomic hypothesis generation and experimentation by a robot scientist](https://www.nature.com/articles/nature02236) | 在酵母功能基因组任务中结合逻辑推理与机器人实验：生成基因功能假设，选择生长实验，读取结果并修订假设。 |

<a name="subfield-robotics-robot-policies"></a>

#### 机器人策略与跨任务迁移

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-autort"></a>2024 · **[AutoRT](resources/zh/fields/robotics.md#study-autort)**<br>[AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents](https://arxiv.org/abs/2401.12963) | 以视觉语言模型理解场景、语言模型提出任务，协调机器人群体收集操作数据，并结合自主策略与人工遥操作。 |
| <a name="paper-octo"></a>2024 · **[Octo](resources/zh/fields/robotics.md#study-octo)**<br>[Octo: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213) | 利用 Open X-Embodiment 轨迹训练开源通用策略，以语言或目标图像指定任务，并通过微调适配新的传感器和动作空间。 |
| <a name="paper-pi0"></a>2024 · **[π₀](resources/zh/fields/robotics.md#study-pi0)**<br>[π₀: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164v1) | 在预训练视觉语言模型上加入流匹配动作生成模块，学习连续动作序列，并探索跨机器人操作任务的预训练与微调。 |
| <a name="paper-aloha"></a>2023 · **[ALOHA / ACT](resources/zh/fields/robotics.md#study-aloha)**<br>[Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705) | 构建低成本双臂遥操作平台，并用 ACT 动作分块 Transformer 从人类示范学习精细操作，缓解长序列执行中的误差累积。 |
| <a name="paper-open-x-embodiment"></a>2023 · **[Open X-Embodiment](resources/zh/fields/robotics.md#study-open-x-embodiment)**<br>[Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864) | 标准化跨机构、多机器人形态的操作数据，训练 RT-X 模型并研究共享数据能否促进跨机器人技能迁移。 |
| <a name="paper-robocat"></a>2023 · **[RoboCat](resources/zh/fields/robotics.md#study-robocat)**<br>[RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation](https://arxiv.org/abs/2306.11706v2) | 使用示范与自主采集片段进行再训练，将自生成经验反馈到通用操作策略。 |
| <a name="paper-rt2"></a>2023 · **[RT-2](resources/zh/fields/robotics.md#study-rt2)**<br>[RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818) | 将动作编码为标记，联合微调视觉语言模型与机器人轨迹，在测试任务中将网络预训练的语义知识转移到控制。 |
| <a name="paper-rt1"></a>2022 · **[RT-1](resources/zh/fields/robotics.md#study-rt1)**<br>[RT-1: Robotics Transformer for Real-World Control at Scale](https://arxiv.org/abs/2212.06817) | 将视觉观察和自然语言指令映射为机器人动作，用多任务真实机器人数据训练共享 Transformer 控制策略。 |

<a name="subfield-robotics-training-procedures"></a>

#### 策略开发与技能习得

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-aspire"></a>2026 · **[ASPIRE](resources/zh/fields/robotics.md#study-aspire)**<br>[ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272v2) | 将机器人程序的修复经验存入技能库。测试时冻结技能库，使用 90 个来源任务的经验后，未见任务的平均成功率从空库的 4.7% 升到 30.5%。 |
| <a name="paper-enpire"></a>2026 · **[ENPIRE](resources/zh/fields/robotics.md#study-enpire)**<br>[ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980v2) | 先以人类反馈构建安全、复位和验证接口，再冻结接口，让智能体编辑策略开发代码与超参数。 |
| <a name="paper-dreureka"></a>2024 · **[DrEureka](resources/zh/fields/robotics.md#study-dreureka)**<br>[DrEureka: Language Model Guided Sim-To-Real Transfer](https://arxiv.org/abs/2406.01967v1) | 联合搜索奖励与域随机化配置，把语言模型辅助的训练配置用于仿真到现实迁移。 |
| <a name="paper-eureka"></a>2024 · **[Eureka](resources/zh/fields/robotics.md#study-eureka)**<br>[Eureka: Human-Level Reward Design via Coding Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2024/hash/70c26937fbf3d4600b69a129031b66ec-Abstract-Conference.html) | 利用任务适应度和奖励分量反馈修订奖励代码，再由策略训练消费这些代码。 |

<a name="field-agents"></a>

### 科学智能体

16 项研究 · [领域详解](resources/zh/fields/agents.md) · [返回领域总览](#study-directory)

<a name="subfield-agents-literature-hypotheses"></a>

#### 文献推理与假设生成

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-ai-co-scientist"></a>2025 · **[AI co-scientist](resources/zh/fields/agents.md#study-ai-co-scientist)**<br>[Towards an AI co-scientist](https://arxiv.org/abs/2502.18864v1) | 智能体根据研究者给出的目标提出、讨论并排序假设。作者对其中部分假设进行了后续实验。 |
| <a name="paper-paperqa2"></a>2024 · **[PaperQA2](resources/zh/fields/agents.md#study-paperqa2)**<br>[Language agents achieve superhuman synthesis of scientific knowledge](https://arxiv.org/abs/2409.13740) | 扩展文献搜索、证据综合与矛盾识别流程，在 LitQA2 及论文报告的人机评测中分析科研知识综合能力。 |
| <a name="paper-researchagent"></a>2024 · **[ResearchAgent](resources/zh/fields/agents.md#study-researchagent)**<br>[ResearchAgent: Iterative Research Idea Generation over Scientific Literature with Large Language Models](https://arxiv.org/abs/2404.07738) | 以核心论文、学术图谱和实体知识扩展研究背景，利用评审智能体反复修订研究问题、方法和实验设想。 |
| <a name="paper-paperqa"></a>2023 · **[PaperQA](resources/zh/fields/agents.md#study-paperqa)**<br>[PaperQA: Retrieval-Augmented Generative Agent for Scientific Research](https://arxiv.org/abs/2312.07559) | 将全文检索、相关性判断和检索增强生成组合为科研问答智能体，并通过 LitQA 评估需要科学文献支持的问题。 |

<a name="subfield-agents-research-campaigns"></a>

#### 计算研究与结果验证

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-evidence-tree"></a>2026 · **[EvidenceTree](resources/zh/fields/agents.md#study-evidence-tree)**<br>[EvidenceTree: An Auditable Confirmation Harness for Adaptive Scientific Agents](https://arxiv.org/abs/2612.02770v1) | 先登记待检验的主张，再开放留出结果。研究者在 Iris 超参数搜索中用 150 组配对试验追踪错误确认。 |
| <a name="paper-agent-laboratory"></a>2025 · **[Agent Laboratory](resources/zh/fields/agents.md#study-agent-laboratory)**<br>[Agent Laboratory: Using LLM Agents as Research Assistants](https://arxiv.org/abs/2501.04227) | 从研究者提出的问题出发，组织文献综述、计算实验和报告写作，并允许用户在各阶段反馈和干预。 |
| <a name="paper-ai-scientist-v2"></a>2025 · **[AI Scientist-v2](resources/zh/fields/agents.md#study-ai-scientist-v2)**<br>[The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) | 以实验管理器和智能体树搜索生成研究方向、运行计算实验、分析结果并撰写论文，减少对人工预设代码模板的依赖。 |
| <a name="paper-kosmos"></a>2025 · **[Kosmos](resources/zh/fields/agents.md#study-kosmos)**<br>[Kosmos: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) | 围绕用户目标与数据集，用共享结构化世界模型协调文献搜索、数据分析和假设迭代，并将报告陈述连接到代码或原始文献。 |
| <a name="paper-ai-scientist"></a>2024 · **[The AI Scientist](resources/zh/fields/agents.md#study-ai-scientist)**<br>[The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292v1) | 将自动化扩展到实验实现、结果报告和评审，使端到端研究工作流成为可测试对象。 |

<a name="subfield-agents-skills-memory"></a>

#### 经验、记忆与可复用技能

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-reflexion"></a>2023 · **[Reflexion](resources/zh/fields/agents.md#study-reflexion)**<br>[Reflexion: language agents with verbal reinforcement learning](https://doi.org/10.52202/075280-0377) | 把反馈保留为可供后续尝试使用的文本经验。 |
| <a name="paper-voyager"></a>2023 · **[Voyager](resources/zh/fields/agents.md#study-voyager)**<br>[Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291v2) | 将经历转化为可执行技能库，后续任务检索并消费先前技能。 |

<a name="subfield-agents-improvers"></a>

#### 自我修改与改进程序评估

| 年份、研究与论文 | 主要贡献 |
| --- | --- |
| <a name="paper-aide-squared"></a>2026 · **[AIDE²](resources/zh/fields/agents.md#study-aide-squared)**<br>[Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457v1) | 让研究智能体改写自身代码，并比较新旧版本在共同起点上改进同一研究程序的能力。 |
| <a name="paper-organon"></a>2026 · **[Organon](resources/zh/fields/agents.md#study-organon)**<br>[Organon: From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046v1) | 在 AHC026 算法竞赛任务上，系统分析了历次候选程序的表现，随后调整父代选择规则，并在同一次搜索中实际使用了新规则。 |
| <a name="paper-alphaevolve"></a>2025 · **[AlphaEvolve](resources/zh/fields/agents.md#study-alphaevolve)**<br>[AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131v1) | 在程序发现过程中共同演化元提示；综述提取张量分解消融作为有边界的过程组合比较。 |
| <a name="paper-dgm"></a>2025 · **[Darwin Gödel Machine](resources/zh/fields/agents.md#study-dgm)**<br>[Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954v3) | 让演化中的智能体生成后续修改，并与始终由初始元智能体修改的对照比较。 |
| <a name="paper-stop"></a>2024 · **[STOP](resources/zh/fields/agents.md#study-stop)**<br>[Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304v3) | 让改进程序作用于自身实现，比较后续计算任务上的改进效用；综述同时记录正向和退化结果。 |

<!-- END STUDY DIRECTORY -->

<a name="mechanisms"></a>

## 跨学科的方法分类

电池实验室可以在沿用同一条实验选择规则的同时找到更好的快充方案。下一轮研究也可能继承一条修改过的规则。要进一步检验递归改进，需要追踪系统先前做出的修改，看它是否改善了开发下一条规则的程序。[概念框架，第 7–11 页](paper/survey.pdf#page=7)

<a name="一项研究能给下一项研究留下什么"></a>

<picture>
  <source media="(max-width: 600px)" srcset="assets/survey-cover.zh-CN.mobile.png">
  <img src="assets/survey-cover.zh-CN.png" alt="一次研究可以改变科学知识 K、研究能力 C，或改变更新研究能力的程序 U。" width="100%">
</picture>

上面的文献按科学问题归类。论文第 3 节提供了另一条读法：先找出**被修改的对象**，再追踪哪一次后续决策用到了它。同样写着“记忆”或“反馈”的两篇研究，实际检验的可能是两种不同的主张。[机制，第 11–13 页](paper/survey.pdf#page=11)

| 被修改的对象 | 代表论文及其实际比较 |
| --- | --- |
| **工作流记忆** | [MoLRSI](#paper-molrsi) 将过去的工作流记录用于新的分子预测终点。每个目标上，两组各有 20 次搜索机会。六个终点的平均留出集精确率–召回率曲线下面积均提高，但不同终点共用了大量化合物。这项比较主要回答经验能否在预测终点之间复用。 |
| **模型参数** | [GNoME](#paper-gnome) 对选出的晶体做第一性原理计算，再将结果带回训练。六轮后，形成能预测误差从 21 降至 11 meV/原子。这段历史中，训练数据与模型同时发生了变化。 |
| **可复用的搜索组件** | [MELVIN](#paper-melvin) 将有效的光学组件组合留给后续计算设计；[FunSearch](#paper-funsearch) 保留通过评估的程序，让后续搜索从中产生新的数学构造。两项研究都改变了下一轮搜索可调用的对象。 |
| **实验选择策略** | [CAMEO](#paper-cameo) 根据实测数据更新物相图，据此决定下一个测量位置。[电池快充研究](#paper-battery-optimization) 根据早期寿命估计选择下一批待测方案。阅读这两项工作时，可以沿记录核对：在做出决定的那一刻，研究者已经看到了哪些证据？ |
| **更新程序本身** | [Organon](#paper-organon) 记录修改后的父代选择规则何时投入后续搜索。[AIDE²](#paper-aide-squared) 让两个改进程序分别修改同一个起始研究系统。前者定位搜索过程中发生的改变，后者比较从同一起点出发时各程序带来的增益。 |

<a name="evidence"></a>

## 七个科学领域的证据支持到哪里？

下图对应论文图 13。每一格是一个领域里针对一项主张的代表性案例。**直接检验**测量了指定结果，或改变了某项输入；**路径追踪**记录了某项变化怎样进入后续决策；**拟议检验**指出还需要怎样的比较才能回答问题。[逐格查阅证据及原文](docs/evidence-map.md) · [论文图 13，第 63 页](paper/survey.pdf#page=63)

<a href="docs/evidence-map.md">
<picture>
  <source media="(max-width: 600px)" srcset="assets/evidence-overview.zh-CN.mobile.png">
  <img src="assets/evidence-overview.zh-CN.png" alt="七个领域与五种主张组成 35 格，其中有 17 项直接检验、6 条已追踪的反馈路径和 12 项拟议检验。点击可读每格解释与原始来源。" width="100%">
</picture>
</a>

七个领域都能找到验证了科学产出的研究，也都能找到在新实例上检验继承能力的研究。对照“改进程序是否进步”这一列，七行呈现的都是拟议实验。另一个机器学习基准上的 AIDE² 已经做了共同起点比较，也说明了一点：可以把问题检验得很明确，实验结果仍可能不足以判定哪种程序更好。

### 三项跨学科发现

1. **固定的研究方法也可以有效利用反馈。** 在快充实验中，早期寿命估计更新了响应模型，模型又影响下一批实验的选择。研究者随后用长周期实验检验了九种方案。即使把同一方案放到五十个独立电芯上测试，也可能只观察到一次找到它的搜索过程。要判断寿命估计的精度，可以增加电芯。要判断搜索策略的可靠性，需要独立重复搜索。[快充研究记录](#paper-battery-optimization) · [证据解读](resources/evidence.md)
2. **经验的价值，可以在后来者接手时测量。** ASPIRE 将通过验证的修复方法保存在技能库中。在留出的 LIBERO-Pro Long 仿真任务上，使用空库的平均成功率为 4.7%，使用已经建好并冻结的技能库后为 30.5%。这项比较测出了这一个库的用处。若要知道系统有多大把握再次学到有用的修复方法，需要从头独立构建多个库。[ASPIRE 研究记录](#paper-aspire) · [原始研究](https://arxiv.org/abs/2607.00272v2)
3. **证明更新程序本身变得更好，需要另一种证据。** AIDE² 让两种更新程序分别修改同一个起始智能体的副本。每组三次运行，最终平均得分为 0.780 和 0.782，程序孰优仍无定论。Organon 的运行记录则能追踪一条修改后的父代选择规则何时投入搜索，但同期还有其他改动，难以单独估计该规则的贡献。前一种比较衡量增益，后一种追踪指出了值得进一步检验的原因。[AIDE²](#paper-aide-squared) · [Organon](#paper-organon) · [四项实际研究的对照](docs/evaluating-rsi.md#four-reported-comparisons)

### 五种主张，各需要什么证据？

同一篇论文中的不同实验可以支持不同主张。跨学科证据图谱将七个领域的实例逐格展开，标明哪些来自直接检验，哪些追踪了反馈如何进入决策，哪些是综述提出的实验。[七个领域的证据图谱（英文）](docs/evidence-map.md)

| 主张 | 阅读时可以查什么 |
| --- | --- |
| [科学产出](docs/evidence-map.md#scientific-output) | 用测量检验候选结构，或针对形式化命题核验证明。 |
| [反馈得到使用](docs/evidence-map.md#feedback-use) | 从一次观测追踪到后续选择。有条件时改变反馈，观察决策是否随之改变。 |
| [研究能力得到保留](docs/evidence-map.md#retained-capability) | 给原方法和修订方法可比的起始信息，在新任务上比较表现。 |
| [更新程序有所改进](docs/evidence-map.md#improver-gain) | 让两代程序在相同起点和可比预算下更新研究系统，分别测量相对起点的增益。 |
| [增益具有递归来源](docs/evidence-map.md#recursive-origin) | 改变系统先前自主产生的修改能否参与后续方法开发，再比较两种学习历史产生的更新程序。 |

论文提出的**科学更新约定（scientific update contract）**从观测及其成立条件出发，记下它促成的方法修改和采纳这项修改时所用的检验，指明哪项未来决策会复用它，以及届时用什么独立证据检验其价值。更正发生时，这条记录尤其重要。A-Lab 的作者重新分析原始衍射数据并修订物相判定后，后来者需要知道哪些训练标签、预测或合成方案用过旧判定，才能确定哪些结果值得重查。[更新约定，第 9 页](paper/survey.pdf#page=9) · [A-Lab 更正与证据](resources/evidence.md) · [填写示例](resources/alab-report.json)

## 把两项研究放在一起读

**什么证据足以确认一种晶体结构？** GNoME 在留出的晶体结构上检验形成能预测。XCAPE 从相反方向入手，根据衍射数据反推候选原子坐标。在模拟衍射图样上，它恢复了 77 个已知结构中的 71 个。在实验图样上，测试的 12 个已知结构全部恢复。研究还提出了另外 12 个结构判定，有待实验确认。如果下一项研究要把这些材料用作训练标签，已知结构的恢复结果和新提出的判定就需要分别记录。[GNoME](https://doi.org/10.1038/s41586-023-06735-9) · [XCAPE](https://arxiv.org/abs/2611.23760v1) · [材料领域指南](resources/zh/fields/materials.md)

**怎样知道提出猜想的系统变成了更好的老师？** 形式化检查器能核验证明，数学家可以判断一个猜想值不值得研究。在自博弈中，证明器成功解出的问题还会影响下一轮训练题目的选择。综述建议让早期和后期的猜想生成器分别教相同的起始证明器，再用预留的定理族检验各自教出了什么。这样，“更会提问题”就有了可以在下一位研究者身上观察到的后果。[猜想价值判断研究](https://arxiv.org/abs/2611.19108v1) · [自博弈定理证明](https://proceedings.mlr.press/v267/dong25h.html) · [拟议检验，第 49 页](paper/survey.pdf#page=49)

<a name="evaluation"></a>

## 设计一项能区分这些主张的实验

<picture>
  <source media="(max-width: 600px)" srcset="assets/common-start.zh-CN.mobile.png">
  <img src="assets/common-start.zh-CN.png" alt="共同起点 90 分，两个后继系统分别得 70 分和 85 分，对应的绝对增益为 −20 和 −5。" width="100%">
</picture>

先把原系统作为一项可保留的选择。在论文算例中，它在预留评测上得 **90 分**。两种更新程序分别修改它的副本，得到 **70 分**和 **85 分**。后一种程序比前一种高 **15 分**，相对起点的绝对增益却是 **−5 分**。只看两个后继系统，会选 85 分的那一个。把起点评分也列出来，保留原系统才是这次评测下更好的选择。[§13.2 与图 14，第 69–70 页](paper/survey.pdf#page=69)

要检验增益是否具有递归来源，干预应当往前移一轮。例如，让一组猜想生成器在开发中接收不断进步的证明器的反馈，另一组从固定的参照证明器获得反馈。保留原始观测，确保两组接口可用，然后从共同起点比较两组生成器的教学效果。要估计**学习过程本身**的变异，就需要重复完整的开发历史。对同一个已保存系统做多次测试，只能估计在给定这个系统后其执行结果的波动。[评估指南与基准](docs/evaluating-rsi.md) · [可填写的协议模板](resources/evaluation-template.json)

### 下一项研究可以检验的四个假设

| 论文 §12.2 提出的假设 | 可以怎样检验 |
| --- | --- |
| 观测成本越高，选好下一次观测可能越有价值。 | 在高成本与低成本两种情形下，分别衡量改进采样策略和增加候选生成能力带来的收益。 |
| 适用条件随方法一同传递，可能改善迁移表现。 | 将同一方法交给新使用者，分别附上相关条件、不附说明，或附上获取成本相当的无关说明。既记录成功，也记录错误复用造成的损失。 |
| 追踪依赖关系，可能降低纠正科学结论的代价。 | 比较仅更正源记录与据此复查下游依赖两种做法，用人工追踪的依赖作参照。记录人工投入、仍然过时的建议和保留下来的有效能力。 |
| 扩大可修改范围能带来多少好处，取决于瓶颈在哪里。 | 在同等预算下限制或放宽可编辑范围，再按真实瓶颈位于限制范围之内或之外，比较收益、性能倒退和验证成本。 |

这些假设都可以被数据推翻。解释结果之前，应先约定任务总体、成本、接受标准以及哪些证据留作独立确认。[设计假设，第 65–66 页](paper/survey.pdf#page=65) · [研究议程，第 81–83 页](paper/survey.pdf#page=81)

<a name="bibliography"></a>

## 论文、数据与引用

首轮文献检索截至 **2026 年 11 月 2 日**。随后至 **12 月 3 日**的定向更新纳入了十篇预印本。全文含 16 个正文章节、参考文献和产业观点附录。ARBOR 图谱还收录了超出论文书目范围的研究。[12 月 7 日版章节及页码](docs/reading-guide.md#section-map) · [修订稿书目（BibTeX）](paper/references-reviewed.bib) · [双语交互图谱](https://sciaporia.github.io/ai4science-atlas/)

**引用论文**　Yu Sun et al. (2026). *Recursive Self-Improvement for Science: From Automated Discovery to Learning How to Discover*. [12 月 10 日修订稿的 BibTeX](paper/survey.bib) · [GitHub 引用信息](CITATION.cff)

**参与维护**　欢迎推荐研究、指出已更正的结果，或说明一项新比较如何改变现有判断。请附来源版本，以及其他读者可核查的图、表或章节。[贡献指南](CONTRIBUTING.md) · [提交问题或建议](https://github.com/YuSun-Work/rsi-for-science/issues/new/choose) · [历次版本](https://github.com/YuSun-Work/rsi-for-science/releases)
