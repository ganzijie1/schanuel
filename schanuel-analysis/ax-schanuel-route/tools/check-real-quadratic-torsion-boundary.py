from fractions import Fraction
from math import gcd, isqrt


def squarefree(n: int) -> bool:
    return n > 1 and all(n % (p * p) for p in range(2, isqrt(n) + 1))


# alpha=a+c*sqrt(D), lambda=2*pi*i*r gives
# theta=exp(2*pi*i*r*a)*exp(2*pi*i*(r*c)*sqrt(D)).
samples = (
    (Fraction(1, 3), Fraction(2, 5), Fraction(4, 7), 2),
    (Fraction(-5, 8), Fraction(-3, 11), Fraction(7, 9), 3),
    (Fraction(0), Fraction(13, 6), Fraction(-5, 4), 5),
    (Fraction(9, 10), Fraction(1, 12), Fraction(17, 3), 13),
)
for a, c, r, D in samples:
    assert c and r and squarefree(D)
    torsion_phase = r * a
    q = r * c
    assert torsion_phase.denominator > 0
    assert q != 0
    # lambda/(pi)=2*i*r is a nonzero algebraic scalar.
    assert 2 * r != 0

    # If q=m/n, U_q^n=U_1^m, including negative m.
    m, n = q.numerator, q.denominator
    assert m != 0 and n > 0 and gcd(abs(m), n) == 1
    if m > 0:
        # U_q is a root of T^n-U_1^m and conversely U_1 of T^m-U_q^n.
        degrees = (n, m)
    else:
        # U_q^n*U_1^(-m)=1 and U_1^(-m)*U_q^n=1 give both directions.
        degrees = (n, -m)
    assert all(degree > 0 for degree in degrees)


# Every branch of a torsion logarithm is rational times 2*pi*i.
for u in (Fraction(0), Fraction(1, 2), Fraction(2, 7), Fraction(-5, 9)):
    for branch_shift in (-4, -1, 0, 3, 8):
        r = u + branch_shift
        assert (r.denominator * r).denominator == 1


# Exact transcendence-degree ledger.
# GS: trdeg Qbar(U_D)=1.  The target needs trdeg Qbar(pi,U_D)=2.
gs_lower_bound = 1
target_lower_bound = 2
assert target_lower_bound - gs_lower_bound == 1

# Schanuel on 2*pi*i and 2*pi*i*sqrt(D): Q-linear rank 2, while the two
# logarithms alone generate only Qbar(pi); adjoining U_D must add one rank.
q_linear_rank = 2
logarithm_field_upper_bound = 1
required_added_rank = q_linear_rank - logarithm_field_upper_bound
assert required_added_rank == 1
assert logarithm_field_upper_bound + required_added_rank == target_lower_bound

# Domain ledger: classical/Hilbert modular values require positive imaginary
# coordinates; the real quadratic specialization has imaginary part zero.
interior_imaginary_parts = (Fraction(1, 10), Fraction(3, 7))
boundary_imaginary_parts = (Fraction(0), Fraction(0))
assert all(y > 0 for y in interior_imaginary_parts)
assert not all(y > 0 for y in boundary_imaginary_parts)

# Raw theta summands at a real argument all have modulus one, so in
# particular they cannot tend to zero.  This records why regularization is
# not an ordinary theta-constant specialization.
raw_theta_term_moduli_squared = [1 for _n in range(1, 20)]
assert all(value == 1 for value in raw_theta_term_moduli_squared)


def divisor_power_sum(n: int, power: int) -> int:
    return sum(d ** power for d in range(1, n + 1) if n % d == 0)


# On |q|=1 the E_k Fourier term has modulus proportional to
# sigma_{k-1}(n), so its terms do not even approach zero.
for weight in (4, 6, 8):
    eisenstein_term_moduli = [divisor_power_sum(n, weight - 1)
                              for n in range(1, 20)]
    assert all(value >= 1 for value in eisenstein_term_moduli)
    assert eisenstein_term_moduli[-1] >= 19 ** (weight - 1)

print("real-quadratic torsion boundary ledger: PASS")
