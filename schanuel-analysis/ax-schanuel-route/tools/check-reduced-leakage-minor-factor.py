"""Exact audits for Note 1759: the selected reduced leakage minor."""

import importlib.util
from pathlib import Path

import sympy as s


def load_fast_evaluator():
    source = Path(__file__).with_name("check-phi-sharp-degree-profile.py")
    spec = importlib.util.spec_from_file_location("phi_profile", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reduced_determinant(module, m, bb):
    d = m-2
    raw = module.coefficient_matrix(m, d, bb)
    C = s.Matrix([[raw[r][k] for r in range(m)] for k in range(m)])
    M = []
    for ell in range(3, m):
        row = []
        for node in range(1, m-2):
            value = 0
            for k in range(ell, m):
                derivative = s.factorial(k)//s.factorial(k-ell)
                polynomial_value = sum(C[k, r]*node**r for r in range(m))
                value += derivative*bb**(d*(k-ell))*polynomial_value
            row.append(value)
        M.append(row)
    return s.det(s.Matrix(M))


if __name__ == "__main__":
    evaluator = load_fast_evaluator()
    constants = []
    for m in range(4, 11):
        n = m-3
        B = n*(n+1)*(n+2)//3
        assert B-(n-1)*n*(n+1)//3 == n*(n+1)
        normalized = []
        for bb in (2, 3, 4):
            determinant = reduced_determinant(evaluator, m, bb)
            assert determinant != 0
            normalized.append(s.Rational(
                determinant, s.Integer(bb)**(B+n)*(bb-1)**B))
        assert normalized[0] == normalized[1] == normalized[2]
        constants.append(normalized[0])

    assert constants[:3] == [
        s.Integer(720),
        -s.Integer(125411328000),
        -s.Integer(4531551703071279022080000000),
    ]
    print("normalized constants", constants)
    print("PASS: reduced leakage minor has the cubic endpoint factor")

