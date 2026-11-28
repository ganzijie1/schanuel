"""Non-rigorous Liouville FEM screening for the full quadratic-pullback domain.

This solves Delta(u)=exp(2u) on a truncated punctured plane, so exp(u)|dz|
has curvature -1.  Cusp asymptotics provide Dirichlet data on small circles
and on a large outer circle.  The result is useful for candidate rejection,
but the truncation error is not certified.
"""

from __future__ import annotations

import argparse
import cmath
import math

import numpy as np
from meshpy import triangle
from scipy.sparse.linalg import spsolve
from skfem import Basis, BilinearForm, ElementTriP1, LinearForm, MeshTri, asm
from skfem.helpers import dot, grad


@BilinearForm
def laplace(u, v, _):
    return dot(grad(u), grad(v))


@LinearForm
def exponential(v, w):
    return np.exp(2 * w.u) * v


@BilinearForm
def exponential_jacobian(u, v, w):
    return 2 * np.exp(2 * w.u0) * u * v


def quadratic_roots(k: int, c: int) -> list[complex]:
    discriminant = cmath.sqrt(c * c - 4 * k)
    return [(-c + discriminant) / (2 * k), (-c - discriminant) / (2 * k)]


def singularities(c: int) -> list[complex]:
    result: list[complex] = []
    for k in (1, 2, 3):
        for root in quadratic_roots(k, c):
            if all(abs(root - previous) > 1e-10 for previous in result):
                result.append(root)
    return result


def add_loop(
    points: list[tuple[float, float]],
    facets: list[tuple[int, int]],
    center: complex,
    radius: float,
    count: int,
    reverse: bool = False,
) -> None:
    start = len(points)
    angles = np.linspace(0, 2 * np.pi, count, endpoint=False)
    if reverse:
        angles = angles[::-1]
    points.extend(
        (center.real + radius * np.cos(t), center.imag + radius * np.sin(t))
        for t in angles
    )
    facets.extend((start + j, start + (j + 1) % count) for j in range(count))


def estimate_radius(c: int, epsilon: float, outer: float, max_area: float) -> tuple[float, int]:
    punctures = singularities(c)
    outer = max(outer, 2.2 * max(abs(point) for point in punctures))
    points: list[tuple[float, float]] = []
    facets: list[tuple[int, int]] = []
    holes: list[tuple[float, float]] = []
    add_loop(points, facets, 0j, outer, 96)
    for point in punctures:
        add_loop(points, facets, point, epsilon, 24, reverse=True)
        holes.append((point.real, point.imag))

    info = triangle.MeshInfo()
    info.set_points(points)
    info.set_facets(facets)
    info.set_holes(holes)
    raw = triangle.build(info, max_volume=max_area, min_angle=24)
    mesh = MeshTri(np.asarray(raw.points).T, np.asarray(raw.elements).T)
    basis = Basis(mesh, ElementTriP1())

    boundary = mesh.boundary_nodes()
    coordinates = mesh.p[:, boundary]
    values = np.zeros(basis.N)
    finite_cusp = -math.log(epsilon) - math.log(math.log(1 / epsilon))
    infinity_cusp = -math.log(outer) - math.log(math.log(outer))
    values[boundary] = [
        infinity_cusp
        if abs(math.hypot(x, y) - outer) < 1.5 * epsilon
        else finite_cusp
        for x, y in coordinates.T
    ]

    stiffness = asm(laplace, basis)
    free = np.setdiff1d(np.arange(basis.N), boundary)
    values[free] = spsolve(
        stiffness[free][:, free],
        -stiffness[free][:, boundary] @ values[boundary],
    )

    for _ in range(15):
        residual = stiffness @ values + asm(
            exponential, basis, u=basis.interpolate(values)
        )
        jacobian = stiffness + asm(
            exponential_jacobian, basis, u0=basis.interpolate(values)
        )
        correction = np.zeros_like(values)
        correction[free] = spsolve(
            jacobian[free][:, free], -residual[free]
        )
        values += correction
        if np.linalg.norm(residual[free]) < 1e-9:
            break

    probe = basis.probes(np.array([[0.0], [0.0]]))
    u_zero = float((probe @ values)[0])
    # Curvature -1 disk density is 2, so the covering derivative is 2/rho(0).
    return 2 / math.exp(u_zero), mesh.nvertices


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--c", type=int, nargs="+", default=[-3])
    parser.add_argument("--epsilon", type=float, default=0.03)
    parser.add_argument("--outer", type=float, default=8.0)
    parser.add_argument("--max-area", type=float, default=0.008)
    args = parser.parse_args()
    tau = 37 / 64
    for c in args.c:
        radius, vertices = estimate_radius(c, args.epsilon, args.outer, args.max_area)
        print(
            f"c={c:3d} punctures={len(singularities(c))} vertices={vertices} "
            f"R~{radius:.12f} log(R)-tau~{math.log(radius)-tau:.12f}"
        )


if __name__ == "__main__":
    main()
