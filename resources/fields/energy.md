<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# Energy

[All fields](../atlas-index.md) · [Evidence by claim](../../docs/evidence-map.md) · [Survey §7, p. 33](../../paper/survey.pdf#page=33) · [中文](../zh/fields/energy.md)

**Which outcomes were observable when a decision was made?** A full battery lifetime takes time to observe. In fast-charging studies, early cycles helped estimate lifetime and choose the next batch of protocols. Longer cycling tests then assessed the selected protocols.

| Browse by question | Studies |
| --- | ---: |
| [When are lifetime measurements available to the search?](#topic-batteries) | 3 |
| [Which material or device property is tested?](#topic-energy-materials) | 4 |
| [What distinguishes a forecast from a control decision?](#topic-forecasts-control) | 3 |

[Read 2 study comparisons](#paired-readings)

![Early proxy measurements can guide selection while the cells continue ageing toward a measured lifetime.](../../assets/fields/energy.png)

<a name="topic-batteries"></a>

## When are lifetime measurements available to the search?

<a name="study-discovery-learning-battery"></a>

### Discovery Learning

2026 · [Discovery Learning predicts battery cycle life from minimal experiments](https://www.nature.com/articles/s41586-025-09951-7) · [中文](../zh/fields/energy.md#study-discovery-learning-battery)

Combines active learning, physics-guided features and zero-shot transfer to estimate new battery-design lifetimes from historical designs and limited early-cycle experiments, tested on industrial pouch cells.

- **What carries forward.** Transferable lifetime models, experiment-selection procedures and cross-design battery validation data.
- **Evidence boundary.** Estimated time and energy savings depend on study cost assumptions; limited-experiment predictions remain chemistry- and protocol-dependent and do not demonstrate general recursive self-improvement.

<a name="study-battery-optimization"></a>

### Battery optimization

2020 · [Closed-loop optimization of fast-charging protocols for batteries with machine learning](https://doi.org/10.1038/s41586-020-1994-5) · [中文](../zh/fields/energy.md#study-battery-optimization)

Combines early-life prediction with Bayesian optimization to search fast-charging protocols across four experimental batches.

- **What carries forward.** Experimental measurements and an updated Gaussian-process posterior.
- **Evidence boundary.** The early-life predictor is pretrained; the 16-day search excludes predictor training and later validation, and the optimizer itself is not revised.

Compare with [Early battery lifetime](#compare-battery-lifetime-battery-optimization) · Related fields · [Materials](materials.md)

<a name="study-battery-lifetime"></a>

### Early battery lifetime

2019 · [Data-driven prediction of battery cycle life before capacity degradation](https://www.nature.com/articles/s41560-019-0356-8) · [中文](../zh/fields/energy.md#study-battery-lifetime)

Extracts degradation-related signals from early-cycle voltage curves to predict cycle life before visible capacity loss, offering a route to shorten battery evaluation.

- **What carries forward.** Early-cycle features, lifetime predictors and controlled battery-cycling data.
- **Evidence boundary.** Validation concerns particular LFP–graphite cells and fast-charge protocols; early prediction is not closed-loop optimization, cross-chemistry validation or recursive self-improvement.

Compare with [Battery optimization](#compare-battery-lifetime-battery-optimization)

<a name="topic-energy-materials"></a>

## Which material or device property is tested?

<a name="study-clio"></a>

### Clio

2022 · [Autonomous optimization of non-aqueous Li-ion battery electrolytes via robotic experimentation and machine learning coupling](https://doi.org/10.1038/s41467-022-32938-1) · [中文](../zh/fields/energy.md#study-clio)

Couples robotic conductivity measurements to Dragonfly Bayesian optimization, completing 42 evaluations in two work-days.

- **What carries forward.** Electrolyte conductivity observations and optimization state.
- **Evidence boundary.** Pouch-cell validation is separate from optimization and involves manual filling; sixfold acceleration comes from simulated comparisons, not replicated physical campaigns.

Related fields · [Chemistry](chemistry.md), [Robotics and labs](robotics.md)

<a name="study-oc22"></a>

### Open Catalyst 2022

2022 · [The Open Catalyst 2022 (OC22) Dataset and Challenges for Oxide Electrocatalysts](https://arxiv.org/abs/2206.08917) · [中文](../zh/fields/energy.md#study-oc22)

Extends open catalysis evaluation to oxide electrocatalysts, defining total-energy, force and structure tasks from DFT calculations of oxide surfaces and adsorbates.

- **What carries forward.** An oxide-electrocatalyst dataset, evaluation tasks and reproducible data splits.
- **Evidence boundary.** Charge, magnetism and reaction environments complicate generalization; computed-energy prediction does not replace operating-condition electrocatalysis validation or prove recursive self-improvement.

Compare with [Open Catalyst 2020](#compare-oc20-oc22) · Related fields · [Chemistry](chemistry.md), [Materials](materials.md)

<a name="study-oc20"></a>

### Open Catalyst 2020

2021 · [Open Catalyst 2020 (OC20) Dataset and Community Challenges](https://doi.org/10.1021/acscatal.0c04525) · [中文](../zh/fields/energy.md#study-oc20)

Builds open tasks from large-scale DFT relaxations of adsorbates on catalyst surfaces, evaluating energies, forces and relaxed structures with explicit generalization splits.

- **What carries forward.** Catalyst-surface calculations, task definitions and out-of-domain evaluation splits.
- **Evidence boundary.** The 2021 journal article evaluates computational predictions against reference calculations. Catalytic activity and selectivity require physical measurements.

Compare with [Open Catalyst 2022](#compare-oc20-oc22) · Related fields · [Chemistry](chemistry.md), [Materials](materials.md)

<a name="study-ada-lab"></a>

### Ada thin-film lab

2020 · [Self-driving laboratory for accelerated discovery of thin-film materials](https://doi.org/10.1126/sciadv.aaz8867) · [中文](../zh/fields/energy.md#study-ada-lab)

Closes a loop between robotic thin-film fabrication, characterization and experiment selection to optimize organic hole-transport materials relevant to photovoltaic devices.

- **What carries forward.** Experimental data, surrogate models, optimized processing conditions and an automated laboratory workflow.
- **Evidence boundary.** Thin-film mobility is not full-device efficiency or lifetime; selecting experiments within fixed objectives and equipment does not establish improvement of the learning rules themselves.

Related fields · [Materials](materials.md), [Robotics and labs](robotics.md)

<a name="topic-forecasts-control"></a>

## What distinguishes a forecast from a control decision?

<a name="study-windfm"></a>

### WindFM

2025 · [WindFM: An Open-Source Foundation Model for Zero-Shot Wind Power Forecasting](https://arxiv.org/abs/2509.06311v1) · [中文](../zh/fields/energy.md#study-windfm)

Pretrains on large-scale wind-site data and evaluates probabilistic wind-power forecasting on unseen and out-of-distribution sites.

- **What carries forward.** Cross-site forecasting model and uncertainty-estimation capability.
- **Evidence boundary.** Cross-site transfer does not establish learning from the model’s own physical experiments; the source cited is a research preprint.

Related fields · [Earth and climate](earth.md)

<a name="study-timesfm"></a>

### TimesFM

2024 · [A decoder-only foundation model for time-series forecasting](https://proceedings.mlr.press/v235/das24c.html) · [中文](../zh/fields/energy.md#study-timesfm)

Provides reusable time-series forecasting capability for electricity data and downstream energy tasks.

- **What carries forward.** Pretrained time-series forecasting parameters.
- **Evidence boundary.** Pretraining includes electricity data, so not every energy benchmark is unseen; forecasting does not identify intervention effects.

<a name="study-tcv"></a>

### TCV plasma control

2022 · [Magnetic control of tokamak plasmas through deep reinforcement learning](https://doi.org/10.1038/s41586-021-04301-9) · [中文](../zh/fields/energy.md#study-tcv)

Trains a plasma-control policy in simulation and deploys it on the TCV tokamak, demonstrating physical control capability.

- **What carries forward.** Trained control policy.
- **Evidence boundary.** Deployed policy weights are not further tuned; runtime feedback control is not online model updating or research-method improvement.

Related fields · [Physics](physics.md)

## Paired readings

<a name="compare-battery-lifetime-battery-optimization"></a>

### Lifetime prediction and experimental decisions

[Early battery lifetime](#study-battery-lifetime) · [Battery optimization](#study-battery-optimization)

An early lifetime estimate can be assessed against completed cell tests. Using estimates to allocate the next batch adds a distinct question about the search policy.

<a name="compare-oc20-oc22"></a>

### Catalyst generalization evaluation

[Open Catalyst 2020](#study-oc20) · [Open Catalyst 2022](#study-oc22)

Compare task definitions, reference calculations and held-out chemistries across the surface and oxide benchmarks.

[Return to the full catalog](../atlas-index.md)
