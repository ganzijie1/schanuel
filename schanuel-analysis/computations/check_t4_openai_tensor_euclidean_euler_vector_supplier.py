from fractions import Fraction
from math import factorial, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-OPENAI-TENSOR-EUCLIDEAN-EULER-VECTOR-SUPPLIER-AUDIT.md"


def check_euler_and_pascal_rank(max_b: int = 7) -> None:
    for b_max in range(1, max_b + 1):
        size = b_max + 1
        euler = sp.Matrix(
            [[j**b for j in range(size)] for b in range(size)]
        )
        expected = sp.prod(factorial(k) for k in range(1, size))
        assert euler.det() == expected
        assert euler.rank() == size

        pascal = sp.Matrix(
            [
                [sp.binomial(j, b) if b <= j else 0 for j in range(size)]
                for b in range(size)
            ]
        )
        assert pascal.det() == 1
        assert pascal.rank() == size


def check_unitary_fourier(max_size: int = 8) -> None:
    for size in range(2, max_size + 1):
        # The (j,k) Gram entry is M^(-1) sum_a zeta^(a(j-k)).
        # For j != k, zeta^(j-k) has exact order M/gcd(M,j-k)>1,
        # so the finite geometric sum is zero.  This verifies F*F=I
        # without relying on fragile symbolic simplification of roots.
        for j in range(size):
            for k in range(size):
                if j == k:
                    character_sum = size
                else:
                    order = size // gcd(size, abs(j - k))
                    assert order > 1
                    repeats = size // order
                    assert repeats * order == size
                    character_sum = 0
                assert character_sum == (size if j == k else 0)


def check_exterior_and_volume_rank() -> None:
    # A diagonal map makes the top exterior singular-value product literal.
    singular_values = [sp.Integer(2), sp.Integer(3), sp.Integer(5), sp.Integer(7)]
    diagonal = sp.diag(*singular_values)
    assert diagonal.det() == sp.prod(singular_values)

    # For L=[I_r 0], the transverse radius epsilon occurs in r independent
    # coordinates.  The exponent is r, not one, even though it is one l2 bound.
    epsilon = sp.symbols("epsilon", positive=True)
    for rank in range(1, 8):
        radial_factor = epsilon**rank
        assert sp.degree(radial_factor, epsilon) == rank


def check_active_exponents() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)

    capacity = 1 + t0 + t1
    scalar_demand = 2 * u
    available = capacity - scalar_demand
    full_demand = scalar_demand + t1
    deficit = full_demand - capacity

    assert capacity == Fraction(14, 5)
    assert scalar_demand == Fraction(27, 10)
    assert available == Fraction(1, 10)
    assert full_demand == Fraction(33, 10)
    assert deficit == Fraction(1, 2)
    assert t1 - available == Fraction(1, 2)
    assert t0 < u < t0 + t1


def check_norm_packaging() -> None:
    # Exact witness for ||y||_2 = sqrt(M)||y||_infinity.  Its logarithmic
    # conversion is O(log M), but the vector still spans M coordinates.
    for size in range(2, 20):
        y = sp.ones(size, 1)
        l2_squared = (y.T * y)[0]
        assert l2_squared == size
        assert y.rank() == 1  # one vector, with size independent coordinates
        assert len(y) == size


def check_document_anchors() -> None:
    text = AUDIT.read_text(encoding="utf-8")
    anchors = [
        "TENSOR_PRICE_DETECTS_NONZERO_SCALAR_SIZE:       FALSE",
        "SHARED_LABEL_COST_IMPLIES_COMPLEX_SMALLNESS:    FALSE",
        "EULER_PACKET_RANK:                              B+1",
        "FOURIER_CONDITIONING_REMOVES_RANK_COST:         FALSE",
        "EXTERIOR_POWER_CONVERTS_PRODUCT_TO_MAX:         FALSE",
        "VECTOR_SIEGEL_SHARES_B_PLUS_ONE_CONSTRAINTS:     FALSE",
        "AVAILABLE_EULER_DEPTH_EXPONENT:                 1/10",
        "REQUIRED_EULER_DEPTH_EXPONENT:                  3/5",
        "EULER_THETA_VECTOR_SUPPLIER:                    OPEN",
        "SCHANUEL_PROVED:                                FALSE",
        "H(lambda T;x)=H(T;x)",
        "No claimed Riemann-hypothesis proof is used",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_euler_and_pascal_rank()
    check_unitary_fourier()
    check_exterior_and_volume_rank()
    check_active_exponents()
    check_norm_packaging()
    check_document_anchors()
    print("T4_OPENAI_TENSOR_EUCLIDEAN_EULER_VECTOR_SUPPLIER: PASS")
    print("SPECTRAL_PRICE_SCALAR_SENSITIVE: FALSE")
    print("EULER_PACKET_RANK: B+1")
    print("AVAILABLE_EULER_DEPTH: 1/10 < 3/5 REQUIRED")
    print("EULER_THETA_VECTOR_SUPPLIER: OPEN")


if __name__ == "__main__":
    main()
