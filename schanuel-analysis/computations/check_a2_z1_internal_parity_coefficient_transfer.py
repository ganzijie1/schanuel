"""Finite F2[q]/(q^4) transfer on the closed 119-state A2 family."""

from __future__ import annotations

import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-INTERNAL-PARITY-COEFFICIENT-TRANSFER.md"
PRECISION = 4
MASK = (1 << PRECISION) - 1


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "computations" / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


closure = load("a2_transition_closure_for_parity", "check_a2_z1_all_order_transition_closure.py")
support = closure.support
four_step = support.four_step


def polynomial_multiply(left: int, right: int) -> int:
    answer = 0
    for degree in range(PRECISION):
        if (left >> degree) & 1:
            answer ^= (right << degree) & MASK
    return answer


def matrix_action(matrix, vector):
    answer = [0] * len(vector)
    for (target, source), coefficient in matrix.items():
        answer[target] ^= polynomial_multiply(coefficient, vector[source])
    return tuple(answer)


def q_shift(vector, amount: int = 1):
    return tuple((entry << amount) & MASK for entry in vector)


def valuation_histogram(vector):
    answer = Counter()
    for entry in vector:
        valuation = PRECISION if not entry else (entry & -entry).bit_length() - 1
        answer[valuation] += 1
    return tuple(answer[degree] for degree in range(PRECISION + 1))


def digest_matrix(matrix, family) -> str:
    payload = [
        [repr(family[target]), repr(family[source]), value]
        for (target, source), value in sorted(matrix.items())
    ]
    return hashlib.sha256(json.dumps(payload, separators=(",", ":")).encode("ascii")).hexdigest()


def digest_vector(vector, family) -> str:
    payload = [[repr(state), value] for state, value in zip(family, vector)]
    return hashlib.sha256(json.dumps(payload, separators=(",", ":")).encode("ascii")).hexdigest()


EXPECTED_MATRIX_DIGESTS = {
    0: "a0af38e2ea3350c7af585380f33e0bb96b9de94ab9359663700a8ed962f80ad1",
    1: "0c026d10494b069d7b974c6e2552ff85077611348a2586d2673879637d3dc42e",
    2: "ab71fe370d7d9f2e1ead4dc12b9f4ee677180756d5133e5f5149eb496a57a452",
    3: "eb43974da111d6d2f168d3f20df5cc7a5072c969ddca56deb18119027d0a5b0b",
}

EXPECTED_VECTOR_DIGESTS = {
    0: "265a5ad5fed29e69ddb66155955343d2b9520537c926589ba9b86d9a428973a0",
    1: "ed8e551e919c053a0e68f60fb2a74b07b1b3ccd6d431e7f1ff81b0e81131074f",
    2: "f07dd27ead43733be7846e9a047c4c6c208df2137e84a30881d2165d2effb6bd",
    3: "043b148b44acc0d450dc809bb1584465c6c13daf01e153114903395a1003a2b8",
}


def transfer_matrix(rho: int, phase: int, family, index, cache):
    matrix = {}
    raw_edges = 0
    gamma_histogram = Counter()
    valuation_counts = Counter()
    for target in family:
        source_order, target_optimum, sources, width = closure.bottom_sources(
            rho, target, cache[target], phase
        )
        assert width <= 18
        for source, bottom_assignment_base in sources.items():
            if source not in index:
                continue
            source_data = cache[source]
            source_optimum = source_data[4]
            if phase:
                anchor = source_data[0]
                source_optimum += (
                    4 * sum(m for m, _ in support.generalized_columns(anchor, source))
                    + 18 * anchor + closure.core.D[rho]
                )
            gamma = (
                source_optimum
                + 6 * source_order * (source_order - 1)
                + bottom_assignment_base
                - target_optimum
            )
            if gamma > 3:
                continue
            raw_edges += 1
            gamma_histogram[gamma] += 1
            shifted_source = {
                (m + 4, k)
                for m, k in support.generalized_columns(source_order, source)
            }
            bottom_columns = sorted(
                set(support.generalized_columns(source_order + 4, target))
                - shifted_source
            )
            assert len(bottom_columns) == 12
            block_base, block_series = four_step.determinant_series(
                range(source_order, source_order + 4), bottom_columns
            )
            assert block_base == bottom_assignment_base
            coefficient = (block_series << gamma) & MASK
            if coefficient:
                key = (index[target], index[source])
                assert key not in matrix
                matrix[key] = coefficient
                valuation_counts[(coefficient & -coefficient).bit_length() - 1] += 1
    return matrix, raw_edges, gamma_histogram, valuation_counts


