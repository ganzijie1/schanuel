"""Non-rigorous full-domain FEM screen for structured degree-d pullbacks.

Optionally add the singularities of H(T(z)), where T(z)=A*z/(1+B*z).
The output is candidate-selection evidence, not a certified hyperbolic radius.
"""

from __future__ import annotations

import argparse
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


def original_punctures(
    degree: int, quadratic_p: int | None = None, quadratic_sign: int = 1
) -> list[complex]:
    if quadratic_p is None:
        a = np.convolve(
            [math.comb(degree - 1, k) for k in range(degree)], [1, 3]
        ).astype(float)
    else:
        if degree != 5 or quadratic_sign not in (-1, 1):
            raise ValueError("the quadratic family requires degree 5 and sign +/-1")
        quadratic = np.array([1, quadratic_p, quadratic_sign], dtype=float)
        a = np.convolve(np.convolve(quadratic, quadratic), [1, 3])
    q = a.copy()
    q[degree] -= 2
    first = a.copy()
    first[degree] -= 1
    result: list[complex] = []
    for coefficients in (q, first):
        for root in np.roots(coefficients[::-1]):
            if all(abs(root - previous) > 2e-5 for previous in result):
                result.append(complex(root))
    if quadratic_p is None:
        roots_a = (-1 + 0j, -1 / 3 + 0j)
    else:
        roots_a = [complex(root) for root in np.roots(quadratic[::-1])]
        roots_a.append(-1 / 3 + 0j)
    for root in roots_a:
        if all(abs(root - previous) > 2e-5 for previous in result):
            result.append(complex(root))
    return result


def coordinate_pullback(
    points: list[complex], coordinate_a: int | None, coordinate_b: int
) -> list[complex]:
    """Pull punctures back by T(z)=a*z/(1+b*z).

    If a-b*s=0, the old puncture s is moved to infinity.  The pole of T is
    not marked because the structured logarithms are regular at old infinity.
    """
    if coordinate_a is None:
        return points
    result: list[complex] = []
    for point in points:
        denominator = coordinate_a - coordinate_b * point
        if abs(denominator) < 1e-9:
            continue
        preimage = point / denominator
        if all(abs(preimage - previous) > 2e-5 for previous in result):
            result.append(preimage)
    return result


def punctures(
    degree: int,
    mobius_a: int | None,
    mobius_b: int,
    coordinate_a: int | None = None,
    coordinate_b: int = 0,
    quadratic_p: int | None = None,
    quadratic_sign: int = 1,
) -> list[complex]:
    original = original_punctures(degree, quadratic_p, quadratic_sign)
    original = coordinate_pullback(original, coordinate_a, coordinate_b)
    if mobius_a is None:
        return original
    result = original.copy()
    for point in original:
        denominator = mobius_a - mobius_b * point
        # A zero denominator maps to infinity, where H is regular.
        if abs(denominator) < 1e-9:
            continue
        preimage = point / denominator
        if all(abs(preimage - previous) > 2e-4 for previous in result):
            result.append(preimage)
    return result


def add_loop(points, facets, center, radius, count, reverse=False):
    start = len(points)
    angles = np.linspace(0, 2 * np.pi, count, endpoint=False)
    if reverse:
        angles = angles[::-1]
    points.extend(
        (center.real + radius * np.cos(t), center.imag + radius * np.sin(t))
        for t in angles
    )
    facets.extend((start + j, start + (j + 1) % count) for j in range(count))


def estimate_marked(marked: list[complex], args) -> tuple[float, int, int, float]:
    """Estimate the radius for an explicitly supplied finite puncture set."""
    outer = max(args.outer, 2.2 * max(abs(point) for point in marked))
    points, facets, holes = [], [], []
    add_loop(points, facets, 0j, outer, 128)
    for point in marked:
        add_loop(points, facets, point, args.epsilon, 20, reverse=True)
        holes.append((point.real, point.imag))

    info = triangle.MeshInfo()
    info.set_points(points)
    info.set_facets(facets)
    info.set_holes(holes)

    def refine(vertices, area):
        center_x = sum(vertex.x for vertex in vertices) / 3
        center_y = sum(vertex.y for vertex in vertices) / 3
        radius = math.hypot(center_x, center_y)
        distance = min(
            [
                math.hypot(center_x - point.real, center_y - point.imag)
                for point in marked
            ]
            + [radius]
        )
        allowed = args.base_area * (1 + min(radius, 10)) ** 1.5
        if distance < 0.3:
            allowed = min(allowed, args.base_area)
        return area > allowed

    raw = triangle.build(info, refinement_func=refine, min_angle=20)
    mesh = MeshTri(np.asarray(raw.points).T, np.asarray(raw.elements).T)
    basis = Basis(mesh, ElementTriP1())
    boundary = mesh.boundary_nodes()
    coordinates = mesh.p[:, boundary]
    values = np.zeros(basis.N)
    finite_cusp = -math.log(args.epsilon) - math.log(math.log(1 / args.epsilon))
    infinity_cusp = -math.log(outer) - math.log(math.log(outer))
    values[boundary] = [
        infinity_cusp
        if abs(math.hypot(x, y) - outer) < 2 * args.epsilon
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

    u_zero = float((basis.probes(np.array([[0.0], [0.0]])) @ values)[0])
    return 2 / math.exp(u_zero), len(marked), mesh.nvertices, outer


def estimate(args) -> tuple[float, int, int, float]:
    marked = punctures(
        args.degree,
        args.mobius_a,
        args.mobius_b,
        args.coordinate_a,
        args.coordinate_b,
        args.quadratic_p,
        args.quadratic_sign,
    )
    return estimate_marked(marked, args)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=5)
    parser.add_argument("--mobius-a", type=int)
    parser.add_argument("--mobius-b", type=int, default=0)
    parser.add_argument("--coordinate-a", type=int)
    parser.add_argument("--coordinate-b", type=int, default=0)
    parser.add_argument("--epsilon", type=float, default=0.035)
    parser.add_argument("--outer", type=float, default=20.0)
    parser.add_argument("--base-area", type=float, default=0.006)
    parser.add_argument("--quadratic-p", type=int)
    parser.add_argument("--quadratic-sign", type=int, choices=(-1, 1), default=1)
    args = parser.parse_args()
    radius, count, vertices, outer = estimate(args)
    tau = (
        37 / (32 * args.degree)
        if args.mobius_a is None
        else 32 / (25 * args.degree)
    )
    print(
        f"degree={args.degree} punctures={count} vertices={vertices} outer={outer:.6g} "
        f"R~{radius:.12f} log(R)-tau~{math.log(radius)-tau:.12f}"
    )


if __name__ == "__main__":
    main()
