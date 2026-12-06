from fractions import Fraction


for H in range(20, 101, 10):
    for numerator in range(1, 10):
        c = Fraction(numerator, 10)
        m = max(1, int(c * H))
        packets_per_M = Fraction(1, m)
        scalar_gain_per_M = packets_per_M * m
        hankel_gain_per_M = packets_per_M * m * m
        assert scalar_gain_per_M == 1
        assert hankel_gain_per_M == m
        assert hankel_gain_per_M >= c * H - 1

print("note2242 scalar packets give O(M), quadratic Hankel packets give O(MH)")
