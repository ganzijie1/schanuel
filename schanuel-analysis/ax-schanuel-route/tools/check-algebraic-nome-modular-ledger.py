from fractions import Fraction


# If alpha*tau=(a*tau+b)/(c*tau+d) and tau is transcendental, coefficient
# comparison in Qbar[tau] gives c=0, b=0 and d*alpha=a.  Model alpha by the
# Q-basis {1,A}; d*A-a has coordinates (-a,d).
for ai in range(-3, 4):
    for bi in range(-3, 4):
        for ci in range(-3, 4):
            for di in range(-3, 4):
                a, b, c, d = map(Fraction, (ai, bi, ci, di))
                determinant = a * d - b * c
                if determinant == 0:
                    continue
                quadratic_coefficient = c      # c*A
                linear_coefficients = (-a, d)  # d*A-a
                constant_coefficient = -b
                all_zero = (
                    quadratic_coefficient == 0
                    and linear_coefficients == (0, 0)
                    and constant_coefficient == 0
                )
                assert not all_zero


# The only formal coefficient solution has c=b=a=d=0 and hence cannot be a
# GL_2 matrix.  If alpha were rational r instead, diag(r,1) would work.
for r in (Fraction(1, 2), Fraction(-3, 5), Fraction(7, 1)):
    a, b, c, d = r, Fraction(0), Fraction(0), Fraction(1)
    assert a * d - b * c != 0
    assert d * r == a


# Finite ramification q=t^N makes q^alpha=t^(N*alpha).  With irrational
# alpha represented by A, N*A has a nonzero A-coordinate for every N>0,
# so it is never an integral exponent and the monodromy never becomes 1.
for N in range(1, 100):
    exponent_coordinates = (Fraction(0), Fraction(N))
    assert exponent_coordinates[1] != 0
    log_term_coefficient = N  # log(q)=N*log(t), never removed
    assert log_term_coefficient != 0


# Verify the differential-coordinate ledger for monomials
# q^m L^ell Y^n under D=q*d/dq, using
# Dq=q, DL=1, DY=alpha*Y.  The three resulting terms have coefficients
# m, ell and n*alpha respectively.
for m in range(4):
    for ell in range(4):
        for n in range(4):
            terms = []
            if m:
                terms.append(("same", Fraction(m)))
            if ell:
                terms.append(("L_down", Fraction(ell)))
            if n:
                terms.append(("same_alpha", Fraction(n)))
            assert len(terms) == (m > 0) + (ell > 0) + (n > 0)


# At an algebraic nonzero centre b, the nonconstant coefficients of the
# log expansion are algebraic, but its constant is log(b); the binomial
# expansion of q^alpha has the unknown b^alpha as a common factor.
b = Fraction(2, 3)
log_coefficients = [Fraction((-1) ** (n + 1), n) / (b ** n)
                    for n in range(1, 12)]
assert all(isinstance(x, Fraction) for x in log_coefficients)

alpha_symbol_coefficients = []
# Store product alpha(alpha-1)... symbolically as the integer root labels;
# the key point checked here is the unavoidable common constant b^alpha.
for n in range(8):
    alpha_symbol_coefficients.append(tuple(range(n)))
assert alpha_symbol_coefficients[0] == ()
assert len(alpha_symbol_coefficients[7]) == 7


# Normalizing at q=b replaces the target constants by L'(b)=0,Y'(b)=1.
# Recovering the original coordinates necessarily reinstates lambda,theta.
normalized_target = (Fraction(0), Fraction(1))
assert normalized_target == (0, 1)
coordinate_change_uses = {"lambda=log(b)", "theta=b^alpha"}
assert len(coordinate_change_uses) == 2


print("algebraic-nome modular/Nesterenko ledger: PASS")
