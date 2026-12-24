# Resilient Navigation & Sensor Fusion

**Ground-vehicle estimation · Uncertainty analysis · Reproducible experiments**

![Conceptual development workflow](docs/figures/architecture.svg)

> **Status:** Initial executable educational example. Remaining roadmap phases are planned.

## Project overview

An independent educational GNC project focused on civilian ground-vehicle state estimation, developed alongside graduate studies at the Technical University of Munich. The goal is to understand estimation from first principles, implement methods independently and assess their limitations through reproducible experiments with synthetic ground truth.

## Engineering objectives

- Understand probability, Gaussian noise, covariance and measurement uncertainty.
- Derive least-squares and Bayesian estimation methods before implementing Kalman filters.
- Study coordinate transformations, kinematic models and multi-sensor estimation.
- Compare estimates against ground truth and quantify accuracy, consistency and uncertainty.

## Development roadmap

| Phase | Planned learning and implementation |
| --- | --- |
| 01 - Probability | Random variables, mean, variance, covariance and reproducible noise |
| 02 - Motion models | Position, velocity, acceleration, discretization and coordinate frames |
| 03 - Linear estimation | Least squares, weighted least squares and linear Kalman filtering |
| 04 - Nonlinear estimation | EKF fundamentals, Jacobian validation and orientation representations |
| 05 - Multi-sensor studies | Synthetic GNSS, odometry and IMU-inspired observations; UKF as a stretch topic |
| 06 - Verification | Ground-truth comparisons, error statistics, residual analysis and consistency checks |

**Minimum viable deliverable:** A reproducible linear Kalman-filter experiment with synthetic ground truth, a baseline comparison, uncertainty plots and tests. Advanced topics depend on progress and available time.

## Intended toolchain

| Tool | Purpose |
| --- | --- |
| Python | Estimator development and visualization |
| MATLAB | Independent numerical checks |
| C++ | Later desktop implementation of selected estimators |
| CSV / synthetic data | Reproducible non-proprietary experiments |

## Repository layout

| Path | Purpose |
| --- | --- |
| `python/statistics/` | Probability and uncertainty exercises |
| `python/estimation/` | Estimator implementations |
| `matlab/estimation/` | Independent numerical checks |
| `data/synthetic/` | Synthetic ground-vehicle datasets |
| `cpp/` | Later desktop implementation |
| `docs/` | Theory, architecture, assumptions and validation notes |
| `requirements/` | System and software requirements; traceability |
| `tests/` | Unit and integration verification |
| `results/` | Reproducible figures and metrics |
| `.github/workflows/` | Future automated checks |
| `ROADMAP.md` | Detailed milestones (to be developed) |
| `LEARNING_LOG.md` | Daily learning and engineering progress |

Source files and tests are intentionally empty at this stage.

## Verification and validation plan

- Position and velocity RMSE against synthetic ground truth.
- Innovation statistics and covariance symmetry and positive semidefiniteness.
- Consistency metrics such as NIS and NEES where assumptions and ground truth support them.
- Explicit documentation of model assumptions, expected behavior, test procedure, actual results and limitations.

## Running the project

No executable workflow is available yet. Clone the scaffold:

```bash
git clone https://github.com/hunkarsuci/resilient-navigation-sensor-fusion.git
cd resilient-navigation-sensor-fusion
```

Dependency versions and execution instructions will be documented after the first implementation.

## Scope and limitations

Educational ground-vehicle experiments only, not operational navigation software. Missing absolute observations can cause drift; bounded position error is not guaranteed. No proprietary thesis or team data is included. No claim of certification or compliance with DO-178C or ARP4754 is made.

## Related projects

- [Civil Aircraft Flight Safety](https://github.com/hunkarsuci/civil-aircraft-flight-safety)
- [Embedded Robust & Fault-Tolerant Control](https://github.com/hunkarsuci/embedded-robust-fault-tolerant-control)

## License

See [LICENSE](LICENSE).

## First executable example

Educational constant-velocity synthetic ground-vehicle position filter. Position is in metres, time in seconds, and speed in m/s. Measurement noise is Gaussian with known standard deviation. The shaded band uses the filter covariance. This is a one-dimensional simulated example.

```bash
python -m pip install -r requirements.txt
python python/main.py --output position.png
python -m unittest discover -s tests/python
```