def normalized_vector(order: int, family, cache):
    answer = []
    for state in family:
        base, series = support.determinant_series(order, state)
        assert base == cache[state][4]
        answer.append(series & MASK)
    return tuple(answer)


def next_normalized_vector(rho: int, family, cache):
    anchor = closure.core.ANCHOR[rho]
    answer = []
    for state in family:
        base, series = support.determinant_series(anchor + 4, state)
        expected = (
            cache[state][4]
            + 4 * sum(m for m, _ in support.generalized_columns(anchor, state))
            + 18 * anchor + closure.core.D[rho]
        )
        assert base == expected
        answer.append(series & MASK)
    return tuple(answer)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "birth/stable polynomial matrices                 IDENTICAL",
        "rho=0,1,3 anchor vectors                         FIXED",
        "rho=2 transfer M_2 x_2 = q x_2 mod q^4           PROVED",
        "degree<=3 nonvanishing transfer                   REFUTED AT r=26",
        "state enlargement                                NOT PERFORMED",
        "Schanuel                                         NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    family = sorted(support.finite_closure()[0], key=repr)
    assert len(family) == 119
    index = {state: position for position, state in enumerate(family)}
    expected_entries = {0: 456, 1: 459, 2: 248, 3: 1304}
    expected_raw_edges = {0: 1451, 1: 952, 2: 466, 3: 2411}
    expected_histograms = {
        0: (32, 6, 22, 13, 46),
        1: (62, 15, 7, 4, 31),
        2: (0, 2, 53, 18, 46),
        3: (0, 72, 3, 6, 38),
    }

    for rho in range(4):
        cache = {state: closure.anchor_dual(rho, state) for state in family}
        birth = transfer_matrix(rho, 0, family, index, cache)
        stable = transfer_matrix(rho, 1, family, index, cache)
        assert birth == stable
        matrix, raw_edges, _, _ = birth
        assert raw_edges == expected_raw_edges[rho]
        assert len(matrix) == expected_entries[rho]
        matrix_digest = digest_matrix(matrix, family)
        if EXPECTED_MATRIX_DIGESTS[rho].startswith("TO_FILL"):
            print("matrix digest", rho, matrix_digest)
        else:
            assert matrix_digest == EXPECTED_MATRIX_DIGESTS[rho]

        anchor = closure.core.ANCHOR[rho]
        vector = normalized_vector(anchor, family, cache)
        assert valuation_histogram(vector) == expected_histograms[rho]
        vector_digest = digest_vector(vector, family)
        if EXPECTED_VECTOR_DIGESTS[rho].startswith("TO_FILL"):
            print("vector digest", rho, vector_digest)
        else:
            assert vector_digest == EXPECTED_VECTOR_DIGESTS[rho]

        image = matrix_action(matrix, vector)
        direct = next_normalized_vector(rho, family, cache)
        assert image == direct
        if rho == 2:
            assert image == q_shift(vector)
            second = matrix_action(matrix, image)
            third = matrix_action(matrix, second)
            assert second == q_shift(vector, 2)
            assert third == (0,) * 119
            assert valuation_histogram(image) == (0, 0, 2, 53, 64)
            assert valuation_histogram(second) == (0, 0, 0, 2, 117)
        else:
            assert image == vector

    check_report_contract()
    print(
        "A2 internal parity transfer: exact four-residue matrices built; "
        "rho=2 is the sharp degree<=3 counterexample at r=26. PASS"
    )


if __name__ == "__main__":
    main()
