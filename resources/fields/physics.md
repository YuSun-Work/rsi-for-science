<!-- Generated from data/catalog.json by scripts/build_catalog.py. -->

# Physics

[All fields](../atlas-index.md) · [Evidence by claim](../../docs/evidence-map.md) · [Survey §10, p. 50](../../paper/survey.pdf#page=50) · [中文](../zh/fields/physics.md)

**Which measurement separates explanations that fit earlier data?** SINDy searches a supplied library of terms for a dynamical equation. A trajectory from a fresh initial condition tests how far the fitted equation travels.

| Browse by question | Studies |
| --- | ---: |
| [Which data distinguish competing equations?](#topic-equations) | 4 |
| [What transfers from one physical instance to another?](#topic-operators) | 6 |
| [What establishes the value of a proposed experiment?](#topic-quantum) | 2 |

[Read 7 study comparisons](#paired-readings)

![Two spring models agree at small displacement but differ under stronger excitation.](../../assets/fields/physics.png)

<a name="topic-equations"></a>

## Which data distinguish competing equations?

<a name="study-ai-newton"></a>

### AI-Newton

2026 · [AI-Newton: A concept-driven physical law discovery system without prior physical knowledge](https://doi.org/10.1103/dvvc-4rsr) · [中文](../zh/fields/physics.md#study-ai-newton)

Across 46 simulated mechanics experiments, the system formed reusable concepts and extended candidate relations to additional settings. It recovered known laws including Newton’s second law and energy conservation.

- **What carries forward.** A theory base keeps concepts and relations available to subsequent searches.
- **Evidence boundary.** The demonstration uses controlled classical-mechanics simulations. It tests reuse across experiments and leaves improvement of the search procedure untested.

Compare with [SINDy](#compare-sindy-ai-newton)

<a name="study-ai-feynman"></a>

### AI Feynman

2020 · [AI Feynman: A physics-inspired method for symbolic regression](https://doi.org/10.1126/sciadv.aay2631) · [中文](../zh/fields/physics.md#study-ai-feynman)

Uses physics-inspired structural assumptions for symbolic regression and recovery of analytic relations from data.

- **What carries forward.** Recovered symbolic expressions.
- **Evidence boundary.** Recovery depends on structural and search assumptions; finding an expression is not equivalent to validating a new physical law.

Compare with [SINDy](#compare-sindy-ai-feynman)

<a name="study-ai-physicist"></a>

### AI Physicist

2019 · [Toward an artificial intelligence physicist for unsupervised learning](https://doi.org/10.1103/PhysRevE.100.033311) · [中文](../zh/fields/physics.md#study-ai-physicist)

Stores, unifies, and reuses theories in a theory hub across toy environments.

- **What carries forward.** A theory hub that supports retrieval and reuse.
- **Evidence boundary.** Experiments are restricted to toy environments; reusable theoretical representations do not establish real-world empirical adequacy.

Compare with [Voyager](#compare-ai-physicist-voyager) · Related fields · [Scientific agents](agents.md)

<a name="study-sindy"></a>

### SINDy

2016 · [Discovering governing equations from data by sparse identification of nonlinear dynamical systems](https://doi.org/10.1073/pnas.1517384113) · [中文](../zh/fields/physics.md#study-sindy)

Recovers governing equations of nonlinear dynamical systems through sparse identification in a specified function space.

- **What carries forward.** Sparse equations and selected model structures.
- **Evidence boundary.** Recovery is conditional on the candidate function space; it does not alone establish a new law, causal effect, or revised search assumptions.

Compare with [AI Feynman](#compare-sindy-ai-feynman), [AI-Newton](#compare-sindy-ai-newton)

<a name="topic-operators"></a>

## What transfers from one physical instance to another?

<a name="study-pdebench"></a>

### PDEBench

2022 · [PDEBench: An Extensive Benchmark for Scientific Machine Learning](https://papers.nips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html) · [中文](../zh/fields/physics.md#study-pdebench)

Provides PDE datasets, generation code, baselines and metrics for reproducible comparisons across equations, parameters, and forward or inverse scientific-learning tasks.

- **What carries forward.** Reusable datasets, problem configurations, baselines and evaluation protocols.
- **Evidence boundary.** A standardized benchmark covers prescribed equations and distributions; rankings cannot replace real-system validation or establish discovery or recursive self-improvement.

<a name="study-deeponet"></a>

### DeepONet

2021 · [Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators](https://www.nature.com/articles/s42256-021-00302-5) · [中文](../zh/fields/physics.md#study-deeponet)

Combines a branch network for sampled input functions with a trunk network for query locations, learning nonlinear operators across different input functions.

- **What carries forward.** Branch–trunk networks, a learned operator representation and solution-query capability.
- **Evidence boundary.** Universal approximation does not guarantee finite-data errors or out-of-distribution reliability; operator reuse is not autonomous knowledge updating or recursive self-improvement.

Compare with [Fourier Neural Operator](#compare-deeponet-fno) · Related fields · [Earth and climate](earth.md)

<a name="study-fno"></a>

### Fourier Neural Operator

2020 · [Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895) · [中文](../zh/fields/physics.md#study-fno)

Parameterizes integral kernels in Fourier space to learn mappings from input functions to PDE solutions, evaluating resolution transfer on Burgers, Darcy and Navier–Stokes tasks.

- **What carries forward.** A neural operator reusable across multiple instances within learned equation families.
- **Evidence boundary.** Resolution transfer does not imply generalization across physical mechanisms; boundaries, parameter shifts and long rollouts require separate validation, without implying recursive self-improvement.

Compare with [PINNs](#compare-pinn-fno), [DeepONet](#compare-deeponet-fno), [FourCastNet](#compare-fno-fourcastnet) · Related fields · [Earth and climate](earth.md)

<a name="study-gns"></a>

### Graph Network Simulator

2020 · [Learning to Simulate Complex Physics with Graph Networks](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html) · [中文](../zh/fields/physics.md#study-gns)

Models particle systems as graphs and learns dynamics for fluids, rigid bodies and deformable objects, using training noise to improve rollout behavior.

- **What carries forward.** A graph-based simulator with weights transferable to some new initial conditions.
- **Evidence boundary.** Tests on more particles or new initial states do not establish new-physics generalization; long-horizon stability and conservation remain concerns, without an autonomous improvement loop.

<a name="study-pinn"></a>

### PINNs

2019 · [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045) · [中文](../zh/fields/physics.md#study-pinn)

Combines known PDE residuals, boundary conditions and observations in the training loss to solve forward problems and infer parameters in inverse problems.

- **What carries forward.** A physics-constrained approximation to the solution function or inferred parameters.
- **Evidence boundary.** Including equations in a loss does not guarantee convergence, conservation or multiscale accuracy; solving known laws is not discovering new laws or recursive self-improvement.

Compare with [Fourier Neural Operator](#compare-pinn-fno) · Related fields · [Earth and climate](earth.md)

<a name="study-deep-potential"></a>

### Deep Potential MD

2018 · [Deep Potential Molecular Dynamics: A Scalable Model with the Accuracy of Quantum Mechanics](https://doi.org/10.1103/PhysRevLett.120.143001) · [中文](../zh/fields/physics.md#study-deep-potential)

Approximates first-principles potential energies with symmetry-preserving local neural networks, connecting quantum reference calculations to more scalable atomistic dynamics.

- **What carries forward.** A local potential fitted to energies and forces, enabling molecular-dynamics simulations.
- **Evidence boundary.** Quantum-level accuracy is relative to reference methods and tested systems; it does not establish arbitrary quantum effects, phase-space coverage or automatic self-improvement.

Related fields · [Materials](materials.md), [Chemistry](chemistry.md)

<a name="topic-quantum"></a>

## What establishes the value of a proposed experiment?

<a name="study-pytheus"></a>

### PyTheus

2023 · [Digital Discovery of 100 diverse Quantum Experiments with PyTheus](https://doi.org/10.22331/q-2023-12-12-1204) · [中文](../zh/fields/physics.md#study-pytheus)

Produces quantum-optics experimental designs through graph-based representations and search.

- **What carries forward.** Graph-based experimental designs.
- **Evidence boundary.** Digital design results must be evaluated separately from physical laboratory realization.

Compare with [MELVIN](#compare-melvin-pytheus)

<a name="study-melvin"></a>

### MELVIN

2016 · [Automated Search for new Quantum Experiments](https://doi.org/10.1103/PhysRevLett.116.090405) · [中文](../zh/fields/physics.md#study-melvin)

Retains solutions to simpler quantum experiments to accelerate searches for more complex experimental designs.

- **What carries forward.** Reusable quantum-experiment solutions and design components.
- **Evidence boundary.** Experience is reused within a restricted design space; computational design and physical realization provide different evidence.

Compare with [PyTheus](#compare-melvin-pytheus)

## Paired readings

<a name="compare-melvin-pytheus"></a>

### Quantum experiment design

[MELVIN](#study-melvin) · [PyTheus](#study-pytheus)

Compare the physical assumptions, search spaces and verification of the quantum experiments proposed by the two systems.

<a name="compare-sindy-ai-feynman"></a>

### Equations and structural assumptions

[SINDy](#study-sindy) · [AI Feynman](#study-ai-feynman)

Both recover equations from observations. The set of candidate terms in SINDy and the structural assumptions in AI Feynman constrain which laws each can recover.

<a name="compare-ai-physicist-voyager"></a>

### Reusable knowledge and skills

[AI Physicist](#study-ai-physicist) · [Voyager](agents.md#study-voyager)

A physics theory library and an executable skill library preserve information for later tasks. Each needs a different test of whether the retrieved artifact helps.

<a name="compare-pinn-fno"></a>

### Constrained solutions and learned operators

[PINNs](#study-pinn) · [Fourier Neural Operator](#study-fno)

A physics-informed network can fit one solution under residual constraints. A neural operator is trained across a family of instances. Their held-out tests target different claims.

<a name="compare-deeponet-fno"></a>

### Operator architectures

[DeepONet](#study-deeponet) · [Fourier Neural Operator](#study-fno)

Branch–trunk representations and Fourier kernels offer two ways to learn maps between functions. Compare both on the declared input family.

<a name="compare-fno-fourcastnet"></a>

### Operators and weather fields

[Fourier Neural Operator](#study-fno) · [FourCastNet](earth.md#study-fourcastnet)

Follow a learned operator from abstract function fields to a weather forecasting task with specified variables, lead times and verification targets.

<a name="compare-sindy-ai-newton"></a>

### Reusing dynamical relations

[SINDy](#study-sindy) · [AI-Newton](#study-ai-newton)

SINDy identifies dynamics from supplied terms. AI-Newton also carries concepts from one simulated experiment into another.

[Return to the full catalog](../atlas-index.md)
