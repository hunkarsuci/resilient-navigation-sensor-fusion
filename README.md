# Resilient Navigation & Sensor Fusion

**From probability and estimation theory to reproducible civilian ground-vehicle experiments.**

![Conceptual project architecture](docs/figures/architecture.svg)

[![Status: early development](https://img.shields.io/badge/status-early%20development-F59E0B)](#project-status)
[![Scope: Ground vehicle simulation](https://img.shields.io/badge/scope-Ground%20vehicle%20simulation-2563EB)](#overview)
[![Planned: Python](https://img.shields.io/badge/planned-Python-3776AB)](#planned-toolchain)
[![Planned: MATLAB](https://img.shields.io/badge/planned-MATLAB-E76F00)](#planned-toolchain)
[![License: MIT](https://img.shields.io/badge/license-MIT-2EA44F)](LICENSE)

[Overview](#overview) · [Roadmap](#development-roadmap) · [Verification](#verification--validation) · [Repository](#repository-structure) · [Getting started](#getting-started)

## Overview

This educational engineering project explores a practical question: **How can state estimates and their uncertainty be evaluated against known ground truth in reproducible civilian ground-vehicle experiments?**

The project focuses on educational state estimation using synthetic ground truth and non-proprietary observations. The goal is to understand estimation from first principles, implement methods independently and assess their accuracy, consistency and limitations.

It is part of an independent three-repository Guidance, Navigation & Control (GNC) engineering portfolio developed alongside graduate studies at the Technical University of Munich (TUM). The emphasis is on mathematical understanding, independent implementation, reproducibility and transparent reporting of limitations.

### Engineering focus

| Area | Intended learning and engineering outcome |
| --- | --- |
| Probability & statistics | Gaussian noise, covariance and measurement uncertainty |
| Motion modeling | Kinematic models, discretization and coordinate frames |
| Estimation theory | Least squares, Bayesian estimation and Kalman filter fundamentals |
| Sensor fusion | Educational multi-sensor studies using synthetic civilian observations |
| Verification | Ground-truth comparisons, error statistics and uncertainty consistency |

## Project status

> **v0.0 — Initial scaffold.** The repository structure, conceptual architecture diagram and MIT license are in place. Implementation has not yet started in the committed source files.

- [x] Establish the repository structure and conceptual workflow.
- [ ] Develop probability and uncertainty exercises.
- [ ] Establish synthetic ground-vehicle experiments.
- [ ] Implement and evaluate a baseline linear estimator.
- [ ] Study nonlinear estimation concepts.
- [ ] Document multi-sensor simulation comparisons and verification evidence.

The diagram above is a **planned engineering workflow**, not a depiction of an operational system. No executable build, passing tests, validated algorithms or measured performance results are currently available.

## Development roadmap

All implementation milestones below are planned.

| Phase | Scope | Target evidence |
| --- | --- | --- |
| 01 · Probability | Random variables, mean, variance, covariance and reproducible noise | Documented statistical experiments |
| 02 · Motion models | Position, velocity, acceleration, discretization and coordinate frames | Documented synthetic model |
| 03 · Linear estimation | Least squares, weighted least squares and linear Kalman filtering | Baseline estimator comparison |
| 04 · Nonlinear estimation | EKF fundamentals, Jacobian validation and orientation representations | Educational estimator study |
| 05 · Multi-sensor studies | Synthetic GNSS, odometry and IMU-inspired observations; UKF as a stretch topic | Simulation-based uncertainty comparisons |
| 06 · Verification | Ground-truth comparisons, error statistics and consistency checks | Test records and reproducible results |

**Minimum viable portfolio deliverable:** A reproducible linear Kalman-filter experiment with synthetic ground truth, a baseline comparison, uncertainty plots and tests.

Advanced topics depend on progress and available time; they are not prerequisites for the initial deliverable.

Future detailed milestones and engineering reflections will be maintained in [ROADMAP.md](ROADMAP.md) and [LEARNING_LOG.md](LEARNING_LOG.md), which are currently placeholders.

## Planned toolchain

| Tool / technology | Intended role |
| --- | --- |
| Python | Estimator development, numerical experiments and visualization |
| MATLAB | Independent numerical checks |
| C++ | Optional later desktop implementation |
| CSV / synthetic data | Reproducible, non-proprietary experiments |

Dependency versions, compiler versions and reproducibility instructions will be recorded when the first working implementation is added.

## Verification & validation

The planned verification approach separates estimator accuracy, internal uncertainty consistency and reproducibility. All evaluation is limited to educational synthetic ground-vehicle experiments.

| Evaluation area | Planned observations |
| --- | --- |
| Estimation accuracy | Position and velocity RMSE against synthetic ground truth |
| Uncertainty | Covariance symmetry and positive semidefiniteness |
| Consistency | Innovation statistics, NIS and NEES where assumptions and ground truth support them |
| Baseline comparison | Repeatable comparisons under documented experiment assumptions |
| Reproducibility | Recorded configuration, expected behavior, test procedure and limitations |

Future evidence will be linked to relevant requirements and test cases. Experiment records will include expected behavior, actual results and limitations. The repository does not yet contain populated requirements, verification records or performance metrics.

Planned evidence locations: [requirements/](requirements/), [tests/](tests/), [docs/validation.md](docs/validation.md) and [results/](results/).

## Repository structure

```text
resilient-navigation-sensor-fusion/
├── python/                 # Estimator development and analysis
│   ├── statistics/         # Probability and uncertainty exercises
│   └── estimation/         # Estimator implementations
├── matlab/                 # Independent numerical studies
│   └── estimation/         # Estimator checks
├── c/                      # Portable C source and headers
├── cpp/                    # Portable C++ source and headers
├── simulink/               # Optional simulation model scaffold
├── config/                 # Experiment configurations
├── data/                   # Experiment data
│   └── synthetic/          # Synthetic ground-vehicle datasets
├── examples/               # Example workflows
├── scripts/                # Supporting automation scripts
├── requirements/           # Requirements and traceability
├── tests/                  # Unit and integration tests
├── results/                # Figures and metrics
├── docs/                   # Theory, architecture and validation notes
├── .github/workflows/      # Future automated checks
├── ROADMAP.md              # Detailed development plan
├── LEARNING_LOG.md         # Engineering and learning journal
└── LICENSE
```

Directories and source, configuration, build and test files are currently scaffolding for the intended content. The architecture diagram is already available in [docs/figures/](docs/figures/).

## Getting started

The repository can be cloned for inspection:

```bash
git clone https://github.com/hunkarsuci/resilient-navigation-sensor-fusion.git
cd resilient-navigation-sensor-fusion
```

There is no runnable implementation yet. Build, dependency installation and test commands will be documented once a working baseline is committed.

## Scope & limitations

- Educational civilian ground-vehicle experiments only; not operational navigation software.
- Missing absolute observations can cause drift; bounded position error is not guaranteed.
- No proprietary thesis or team data is included.
- No claim of certification or compliance with DO-178C, ARP4754 or other certification standards.

## Related projects

The other repositories in the independent GNC engineering portfolio:

- [Civil Aircraft Flight Safety](https://github.com/hunkarsuci/civil-aircraft-flight-safety) — Flight dynamics and simulation-based verification.
- [Embedded Robust & Fault-Tolerant Control](https://github.com/hunkarsuci/embedded-robust-fault-tolerant-control) — Embedded control and laboratory software verification.

## Author & license

Maintained by [Hunkar Suci](https://github.com/hunkarsuci).

Released under the [MIT License](LICENSE).
