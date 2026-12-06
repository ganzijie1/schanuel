"""Numerically uniformize a four-punctured sphere by Heun monodromy.

The normalized surface is P^1 minus {0, 1, lam, infinity}.  We solve

    y'' + (P'/P)y' + (t-rho)/P y = 0,
    P=t(t-1)(t-lam),

and find rho for which the monodromy preserves a Hermitian form of
signature (1, 1).  Continuation from a symmetric surface selects the
uniformizing accessory parameter among the real-monodromy values.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize


HERM_BASIS = (
    np.array([[1, 0], [0, 0]], dtype=complex),
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, 1j], [-1j, 0]], dtype=complex),
    np.array([[0, 0], [0, 1]], dtype=complex),
)


@dataclass
class UniformizationResult:
    lam: complex
    rho: complex
    residual: float
    singular_values: np.ndarray
    hermitian_form: np.ndarray
    radius_t: float


def system_matrix(t: complex, lam: complex, rho: complex) -> np.ndarray:
    p = t * (t - 1) * (t - lam)
    pp = 3 * t * t - 2 * (1 + lam) * t + lam
    return np.array([[0, 1], [-(t - rho) / p, -pp / p]], dtype=complex)


def integrate_segment(
    fundamental: np.ndarray,
    path,
    path_derivative,
    lam: complex,
    rho: complex,
    rtol: float,
    atol: float,
) -> np.ndarray:
    def rhs(s, flat):
        matrix = flat.reshape(2, 2)
        t = path(s)
        return (path_derivative(s) * system_matrix(t, lam, rho) @ matrix).reshape(4)

    answer = solve_ivp(
        rhs,
        (0.0, 1.0),
        fundamental.reshape(4),
        method="DOP853",
        rtol=rtol,
        atol=atol,
    )
    if not answer.success:
        raise RuntimeError(answer.message)
    return answer.y[:, -1].reshape(2, 2)


def monodromy_about(
    puncture: complex,
    base: complex,
    loop_radius: float,
    lam: complex,
    rho: complex,
    rtol: float,
    atol: float,
) -> np.ndarray:
    direction = (base - puncture) / abs(base - puncture)
    start = puncture + loop_radius * direction
    matrix = np.eye(2, dtype=complex)

    matrix = integrate_segment(
        matrix,
        lambda s: base + s * (start - base),
        lambda s: start - base,
        lam,
        rho,
        rtol,
        atol,
    )
    matrix = integrate_segment(
        matrix,
        lambda s: puncture + loop_radius * direction * np.exp(2j * np.pi * s),
        lambda s: 2j
        * np.pi
        * loop_radius
        * direction
        * np.exp(2j * np.pi * s),
        lam,
        rho,
        rtol,
        atol,
    )
    matrix = integrate_segment(
        matrix,
        lambda s: start + s * (base - start),
        lambda s: base - start,
        lam,
        rho,
        rtol,
        atol,
    )
    return matrix


def monodromies(
    lam: complex,
    rho: complex,
    radius_fraction: float,
    rtol: float,
    atol: float,
) -> tuple[complex, list[np.ndarray]]:
    base = (1 + lam) / 2
    punctures = (0j, 1 + 0j, lam)
    minimum_separation = min(abs(a - b) for i, a in enumerate(punctures) for b in punctures[i + 1 :])
    loop_radius = radius_fraction * minimum_separation
    matrices = [
        monodromy_about(p, base, loop_radius, lam, rho, rtol, atol)
        for p in punctures
    ]
    return base, matrices


def hermitian_invariance_matrix(matrices: list[np.ndarray]) -> np.ndarray:
    rows = []
    for continuation in matrices:
        # The row of solution values transforms on the right by continuation.
        # Hence the column vector of solutions transforms by continuation^T.
        action = continuation.T
        columns = []
        for form in HERM_BASIS:
            difference = action.conj().T @ form @ action - form
            columns.append(
                np.array(
                    [
                        difference[0, 0].real,
                        difference[1, 1].real,
                        difference[0, 1].real,
                        difference[0, 1].imag,
                    ]
                )
            )
        rows.append(np.column_stack(columns))
    return np.vstack(rows)


def invariant_form_data(
    lam: complex,
    rho: complex,
    radius_fraction: float,
    rtol: float,
    atol: float,
):
    base, matrices = monodromies(lam, rho, radius_fraction, rtol, atol)
    linear_map = hermitian_invariance_matrix(matrices)
    _, singular_values, vh = np.linalg.svd(linear_map)
    coefficients = vh[-1]
    form = sum(c * basis for c, basis in zip(coefficients, HERM_BASIS))
    residual = singular_values[-1] / singular_values[0]
    return base, matrices, singular_values, form, residual


def solve_accessory(
    lam: complex,
    initial_rho: complex,
    radius_fraction: float = 0.14,
    rtol: float = 2e-10,
    atol: float = 2e-12,
) -> UniformizationResult:
    cache = {}
    trust_radius = 0.18

    def objective(pair):
        displacement = np.linalg.norm(
            pair - np.array([initial_rho.real, initial_rho.imag])
        )
        if displacement > trust_radius:
            return 20 + displacement
        key = tuple(float(x) for x in pair)
        if key not in cache:
            rho = pair[0] + 1j * pair[1]
            data = invariant_form_data(lam, rho, radius_fraction, rtol, atol)
            cache[key] = data
        singular_value = cache[key][2][-1]
        return np.log10(max(singular_value, 1e-14))

    optimum = minimize(
        objective,
        np.array([initial_rho.real, initial_rho.imag]),
        method="Nelder-Mead",
        options={"xatol": 2e-10, "fatol": 2e-8, "maxiter": 500},
    )
    rho = optimum.x[0] + 1j * optimum.x[1]
    base, _, singular_values, form, residual = invariant_form_data(
        lam, rho, radius_fraction, rtol, atol
    )
    determinant = np.linalg.det(form).real
    if determinant >= 0:
        raise RuntimeError(
            f"Invariant form is not of signature (1,1): det={determinant:.6e}"
        )

    # At the base point the normalized fundamental matrix is the identity,
    # so the solution-value vector is (1,0) and its Wronskian is one.
    value_vector = np.array([1, 0], dtype=complex)
    quadratic_value = (value_vector.conj() @ form @ value_vector).real
    radius_t = abs(quadratic_value) / np.sqrt(-determinant)
    return UniformizationResult(
        lam=lam,
        rho=rho,
        residual=residual,
        singular_values=singular_values,
        hermitian_form=form,
        radius_t=radius_t,
    )


def continuation_solve(steps: int, radius_fraction: float) -> list[UniformizationResult]:
    lam_start = (1 - 1j * np.sqrt(3)) / 2
    # Complex conjugation sends both lambda and rho to their conjugates.
    rho = (3 - 1j * np.sqrt(3)) / 6
    lam_target = 1 / 3 - 2j * np.sqrt(2) / 3
    results = []
    for index in range(steps + 1):
        weight = index / steps
        lam = (1 - weight) * lam_start + weight * lam_target
        if index == 0:
            _, _, singular_values, form, residual = invariant_form_data(
                lam, rho, radius_fraction, 2e-10, 2e-12
            )
            determinant = np.linalg.det(form).real
            radius_t = abs(form[0, 0].real) / np.sqrt(-determinant)
            result = UniformizationResult(
                lam, rho, residual, singular_values, form, radius_t
            )
        else:
            result = solve_accessory(lam, rho, radius_fraction=radius_fraction)
        results.append(result)
        rho = result.rho
        print(
            f"step={index:02d} lam={lam.real:+.12f}{lam.imag:+.12f}j "
            f"rho={rho.real:+.12f}{rho.imag:+.12f}j "
            f"residual={result.residual:.3e} R_t={result.radius_t:.12f}"
        )
    return results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=8)
    parser.add_argument("--radius-fraction", type=float, default=0.14)
    args = parser.parse_args()
    results = continuation_solve(args.steps, args.radius_fraction)
    target = results[-1]
    radius_z = np.sqrt(3 / 2) * target.radius_t
    print(f"target R_z={radius_z:.12f}")
    print(f"target log(R_z)={np.log(radius_z):.12f}")
    print("target invariant Hermitian form:")
    print(target.hermitian_form)


if __name__ == "__main__":
    main()
