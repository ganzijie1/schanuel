"""Exact audits for Note 1755: rank-two displacement at d=0."""

import importlib.util
from pathlib import Path

import sympy as s


t = s.symbols("t")


def load_endpoint_checker():
    source = Path(__file__).with_name("check-endpoint-confluent-loewner.py")
    spec = importlib.util.spec_from_file_location("endpoint_loewner", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def omega(m, r):
    return s.Rational((-1)**(m-r), s.factorial(r)*s.factorial(m-r))


def displacement_generators(m, b):
    indices = range(1, m)
    g1 = s.Matrix([omega(m, c)*(1-b**(m-c)) for c in indices])
    g2 = s.Matrix([(c-m)*b**(-c)*omega(m, c) for c in indices])
    h1 = s.Matrix([1/omega(m, a) for a in indices])
    h2 = s.Matrix([(b**m-b**a)/(omega(m, a)*(a-m)) for a in indices])
    return s.Matrix.hstack(g1, g2), s.Matrix.hstack(h1, h2)


def coefficient_matrix(X, eta):
    n = X.rows
    polynomial = eta*(t*s.eye(n)+X).adjugate()
    return s.Matrix([
        [s.factorial(k)*s.Poly(polynomial[0, j], t).coeff_monomial(t**k)
         for j in range(n)]
        for k in range(n)
    ])


if __name__ == "__main__":
    endpoint = load_endpoint_checker()
    b = s.symbols("b", nonzero=True)

    for m in range(2, 8):
        _, X, eta = endpoint.loewner_pair(m, b)
        Z = s.diag(*range(1, m))
        G, H = displacement_generators(m, b)
        assert (Z*X-X*Z-G*H.T).applyfunc(s.factor) == s.zeros(m-1)

        if m <= 5:
            chi = s.det(t*s.eye(m-1)+X)
            polynomial = eta*(t*s.eye(m-1)+X).adjugate()
            assert (polynomial*(t*s.eye(m-1)+X)-chi*eta) \
                .applyfunc(s.factor) == s.zeros(1, m-1)

    # The rank is generically exactly two, and the inverse inherits the same
    # diagonal-node displacement.  This check does not estimate its height.
    for m in range(3, 10):
        _, X, _ = endpoint.loewner_pair(m, s.Integer(3))
        Z = s.diag(*range(1, m))
        G, H = displacement_generators(m, s.Integer(3))
        assert (Z*X-X*Z).rank() == 2
        inverse = X.inv()
        assert Z*inverse-inverse*Z == \
            -(inverse*G)*(H.T*inverse)

    # A standard scalar Bezoutian is symmetric (and remains diagonally
    # symmetrizable after independent diagonal row/column scalings).  The
    # first nontrivial cyclic obstruction for the cofactor matrix is nonzero.
    _, X, eta = endpoint.loewner_pair(4, s.Integer(3))
    A = coefficient_matrix(X, eta)
    cycle_defect = s.factor(
        A[0, 1]*A[1, 2]*A[2, 0]-A[1, 0]*A[2, 1]*A[0, 2])
    assert cycle_defect == s.Rational(51200, 6561)

    # Raw shift displacement is small in these packets, but this finite datum
    # is deliberately not promoted to a theorem in the note.
    shift_ranks = []
    for m in range(3, 11):
        _, X, _ = endpoint.loewner_pair(m, s.Integer(3))
        J = s.zeros(m-1)
        for i in range(1, m-1):
            J[i, i-1] = 1
        shift_ranks.append((J*X-X*J).rank())
    assert shift_ranks == [2, 3, 4, 4, 4, 4, 4, 4]

    print("shift-rank data", shift_ranks)
    print("PASS: zero-collision pair has exact rank-two displacement")
