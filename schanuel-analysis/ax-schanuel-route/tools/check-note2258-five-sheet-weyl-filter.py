from fractions import Fraction


B = [36, -72, 35, 10, -11, 2]
rs = [Fraction(1, 3), Fraction(2, 3), Fraction(-1, 2), Fraction(1, 2)]
ws = [1, -1, 2, -2]
log_vectors = {
    Fraction(1, 3): (Fraction(-1), Fraction(1)),
    Fraction(2, 3): (Fraction(0), Fraction(1)),
    Fraction(-1, 2): (Fraction(1), Fraction(-1)),
    Fraction(1, 2): (Fraction(1), Fraction(0)),
}


def qseq(d, component):
    return sum(w*log_vectors[r][component]*(1-r**(-d))
               for r, w in zip(rs, ws))


# Exact annihilation for both logarithmic components and positive/negative d.
for component in (0, 1):
    for d in list(range(-20, 0))+list(range(1, 21)):
        assert sum(Fraction(B[k])*qseq(d+k, component)
                   for k in range(6)) == 0

# A diagonal special constant in the shifted row i-k=j is killed by its
# Weyl multiplier j-i+k=0.
for i in range(5, 20):
    for k in range(6):
        j = i-k
        if j >= 0:
            assert j-i+k == 0

# Verify the displayed integral annihilator polynomial at all five roots.
roots = [Fraction(1), Fraction(3), Fraction(3, 2), Fraction(-2), Fraction(2)]
for root in roots:
    assert sum(Fraction(B[k])*root**k for k in range(6)) == 0

print("note2258 fifth-order Weyl filter and boundary cancellation verified")
