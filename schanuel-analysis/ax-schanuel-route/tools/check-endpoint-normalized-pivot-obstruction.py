"""Exact audit for Note 1769: normalized pivots are superquadratic."""

import importlib.util
import math
from pathlib import Path

import sympy as s


def load_fast_evaluator():
    source = Path(__file__).with_name("check-phi-sharp-degree-profile.py")
    spec = importlib.util.spec_from_file_location("phi_profile", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reduced_matrix(module, m, bb):
    d = m-2
    raw = module.coefficient_matrix(m, d, bb)
    C = s.Matrix([[raw[r][k] for r in range(m)] for k in range(m)])
    return s.Matrix([
        [sum((s.factorial(k)//s.factorial(k-ell))
             * bb**(d*(k-ell))
             * sum(C[k, r]*node**r for r in range(m))
             for k in range(ell, m))
         for node in range(1, m-2)]
        for ell in range(3, m)
    ])


if __name__ == "__main__":
    evaluator = load_fast_evaluator()
    bit_heights = []
    prefix_counterexamples = []
    for m in range(4, 11):
        n = m-3
        B = n*(n+1)*(n+2)//3
        matrices = [reduced_matrix(evaluator, m, bb) for bb in (2, 3, 4)]
        constants = [s.Rational(
            matrix.det(), s.Integer(bb)**(B+n)*(bb-1)**B)
            for matrix, bb in zip(matrices, (2, 3, 4))]
        assert constants[0] == constants[1] == constants[2]
        kappa = int(constants[0])
        volume = math.prod(math.factorial(r)**r for r in range(1, n+1))
        assert kappa % volume == 0
        bit_heights.append(abs(kappa).bit_length())

        # A proper leading prefix is not normalized by the endpoint formula
        # for its own size (except for accidental 1 by 1 small cases).
        if n >= 2:
            k = n-1
            Bk = k*(k+1)*(k+2)//3
            normalized = [s.Rational(
                matrix[:k, :k].det(),
                s.Integer(bb)**(Bk+k)*(bb-1)**Bk)
                for matrix, bb in zip(matrices, (2, 3, 4))]
            prefix_counterexamples.append(len(set(normalized)) > 1)

    assert bit_heights == [10, 37, 92, 186, 328, 533, 812]
    assert all(prefix_counterexamples)
    print("endpoint-normalized final-pivot bits", bit_heights)
    print("PASS: finite factorial-volume divisibility data (no all-n claim)")
