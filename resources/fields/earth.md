<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# Earth and climate

[All fields](../atlas-index.md) · [Evidence by claim](../../docs/evidence-map.md) · [Survey §8, p. 38](../../paper/survey.pdf#page=38) · [中文](../zh/fields/earth.md)

**What can verify a forecast, and who selected the observations?** GenCast produces several plausible weather trajectories. Average forecast error answers one question. Comparing predicted event probabilities with observed frequencies tests how well the probabilities are calibrated.

| Browse by question | Studies |
| --- | ---: |
| [What is the target of a forecast?](#topic-weather) | 7 |
| [How do models represent uncertainty or physical dynamics?](#topic-uncertainty) | 3 |
| [Which observations can the system choose to collect?](#topic-sampling) | 2 |

[Read 2 study comparisons](#paired-readings)

![Observation choices and the geography of verification affect what can be learned about a changing environment.](../../assets/fields/earth.png)

<a name="topic-weather"></a>

## What is the target of a forecast?

<a name="study-aardvark"></a>

### Aardvark Weather

2025 · [End-to-end data-driven weather prediction](https://www.nature.com/articles/s41586-025-08897-0) · [中文](../zh/fields/earth.md#study-aardvark)

Learns an end-to-end route from observations to global gridded and station forecasts, reducing reliance on conventional numerical-forecast products at deployment.

- **What carries forward.** A learned workflow integrating observation encoding, weather evolution and local prediction.
- **Evidence boundary.** Training still uses reanalysis information, so the system is not independent of physical-model knowledge; resolution and targets matter, and recursive self-improvement is not established.

<a name="study-climax"></a>

### ClimaX

2023 · [ClimaX: A foundation model for weather and climate](https://proceedings.mlr.press/v202/nguyen23a.html) · [中文](../zh/fields/earth.md#study-climax)

Pretrains on climate-simulation data with variable-aware encoding and aggregation, then fine-tunes across weather and climate tasks with differing variables and grids.

- **What carries forward.** Pretrained weights, cross-variable representations and fine-tunable prediction models.
- **Evidence boundary.** Transfer depends on target data and fine-tuning; the foundation-model label does not imply universally reliable prediction or continuing autonomous improvement.

<a name="study-fuxi"></a>

### FuXi

2023 · [FuXi: a cascade machine learning forecasting system for 15-day global weather forecast](https://www.nature.com/articles/s41612-023-00512-1) · [中文](../zh/fields/earth.md#study-fuxi)

Cascades models for successive forecast horizons to reduce error accumulation over fifteen days and explores perturbation-based ensembles for uncertainty estimation.

- **What carries forward.** Horizon-specific models, a cascaded inference workflow and an ensemble-generation scheme.
- **Evidence boundary.** Comparisons on specific metrics do not establish reliable prediction of every extreme event; cascaded inference is not self-improvement of the training mechanism.

<a name="study-graphcast"></a>

### GraphCast

2023 · [Learning skillful medium-range global weather forecasting](https://doi.org/10.1126/science.adi2336) · [中文](../zh/fields/earth.md#study-graphcast)

Learns global atmospheric evolution on a multiscale graph mesh, generating high-resolution ten-day forecasts from reanalysis states and evaluating multiple variables and events.

- **What carries forward.** A pretrained weather-transition model and graph-mesh representation.
- **Evidence boundary.** Deterministic forecasting skill is not complete uncertainty calibration and does not establish reliability under climate-change scenarios or recursive self-improvement.

Compare with [GenCast](#compare-graphcast-gencast)

<a name="study-pangu-weather"></a>

### Pangu-Weather

2023 · [Accurate medium-range global weather forecasting with 3D neural networks](https://www.nature.com/articles/s41586-023-06185-3) · [中文](../zh/fields/earth.md#study-pangu-weather)

Uses a three-dimensional Earth-specific network for atmospheric states and hierarchical temporal aggregation to reduce rollout error in high-resolution medium-range forecasting.

- **What carries forward.** Forecasting networks at multiple time steps and representations of global atmospheric states.
- **Evidence boundary.** Medium-range evaluation from reanalysis does not validate end-to-end raw-observation workflows, long-term climate extrapolation or autonomous algorithm improvement.

<a name="study-earthformer"></a>

### Earthformer

2022 · [Earthformer: Exploring Space-Time Transformers for Earth System Forecasting](https://papers.nips.cc/paper_files/paper/2022/hash/a2affd71d15e8fedffe18d0219f4837a-Abstract-Conference.html) · [中文](../zh/fields/earth.md#study-earthformer)

Combines attention within space–time cuboids with global vectors, testing a spatiotemporal Transformer on precipitation nowcasting and ENSO forecasting.

- **What carries forward.** A spatiotemporal-attention architecture and models trained for specific Earth-system tasks.
- **Evidence boundary.** Architectural flexibility does not validate every timescale or physical process; task models still require training and evaluation, without autonomous discovery or recursive self-improvement.

<a name="study-fourcastnet"></a>

### FourCastNet

2022 · [FourCastNet: A Global Data-driven High-resolution Weather Model using Adaptive Fourier Neural Operators](https://arxiv.org/abs/2202.11214) · [中文](../zh/fields/earth.md#study-fourcastnet)

Applies adaptive Fourier neural operators to high-resolution global short- and medium-range weather prediction, enabling rapid multi-day forecasts and large ensembles.

- **What carries forward.** A reanalysis-trained forecasting model and rapid inference capability.
- **Evidence boundary.** Comparisons at specific lead times and variables do not cover all weather; inference speed excludes full training and data costs and does not demonstrate self-improvement.

Compare with [Fourier Neural Operator](physics.md#compare-fno-fourcastnet) · Related fields · [Physics](physics.md), [Energy](energy.md)

<a name="topic-uncertainty"></a>

## How do models represent uncertainty or physical dynamics?

<a name="study-aurora"></a>

### Aurora

2025 · [A foundation model for the Earth system](https://doi.org/10.1038/s41586-025-09005-y) · [中文](../zh/fields/earth.md#study-aurora)

Adapts a pretrained Earth-system model to multiple forecasting tasks, demonstrating reusable atmospheric prediction.

- **What carries forward.** Pretrained and fine-tuned model weights.
- **Evidence boundary.** 74% is the fraction of targets matching or exceeding CAMS, not a 74% error reduction; CAMS analysis is an assimilated product rather than independent direct measurement.

<a name="study-gencast"></a>

### GenCast

2024 · [Probabilistic weather forecasting with machine learning](https://doi.org/10.1038/s41586-024-08252-9) · [中文](../zh/fields/earth.md#study-gencast)

Generates multiple global weather trajectories, extending medium-range prediction to fifteen-day probabilistic ensembles evaluated with distribution- and event-related metrics.

- **What carries forward.** A probabilistic forecast model, sampling procedure and ensembles of weather trajectories.
- **Evidence boundary.** Dated by its 2024 online publication, with a 2025 journal issue. Ensemble validation depends on targets and periods and does not establish climate extrapolation or recursive self-improvement.

Compare with [GraphCast](#compare-graphcast-gencast)

<a name="study-neuralgcm"></a>

### NeuralGCM

2024 · [Neural general circulation models for weather and climate](https://doi.org/10.1038/s41586-024-07744-y) · [中文](../zh/fields/earth.md#study-neuralgcm)

Combines physical dynamics with learned parameterizations for conditional weather and climate simulation.

- **What carries forward.** Learned parameterizations and the physical simulator.
- **Evidence boundary.** Stability results use prescribed sea-surface temperature and sea ice; repeated initializations are not independent learning campaigns or evidence of recursion.

Related fields · [Physics](physics.md)

<a name="topic-sampling"></a>

## Which observations can the system choose to collect?

<a name="study-ocean-adaptive-sampling"></a>

### Adaptive ocean sampling

2026 · [Closed-Loop Adaptive Sampling on a Generative Ocean Model](https://arxiv.org/abs/2611.05776v1) · [中文](../zh/fields/earth.md#study-ocean-adaptive-sampling)

In simulations based on reanalyses of two ocean regions, ensemble spread guides sampling. Each new measurement then updates the estimated ocean state.

- **What carries forward.** The updated ocean state carries into the next round of forecasts and sampling decisions.
- **Evidence boundary.** For California Current temperature with 20 and 50 simulated vehicles, a regular coverage route had the lowest mean error. Forecasts could agree in regions where they were wrong.

Compare with [Adaptive AUV](#compare-adaptive-auv-ocean-adaptive-sampling) · [Survey, p. 40](../../paper/survey.pdf#page=40) · Related fields · [Robotics and labs](robotics.md)

<a name="study-adaptive-auv"></a>

### Adaptive AUV

2024 · [Efficient 3D real-time adaptive AUV sampling of a river plume front](https://doi.org/10.3389/fmars.2023.1319719) · [中文](../zh/fields/earth.md#study-adaptive-auv)

Combines an ocean-model spatial prior with in-situ salinity measurements, selecting later waypoints by an uncertainty criterion.

- **What carries forward.** Salinity observations and an updated spatial posterior.
- **Evidence boundary.** Evidence includes simulated repetitions and one approximately 1.5-hour paired field mission; improvement of the sampling algorithm across missions is not established.

Compare with [Adaptive ocean sampling](#compare-adaptive-auv-ocean-adaptive-sampling) · Related fields · [Robotics and labs](robotics.md)

## Paired readings

<a name="compare-graphcast-gencast"></a>

### Deterministic and probabilistic forecasting

[GraphCast](#study-graphcast) · [GenCast](#study-gencast)

Single-trajectory error and ensemble calibration answer different questions about a forecast. Compare performance at the endpoint a downstream decision will use.

<a name="compare-adaptive-auv-ocean-adaptive-sampling"></a>

### Choosing where to sample

[Adaptive AUV](#study-adaptive-auv) · [Adaptive ocean sampling](#study-ocean-adaptive-sampling)

A field deployment and a regional reanalysis simulation examine sampling decisions under different observation conditions.

[Return to the full catalog](../atlas-index.md)
