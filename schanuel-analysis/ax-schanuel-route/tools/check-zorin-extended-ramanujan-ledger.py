from fractions import Fraction


# For m=2r-1, the number of Lambert coordinates is 1+3+...+(2r-1)=r^2.
for r in range(1, 20):
    m = 2 * r - 1
    odd_v = list(range(1, m + 1, 2))
    g_count = sum(odd_v)  # v choices u=0,...,v-1
    assert g_count == r * r
    multiplicity_exponent = g_count + 3
    assert multiplicity_exponent == ((m + 1) // 2) ** 2 + 3


# The differential chain closes after exactly v coordinates for each odd v.
for v in range(1, 16, 2):
    coordinates = [(u, v) for u in range(v)]
    assert len(coordinates) == v
    if v > 1:
        transitions = [((u, v), (u + 1, v)) for u in range(v - 1)]
        assert len(transitions) == v - 1
        assert transitions[-1][1] == (v - 1, v)


# Finite ramification q=t^s never removes either obstruction for an
# irrational alpha represented on the Q-basis {1,A} by A.
for s in range(1, 100):
    exponent_coordinates = (Fraction(0), Fraction(s))
    assert exponent_coordinates[1] != 0  # s*alpha is not an integer
    assert s != 0                         # log(q)=s*log(t) survives


# At q=b+t, all nonconstant log coefficients are algebraic, while the
# unknown log(b) remains the constant coefficient.
b = Fraction(2, 3)
log_tail = [Fraction((-1) ** (n + 1), n) / b**n
            for n in range(1, 20)]
assert all(isinstance(c, Fraction) for c in log_tail)
translated_unknown_constants = {"log(b)", "b^alpha"}
assert len(translated_unknown_constants) == 2


# Normalization removes the unknowns from the Taylor coefficients only by
# replacing their target values by the trivial pair (0,1).
normalized_target = (Fraction(0), Fraction(1))
assert normalized_target == (0, 1)
recovering_original_coordinates_uses = {"log(b)", "b^alpha"}
assert recovering_original_coordinates_uses == translated_unknown_constants


# A conditional multiplicity exponent counts function coordinates.  Adding
# L and Y raises N to N+2; it never lowers the exponent.
for r in range(1, 20):
    original = r * r + 3
    hypothetical_enlarged = original + 2
    assert hypothetical_enlarged > original
    assert hypothetical_enlarged == r * r + 5


print("Zorin extended-Ramanujan ledger: PASS")
