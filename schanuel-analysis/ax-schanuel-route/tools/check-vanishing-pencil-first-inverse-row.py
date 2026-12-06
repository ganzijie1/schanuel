"""Exact audits for Note 1775: the full first inverse row."""

import importlib.util
from pathlib import Path

import sympy as s


def load_note_1772_checker():
    source = Path(__file__).with_name(
        "check-cofactor-basis-primitive-ratio.py")
    spec = importlib.util.spec_from_file_location("note1772", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


if __name__ == "__main__":
    note1772 = load_note_1772_checker()
    evaluator = note1772.load_fast_evaluator()
    z = s.symbols("z")

    for m in range(4, 11):
        n, d = m - 3, m - 2
        exponent = 1 + n * (n + 1) // 2
        for bb in (2, 3, 4):
            D, G = note1772.full_lower_block(evaluator, m, s.Integer(bb))
            alpha = s.Rational(
                (-1)**n,
                bb**exponent * s.factorial(n + 2)
                * s.prod(s.factorial(j) for j in range(1, n + 2)),
            )
            predicted = s.Matrix([[
                s.factor(alpha * (-bb**d)**ss / s.factorial(ss + 2))
                for ss in range(n + 1)
            ]])
            assert predicted * D == s.eye(n + 1)[0, :]
            assert predicted == D.inv()[0, :]

            # Reconstruct P(-b^d,z) from its coefficient rows.
            root = (z - d) * (z - d - 1)
            specialized = sum(
                sum(G[ss, j] * z**j for j in range(n + 1))
                * root * (-bb**d)**ss
                for ss in range(n + 1)
            )
            expected = (
                bb**exponent
                * s.prod(s.factorial(j) for j in range(1, n + 2))
                * s.prod(z - j for j in range(1, n + 3))
            )
            assert s.expand(specialized - expected) == 0

            rho = s.Rational(
                (-1)**n,
                4 * bb**exponent
                * s.prod(s.factorial(j) for j in range(3, n + 3)),
            )
            assert predicted[0, 0] == rho
            assert D[1:, 1:].det() == D.det() * rho

    print("PASS: vanishing pencil value gives the entire first inverse row")
