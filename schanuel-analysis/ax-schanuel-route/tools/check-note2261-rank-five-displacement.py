from fractions import Fraction
import sympy as sp

exec(open("tools/check-note2259-three-sheet-cross-kernel.py").read()
     .split("# Exact reversal")[0])

xs = [Fraction(1, 9), Fraction(1, 6), Fraction(2, 9),
      Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)]
C = sp.Matrix([
    [0, 0, 0, sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(-2, 3)],
    [0, 0, sp.Rational(-1, 3), sp.Rational(-1, 2), 0, 0],
    [0, sp.Rational(-1, 3), 0, sp.Rational(2, 3), 0, 0],
    [sp.Rational(1, 3), sp.Rational(-1, 2), sp.Rational(2, 3), 0, 0, 0],
    [sp.Rational(1, 2), 0, 0, 0, 0, 0],
    [sp.Rational(-2, 3), 0, 0, 0, 0, 0],
])

assert C == C.T
assert C.rank() == 5
assert C.nullspace()[0] == sp.Matrix([0, 0, 0, 0, sp.Rational(4, 3), 1])

for i in range(12):
    for j in range(12):
        lhs = Fraction((i+1)*(j+1)) * (kernel(i, j)-kernel(i+1, j+1))
        vi = sp.Matrix([sp.Rational(x.numerator, x.denominator)**i for x in xs])
        vj = sp.Matrix([sp.Rational((9*x).numerator, (9*x).denominator)**j
                        for x in xs])
        assert sp.Rational(lhs.numerator, lhs.denominator) == (vi.T*C*vj)[0]

print("note2261 exact rank-five diagonal displacement verified")
