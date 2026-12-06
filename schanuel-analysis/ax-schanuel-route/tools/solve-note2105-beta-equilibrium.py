#!/usr/bin/env python3
"""Solve the constrained continuum equilibrium of the exact beta minor.

The density is with respect to v=m/n, hence distinct integer features impose
0 <= rho <= 1.  The logarithmic cell self-energy is integrated exactly.
"""

from __future__ import annotations

import argparse
import numpy as np
from scipy.optimize import minimize


def f(t):
    t = np.asarray(t)
    out = np.zeros_like(t, dtype=float)
    positive = t > 0
    out[positive] = t[positive] * np.log(t[positive]) - t[positive]
    return out


def solve(cells: int, lam: float, beta: float, gamma: float):
    width = lam / cells
    v = (np.arange(cells) + 0.5) * width
    q = f(v + beta) - f(v + beta + gamma + 1.0)
    distances = np.abs(v[:, None] - v[None, :])
    kernel = width * width * np.log(np.maximum(distances, width))
    np.fill_diagonal(kernel, width * width * (np.log(width) - 1.5))

    def objective(rho):
        return -(0.5 * rho @ kernel @ rho + width * q @ rho)

    def gradient(rho):
        return -(kernel @ rho + width * q)

    initial = np.full(cells, 1.0 / lam)
    result = minimize(
        objective,
        initial,
        jac=gradient,
        method="SLSQP",
        bounds=[(0.0, 1.0)] * cells,
        constraints={"type": "eq", "fun": lambda rho: width * rho.sum() - 1.0,
                     "jac": lambda rho: np.full(cells, width)},
        options={"ftol": 1e-12, "maxiter": 2000, "disp": False},
    )
    if not result.success:
        raise RuntimeError(result.message)
    rho = result.x
    potential = kernel @ rho / width + q
    return v, rho, potential, result


def intervals(v, mask):
    if not np.any(mask):
        return []
    output = []
    indices = np.flatnonzero(mask)
    start = previous = indices[0]
    for index in indices[1:]:
        if index != previous + 1:
            output.append((float(v[start]), float(v[previous])))
            start = index
        previous = index
    output.append((float(v[start]), float(v[previous])))
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cells", type=int, default=240)
    parser.add_argument("--lambda-ratio", type=float, default=59 / 48)
    parser.add_argument("--beta", type=float, default=7 / 48)
    parser.add_argument("--gamma", type=float, default=4 / 48)
    args = parser.parse_args()
    v, rho, potential, result = solve(
        args.cells, args.lambda_ratio, args.beta, args.gamma
    )
    free = (rho > 1e-5) & (rho < 1 - 1e-5)
    saturated = rho >= 1 - 1e-5
    void = rho <= 1e-5
    print({"success": result.success, "cells": args.cells,
           "mass": float((args.lambda_ratio / args.cells) * rho.sum()),
           "objective_without_constant": float(-result.fun),
           "rho_min": float(rho.min()), "rho_max": float(rho.max())})
    print({"saturated": intervals(v, saturated),
           "free": intervals(v, free), "void": intervals(v, void)})
    if np.any(free):
        free_potential = potential[free]
        print({"free_potential_min": float(free_potential.min()),
               "free_potential_max": float(free_potential.max()),
               "free_potential_spread": float(np.ptp(free_potential))})
    for index in np.linspace(0, args.cells - 1, 13, dtype=int):
        print(float(v[index]), float(rho[index]), float(potential[index]))


if __name__ == "__main__":
    main()
