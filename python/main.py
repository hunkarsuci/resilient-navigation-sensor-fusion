"""Reproducible 1D constant-velocity estimation for a synthetic ground vehicle."""
import argparse
from pathlib import Path
import numpy as np


def simulate(seed=42, samples=200, dt=0.1, sigma=2.0):
    rng = np.random.default_rng(seed)
    t = np.arange(samples) * dt
    truth = 3.0 * t  # m, constant velocity 3 m/s
    z = truth + rng.normal(0.0, sigma, samples)
    F = np.array([[1., dt], [0., 1.]])
    H = np.array([[1., 0.]])
    R = np.array([[sigma**2]])
    # True acceleration is zero; small assumed acceleration uncertainty.
    G = np.array([[dt**2 / 2], [dt]])
    Q = .1**2 * G @ G.T
    x = np.array([z[0], 0.])
    P = np.diag([sigma**2, 25.])
    estimate, cov = [x.copy()], [P.copy()]
    for value in z[1:]:
        x = F @ x
        P = F @ P @ F.T + Q
        K = np.linalg.solve(H @ P @ H.T + R, H @ P).T
        x += K[:, 0] * (value - (H @ x)[0])
        A = np.eye(2) - K @ H
        P = A @ P @ A.T + K @ R @ K.T
        estimate.append(x.copy())
        cov.append(P.copy())
    return t, truth, z, np.array(estimate), np.array(cov)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=Path("position.png"))
    args = parser.parse_args()
    t, truth, z, x, P = simulate(seed=args.seed)
    import matplotlib.pyplot as plt
    std = np.sqrt(P[:, 0, 0])
    plt.plot(t, truth, label="Truth")
    plt.scatter(t, z, s=6, alpha=.5, label="Position measurements")
    plt.plot(t, x[:, 0], label="Estimate")
    plt.fill_between(t, x[:, 0]-2*std, x[:, 0]+2*std, alpha=.2, label="±2 model std")
    plt.xlabel("Time (s)")
    plt.ylabel("Position (m)")
    plt.legend()
    plt.savefig(args.output)
    print("Raw RMSE (m):", np.sqrt(np.mean((z-truth)**2)))
    print("Filter RMSE (m):", np.sqrt(np.mean((x[:, 0]-truth)**2)))


if __name__ == "__main__":
    main()
