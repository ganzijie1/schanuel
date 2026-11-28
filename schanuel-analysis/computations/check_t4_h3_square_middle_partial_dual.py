"""Exact finite audit of the middle-partial dual polynomial for the full square."""

from __future__ import annotations

from math import comb, factorial, lgamma, log
from pathlib import Path

from check_t4_h3_corner_explicit_multiplicity import selected_sites


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-SQUARE-MIDDLE-PARTIAL-DUAL-AUDIT.md"
S_VALUES = (8, 9, 12, 13, 16, 17, 24, 25, 32, 33, 48, 49, 64, 65)


def multiplicities(s: int) -> tuple[list[int], int]:
    """Discretize the edge-one/middle-3/8 density with a middle partial site."""
    chosen = selected_sites(s)
    roots = [0] * s
    for node in chosen:
        roots[node] = s

    middle = [node for node in range(1, s - 1) if 10 * node > s - 1 and 10 * node < 9 * (s - 1)]
    if s % 2 == 0:
        partial = min((node for node in middle if roots[node] == s), key=lambda node: abs(2 * node - (s - 1)))
        roots[partial] = s - 1
    else:
        partial = min((node for node in middle if roots[node] == 0), key=lambda node: abs(2 * node - (s - 1)))
        roots[partial] = (s - 3) // 2

    assert sum(roots) == s * s // 2 - 1
    assert 0 < roots[partial] < s
    return roots, partial


def truncated_product(left: list[int], right: list[int], cutoff: int) -> list[int]:
    product = [0] * min(cutoff + 1, len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right[: cutoff + 1 - i]):
            product[i + j] += a * b
    return product


def local_cofactor_coefficients(roots: list[int], node: int, cutoff: int) -> list[int]:
    """Coefficients of Q(node+t), where P(x)=(x-node)^n Q(x)."""
    coefficients = [1]
    for other, multiplicity in enumerate(roots):
        if other == node or not multiplicity:
            continue
        distance = node - other
        factor = [
            comb(multiplicity, degree) * distance ** (multiplicity - degree)
            for degree in range(min(multiplicity, cutoff) + 1)
        ]
        coefficients = truncated_product(coefficients, factor, cutoff)
    return coefficients


def exact_record(s: int) -> tuple[int, int, int, float, float, int]:
    roots, partial = multiplicities(s)
    endpoint = 1
    for node, multiplicity in enumerate(roots):
        endpoint *= (s - node) ** multiplicity

    max_jet = 0
    jet_sum = 0
    active_nodes = []
    for node, multiplicity in enumerate(roots):
        if multiplicity == s:
            continue
        active_nodes.append(node)
        cutoff = s - 1 - multiplicity
        local = local_cofactor_coefficients(roots, node, cutoff)
        assert len(local) == cutoff + 1
        for offset, coefficient in enumerate(local):
            derivative = multiplicity + offset
            jet = abs(factorial(derivative) * coefficient)
            max_jet = max(max_jet, jet)
            jet_sum += jet

    assert active_nodes
    assert min(active_nodes) > (s - 1) / 10
    assert max(active_nodes) < 9 * (s - 1) / 10
    assert max_jet > 0 and jet_sum >= max_jet
    max_exponent = (log(endpoint) - log(max_jet)) / (s * s)
    sum_exponent = (log(endpoint) - log(jet_sum)) / (s * s)
    return partial, min(active_nodes), max(active_nodes), max_exponent, sum_exponent, len(active_nodes)


def derivative_envelope_rate(s: int) -> float:
    """Uniform lower rate from |e_u| <= (sum n_i/|j-i|)^u/u!."""
    roots, _partial = multiplicities(s)
    endpoint_log = sum(
        multiplicity * log(s - node)
        for node, multiplicity in enumerate(roots)
        if multiplicity
    )
    leading_gaps = []
    reciprocal_sums = []
    for node, multiplicity in enumerate(roots):
        if multiplicity == s:
            continue
        cofactor_log = sum(
            other_multiplicity * log(abs(node - other))
            for other, other_multiplicity in enumerate(roots)
            if other != node and other_multiplicity
        )
        leading_gaps.append(endpoint_log - cofactor_log)
        reciprocal_sums.append(
            sum(
                other_multiplicity / abs(node - other)
                for other, other_multiplicity in enumerate(roots)
                if other != node and other_multiplicity
            )
        )
    # This separates the worst leading potential and worst reciprocal sum,
    # so it is weaker than the nodewise bound but uniform and transparent.
    derivative_loss = (s - 1) * log(max(reciprocal_sums))
    return (min(leading_gaps) - derivative_loss) / (s * s)


def main() -> None:
    print("s partial active_min active_max active_count log(P/maxjet)/s2 log(P/sumjet)/s2")
    records = {}
    for s in S_VALUES:
        record = exact_record(s)
        records[s] = record
        partial, active_min, active_max, max_exp, sum_exp, count = record
        print(s, partial, active_min, active_max, count, f"{max_exp:.12f}", f"{sum_exp:.12f}")

    # Finite exact computations use integers throughout; floating point is
    # used only after the exact endpoint and jet magnitudes are known.
    assert round(records[64][3], 12) == 0.002835250905
    assert round(records[65][3], 12) == 0.017143105340

    envelope = {s: derivative_envelope_rate(s) for s in (640, 641, 1280, 1281)}
    for s, rate in envelope.items():
        print(f"envelope s={s} lower_log_rate={rate:.12f}")
    assert envelope[640] > 0.1001
    assert envelope[1281] > 0.101

    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "MIDDLE_PARTIAL_DEGREE_N_MINUS_ONE:                  EXACT_VERIFIED",
        "NONZERO_SAMPLES_ONLY_IN_MIDDLE_BAND:               EXACT_VERIFIED",
        "FINITE_EXACT_MAXJET_S8_TO_S65:                      VERIFIED",
        "FINITE_ENVELOPE_RATE_ABOVE_POINT_ONE:               NUMERIC_VERIFIED",
        "ASYMPTOTIC_GROWING_DERIVATIVE_TRANSFER:             PROVED",
        "FULL_SQUARE_HEIGHT_o_s2:                            IMPOSSIBLE",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker
    print("T4_H3_SQUARE_MIDDLE_PARTIAL_DUAL_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
