from fractions import Fraction


def det(a):
    a = [row[:] for row in a]
    out = Fraction(1)
    for j in range(len(a)):
        p = next(i for i in range(j, len(a)) if a[i][j])
        if p != j:
            a[j], a[p] = a[p], a[j]
            out = -out
        pivot = a[j][j]
        out *= pivot
        for k in range(j, len(a)):
            a[j][k] /= pivot
        for i in range(j + 1, len(a)):
            c = a[i][j]
            for k in range(j, len(a)):
                a[i][k] -= c * a[j][k]
    return out


# The model R^q/(q+1)^r is strictly Hankel-positive.
for R in (Fraction(1, 2), Fraction(2, 3)):
    for power in (1, 2, 3):
        for m in range(1, 7):
            H = [[R ** (i + j) / Fraction((i + j + 1) ** power)
                  for j in range(m)] for i in range(m)]
            assert det(H) > 0

# Exact quadratic endpoint factor det(R^(q0+i+j) a_(i+j)).
for R in (Fraction(1, 3), Fraction(3, 5)):
    for q0 in (0, 2, 5):
        for m in range(1, 6):
            base = [[Fraction(1, (q0 + i + j + 1) ** 2)
                     for j in range(m)] for i in range(m)]
            scaled = [[R ** (q0 + i + j) * base[i][j]
                       for j in range(m)] for i in range(m)]
            assert det(scaled) == R ** (m * (q0 + m - 1)) * det(base)

# Polynomial Taylor identity P(L-t)-P(L), checked in Q[L,t].
# P(X,Y)=X^2+XY+2Y^2+3X-5Y+7.
for Lx in range(-2, 3):
    for Ly in range(-2, 3):
        for tx in range(-2, 3):
            for ty in range(-2, 3):
                def P(x, y):
                    return x*x + x*y + 2*y*y + 3*x - 5*y + 7
                exact = P(Lx - tx, Ly - ty) - P(Lx, Ly)
                taylor = (-(2*Lx + Ly + 3)*tx
                          -(Lx + 4*Ly - 5)*ty
                          + tx*tx + tx*ty + 2*ty*ty)
                assert exact == taylor

print("note2247 signed moment decomposition model and endpoint factor verified")
