"""Exact checks for Note 1753: the d=0 confluent Loewner pair."""

import importlib.util
from pathlib import Path

import sympy as s


x, t = s.symbols("x t")


def cardinal(nodes, r):
    return s.prod((x-j)/(r-j) for j in nodes if j != r)


def loewner_pair(m, b):
    long_nodes = list(range(m+1))
    short_nodes = list(range(m))
    ell = [s.expand(cardinal(long_nodes, r)) for r in long_nodes]
    short = [s.expand(cardinal(short_nodes, c)) for c in short_nodes]
    lam = s.zeros(m, m-1)
    for a in range(1, m):
        for c in range(m):
            lam[c, a-1] = s.factor(
                s.diff(ell[c], x).subs(x, a)*(b**c-b**a)
                + s.diff(ell[m], x).subs(x, a)*(b**m-b**a)
                  * short[c].subs(x, m))
    X = s.Matrix(m-1, m-1,
                 lambda c, a: s.factor(-lam[c+1, a]/b**(c+1)))
    eta = s.Matrix(1, m-1, lambda _, a: lam[0, a])
    return lam, X, eta


def load_checker(name):
    source = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def diagonally_equivalent(M, N):
    if M.shape != N.shape or M[0, 0] == 0 or N[0, 0] == 0:
        return False
    rows = [s.cancel(M[i, 0]/N[i, 0]) for i in range(M.rows)]
    cols = [s.cancel(M[0, j]/(rows[0]*N[0, j]))
            for j in range(M.cols)]
    return all(s.cancel(M[i, j]-rows[i]*N[i, j]*cols[j]) == 0
               for i in range(M.rows) for j in range(M.cols))


if __name__ == "__main__":
    b = s.symbols("b", nonzero=True)
    for m in range(2, 7):
        lam, X, eta = loewner_pair(m, b)
        long_nodes = list(range(m+1))
        ell = [s.expand(cardinal(long_nodes, r)) for r in long_nodes]
        for a in range(1, m):
            # Coefficients in the node basis v(0),...,v(m-1).
            assert all(s.simplify(
                sum(lam[c, a-1]*c**degree for c in range(m))
                - sum(s.diff(ell[r], x).subs(x, a)
                      *(b**r-b**a)*r**degree for r in range(m+1))) == 0
                       for degree in range(m))
            assert eta[a-1] == lam[0, a-1]
            assert all(X[c-1, a-1] == -lam[c, a-1]/b**c
                       for c in range(1, m))

    pencils = load_checker("check-collision-unit-cofactor-pencils.py")
    clean = load_checker("check-clean-star-inverse-pole-compression.py")
    bb = s.Integer(3)
    for m in range(2, 5):
        C = clean.coefficient_matrix(m, bb)
        H = pencils.normalized_constant_matrix(C, m, 0, bb)
        V = s.Matrix.hstack(*[pencils.v(m, a) for a in range(m)])
        evaluated = H*V[:, list(range(1, m))+[0]]
        A = evaluated[:m-1, :m-1]
        _, X, eta = loewner_pair(m, bb)
        cofactor = eta*s.det(t*s.eye(m-1)+X)*(t*s.eye(m-1)+X).inv()
        cofactor = cofactor.applyfunc(s.cancel)
        coefficient_rows = s.Matrix([
            [s.factorial(ell)*s.Poly(cofactor[0, a], t)
             .coeff_monomial(t**ell) for a in range(m-1)]
            for ell in range(m-1)])
        quotient_basis = s.Matrix.hstack(
            *[-bb**a*pencils.v(m, a) for a in range(1, m)],
            pencils.v(m, 0))
        column_scale = quotient_basis.det() * s.diag(
            *[bb**(-a) for a in range(1, m)])
        assert A == coefficient_rows*column_scale

    # The simplest proposed endpoint recursion (diagonal equivalence) is false.
    for m in (3, 4):
        C = clean.coefficient_matrix(m, bb)
        V = s.Matrix.hstack(*[pencils.v(m, a) for a in range(m)])
        H0 = pencils.normalized_constant_matrix(C, m, 0, bb)
        A0 = (H0*V[:, list(range(1, m))+[0]])[:m-1, :m-1]
        He = pencils.normalized_constant_matrix(C, m, m-1, bb)
        end = He*V[:, [m-1]+list(range(m-1))]
        De = end[1:, 1:]
        assert not diagonally_equivalent(De, A0)

    print("PASS: endpoint collision has the explicit confluent Loewner pair")
