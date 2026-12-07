# ![科学研究中的递归自我改进｜Recursive Self-Improvement for Science: A Survey](assets/survey-cover.png)

**[阅读论文](paper/survey.pdf) · [探索 ARBOR 图谱](https://sciaporia.github.io/ai4science-atlas/) · [查阅 141 项研究](resources/zh/atlas-index.md) · [跨学科证据图（英文）](docs/evidence-map.md) · [English](README.md)**

**科学研究中的递归自我改进**　从自动化发现到学会如何发现

Yu Sun 等，2026 年

实验室根据电池早期循环的数据估计寿命，决定下一批测试哪些快充方案。随后，长周期实验给出了入选方案的实际表现。**等新一批电池到来，上一次搜索的经验能帮助实验室更好地做下一次研究吗？** 寿命可以测得很准，搜索也可以很高效，这个问题依然值得单独检验。要回答它，得找出上一轮留下了哪项方法修改，再看它在新一轮研究中改变了什么。[论文开篇，第 5 页](paper/survey.pdf#page=5) · [快充实验原文](https://doi.org/10.1038/s41586-020-1994-5)

- **理解综述。** 从快充实验读到检验递归改进的实验设计，可按问题选择不同路线。[阅读指南（英文）](docs/reading-guide.md)
- **寻找可比研究。** 看每项工作留下了什么、在哪里检验、结论适用于哪些条件。[中文领域指南](resources/zh/atlas-index.md)
- **设计评估。** 选择对照条件、独立重复的单位和确认结果所需的证据。[评估指南（英文）](docs/evaluating-rsi.md)

## 一项研究能给下一项研究留下什么？

一次实验可能增加**科学知识（K）**，例如测得电池寿命、判定晶体物相，或验证一个定理。它也可能改变**研究能力（C）**，例如下一位研究者继承了更好的模型、工具或实验选择规则。再往前追一步，**更新程序（U）**决定系统如何提出、筛选并保留这些方法修改。当系统先前产生的修改又改变了更新程序，并影响它随后能学到什么，就有了一条可以检验的递归路径。[概念框架，第 7–11 页](paper/survey.pdf#page=7)

![论文图 1。沿三项连续研究观察，新的观测增加知识，保留下来的方法修改改变能力。当较早的一次修改改变了产生后续修改的程序，就出现了递归路径。](assets/what-changes.png)

### 三项跨学科发现

1. **固定的研究方法也可以有效利用反馈。** 在快充实验中，早期寿命估计更新了响应模型，模型又影响下一批实验的选择。研究者随后用长周期实验检验了九种方案。即使把同一方案放到五十个独立电芯上测试，也可能只观察到一次找到它的搜索过程。要判断寿命估计的精度，可以增加电芯。要判断搜索策略的可靠性，需要独立重复搜索。[快充研究记录](resources/zh/fields/energy.md#study-battery-optimization) · [证据解读](resources/evidence.md)
2. **经验的价值，可以在后来者接手时测量。** ASPIRE 将通过验证的修复方法保存在技能库中。在留出的 LIBERO-Pro Long 仿真任务上，使用空库的平均成功率为 4.7%，使用已经建好并冻结的技能库后为 30.5%。这项比较测出了这一个库的用处。若要知道系统有多大把握再次学到有用的修复方法，需要从头独立构建多个库。[ASPIRE 研究记录](resources/zh/fields/robotics.md#study-aspire) · [原始研究](https://arxiv.org/abs/2607.00272v2)
3. **证明更新程序本身变得更好，需要另一种证据。** AIDE² 让两种更新程序分别修改同一个起始智能体的副本。每组三次运行，最终平均得分为 0.780 和 0.782，程序孰优仍无定论。Organon 的运行记录则能追踪一条修改后的父代选择规则何时投入搜索，但同期还有其他改动，难以单独估计该规则的贡献。前一种比较衡量增益，后一种追踪指出了值得进一步检验的原因。[AIDE²](resources/zh/fields/agents.md#study-aide-squared) · [Organon](resources/zh/fields/agents.md#study-organon) · [四项实际研究的对照](docs/evaluating-rsi.md#four-reported-comparisons)

## 五种主张，各需要什么证据？

同一篇论文中的不同实验可以支持不同主张。跨学科证据图谱将七个领域的实例逐格展开，标明哪些来自直接检验，哪些追踪了反馈如何进入决策，哪些是综述提出的实验。[七个领域的证据图谱（英文）](docs/evidence-map.md)

| 主张 | 阅读时可以查什么 |
| --- | --- |
| [科学产出](docs/evidence-map.md#scientific-output) | 用测量检验候选结构，或针对形式化命题核验证明。 |
| [反馈得到使用](docs/evidence-map.md#feedback-use) | 从一次观测追踪到后续选择。有条件时改变反馈，观察决策是否随之改变。 |
| [研究能力得到保留](docs/evidence-map.md#retained-capability) | 给原方法和修订方法可比的起始信息，在新任务上比较表现。 |
| [更新程序有所改进](docs/evidence-map.md#improver-gain) | 让两代程序在相同起点和可比预算下更新研究系统，分别测量相对起点的增益。 |
| [增益具有递归来源](docs/evidence-map.md#recursive-origin) | 改变系统先前自主产生的修改能否参与后续方法开发，再比较两种学习历史产生的更新程序。 |

论文提出的**科学更新约定（scientific update contract）**从观测及其成立条件出发，记下它促成的方法修改和采纳这项修改时所用的检验，指明哪项未来决策会复用它，以及届时用什么独立证据检验其价值。更正发生时，这条记录尤其重要。A-Lab 的作者重新分析原始衍射数据并修订物相判定后，后来者需要知道哪些训练标签、预测或合成方案用过旧判定，才能确定哪些结果值得重查。[更新约定，第 9 页](paper/survey.pdf#page=9) · [A-Lab 更正与证据](resources/evidence.md) · [填写示例](resources/alab-report.json)

## 按研究领域查阅

**141 项研究，七个学科，两个跨学科分支，55 条附有比较理由的研究关联。** 每份领域指南都说明哪些问题把这些工作联系起来。关联说明给出并读两项研究的理由，也指出类比在什么条件下成立。[完整索引](resources/zh/atlas-index.md) · [双语数据](data/catalog.json) · [数据字段与使用说明](data/README.md) · [12 月文献导读](docs/edition-notes.md)

| 领域 | 可以追问的问题 |
| --- | --- |
| [生命科学 · 24 项](resources/zh/fields/bio.md) | 换一个细胞群体或一种测量条件，怎样检验单细胞模型究竟迁移了哪项能力？[scGPT](resources/zh/fields/bio.md#study-scgpt) |
| [化学 · 22 项](resources/zh/fields/chemistry.md) | 在一个终点上积累的工作流能否帮助预测另一终点？两个任务用了多少相同的化合物？[MolRSI](resources/zh/fields/chemistry.md#study-molrsi) |
| [材料 · 17 项](resources/zh/fields/materials.md) | 哪些决策依赖计算得到的稳定性，哪些依赖实测衍射数据？物相判定修订后，哪些决策应当重查？[GNoME](resources/zh/fields/materials.md#study-gnome) · [A-Lab](resources/zh/fields/materials.md#study-a-lab) |
| [能源 · 10 项](resources/zh/fields/energy.md) | 当关键结果数月后才揭晓，搜索程序在当时究竟能用到哪些信息？[电池快充优化](resources/zh/fields/energy.md#study-battery-optimization) |
| [环境 · 12 项](resources/zh/fields/earth.md) | 如果多个预测在同一区域一致出错，当前采样策略还有机会发现这个误差吗？[自适应海洋采样](resources/zh/fields/earth.md#study-ocean-adaptive-sampling) |
| [数学 · 13 项](resources/zh/fields/math.md) | 谁来核验一个构造是否成立？谁来判断一个猜想是否值得投入时间？[FunSearch](resources/zh/fields/math.md#study-funsearch) · [定理演化图](resources/zh/fields/math.md#study-theorem-evolution-graph) |
| [物理 · 12 项](resources/zh/fields/physics.md) | 后来者拿到一个候选方程时，还需要哪些观测和假设，才能把它与另一种解释区分开来？[SINDy](resources/zh/fields/physics.md#study-sindy) · [AI-Newton](resources/zh/fields/physics.md#study-ai-newton) |
| [机器人与自动化实验室 · 15 项](resources/zh/fields/robotics.md) | 哪些执行步骤和修复方法能被新任务继承？哪些还需要在新设备上验证？[ASPIRE](resources/zh/fields/robotics.md#study-aspire) |
| [科学智能体 · 16 项](resources/zh/fields/agents.md) | 当代码、记忆和搜索规则共同演化时，怎样比较才能辨认各自的贡献？[AIDE²](resources/zh/fields/agents.md#study-aide-squared) · [Organon](resources/zh/fields/agents.md#study-organon) |

## 把两项研究放在一起读

**什么证据足以确认一种晶体结构？** GNoME 在留出的晶体结构上检验形成能预测。XCAPE 从相反方向入手，根据衍射数据反推候选原子坐标。在模拟衍射图样上，它恢复了 77 个已知结构中的 71 个。在实验图样上，测试的 12 个已知结构全部恢复。研究还提出了另外 12 个结构判定，有待实验确认。如果下一项研究要把这些材料用作训练标签，已知结构的恢复结果和新提出的判定就需要分别记录。[GNoME](https://doi.org/10.1038/s41586-023-06735-9) · [XCAPE](https://arxiv.org/abs/2611.23760v1) · [材料领域指南](resources/zh/fields/materials.md)

**怎样知道提出猜想的系统变成了更好的老师？** 形式化检查器能核验证明，数学家可以判断一个猜想值不值得研究。在自博弈中，证明器成功解出的问题还会影响下一轮训练题目的选择。综述建议让早期和后期的猜想生成器分别教相同的起始证明器，再用预留的定理族检验各自教出了什么。这样，“更会提问题”就有了可以在下一位研究者身上观察到的后果。[猜想价值判断研究](https://arxiv.org/abs/2611.19108v1) · [自博弈定理证明](https://proceedings.mlr.press/v267/dong25h.html) · [拟议检验，第 49 页](paper/survey.pdf#page=49)

## 设计一项能区分这些主张的实验

![共同起点的算例。保留原系统得 90 分，较早的程序更新后得 70 分，较晚的程序更新后得 85 分。两种程序相对起点的增益分别为 −20 分和 −5 分。](assets/common-start.png)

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

## 论文、数据与引用

首轮文献检索截至 **2026 年 11 月 2 日**。随后至 **12 月 3 日**的定向更新纳入了十篇预印本。全文含 16 个正文章节、参考文献和产业观点附录。ARBOR 图谱还收录了超出论文书目范围的研究。[完整章节与页码](docs/reading-guide.md#section-map) · [论文的 242 条参考文献（BibTeX）](paper/references.bib) · [双语交互图谱](https://sciaporia.github.io/ai4science-atlas/)

**引用论文**　Yu Sun et al. (2026). *Recursive Self-Improvement for Science: A Survey*. [含全部 22 位作者的 BibTeX](paper/survey.bib) · [GitHub 引用信息](CITATION.cff)

**参与维护**　欢迎推荐研究、指出已更正的结果，或说明一项新比较如何改变现有判断。请附来源版本，以及其他读者可核查的图、表或章节。[贡献指南](CONTRIBUTING.md) · [提交问题或建议](https://github.com/YuSun-Work/rsi-for-science/issues/new/choose) · [历次版本](https://github.com/YuSun-Work/rsi-for-science/releases)
