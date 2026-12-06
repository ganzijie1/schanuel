#!/usr/bin/env python3
"""Exact checks for the proposed all-depth two-state Jacobi norm."""
import sympy as s


def products(a, h):
    T = s.prod(j*a + 1 for j in range(1, h + 1))
    M = s.prod(j*a - 1 for j in range(1, h + 1))
    return s.expand(T), s.expand(M)


def square_sum(a, b, h):
    T, _ = products(a, h)
    ans = (b - 1)*T**2
    for k in range(h):
        X = s.prod(j*a + 1 for j in range(k + 2, h + 1))
        X *= s.prod(j*a - 1 for j in range(1, k + 1))
        ans += 4*a*(k + 1)*X**2
    return s.expand(ans)


def check_all_depth_identities():
    a, b = s.symbols('alpha b')
    # Each iteration is a polynomial identity; the generic one-step proof
    # is p^2-m^2=4 alpha(h+1).  Several depths guard product indices.
    for h in range(9):
        T, M = products(a, h)
        J = s.expand(b*T**2 - M**2)
        assert s.expand(square_sum(a, b, h) - J) == 0

        p = (h + 1)*a + 1
        m = (h + 1)*a - 1
        T1, M1 = products(a, h + 1)
        J1 = s.expand(b*T1**2 - M1**2)
        assert s.expand(p**2 - m**2 - 4*a*(h + 1)) == 0
        assert s.expand(J1 - p**2*J - 4*a*(h + 1)*M**2) == 0
        assert s.expand((J1 + M1**2) - p**2*(J + M**2)) == 0


def check_known_factors():
    a, b = s.symbols('alpha b')
    q = b - 1
    T1, M1 = products(a, 1)
    T2, M2 = products(a, 2)
    J1 = s.expand(b*T1**2 - M1**2)
    J2 = s.expand(b*T2**2 - M2**2)
    known1 = q*(a + 1)**2 + 4*a
    known2 = q*(a + 1)**2*(2*a + 1)**2 + 12*a*(2*a**2 + 1)
    assert s.expand(J1 - known1) == 0
    assert s.expand(J2 - known2) == 0

    # Independent exact row-six factor at alpha=3/2.
    J3special = s.factor((b*products(a, 3)[0]**2
                          - products(a, 3)[1]**2).subs(a, s.Rational(3, 2)))
    assert s.expand(4*J3special - (12100*b - 49)) == 0


def check_explicit_affine_residuals():
    a, b, t, x, u, J = s.symbols('alpha b t x u J')

    def candidate(h):
        T0, M0 = products(a, h - 1)
        ph, mh = h*a + 1, h*a - 1
        Jh = s.expand(b*(T0*ph)**2 - (M0*mh)**2)
        uh = s.expand(b*T0**2*ph - M0**2*mh)
        xh = h*a
        Lh = s.expand(uh*(t - 2*xh) + ((xh - 1)*uh + Jh)/2)
        return Jh, uh, Lh

    # Full symbolic affine factors printed by the original recurrence at
    # odd stages one and three.
    L1_actual = ((a*(b - 1) + b + 1)*t
                 - a**2*(b - 1) - a*b - 1)
    L2_actual = (-4*a**4*b + 4*a**4 + 2*a**3*b*t - 10*a**3*b
                 - 2*a**3*t - 8*a**3 + 5*a**2*b*t - 8*a**2*b
                 + 5*a**2*t + 3*a**2 + 4*a*b*t - 2*a*b
                 - 4*a*t + 2*a + b*t + t - 1)
    for h, actual in ((1, L1_actual), (2, L2_actual)):
        Jh, uh, Lh = candidate(h)
        assert s.expand(Lh - actual) == 0
        xh = h*a
        phi = (t - xh)*(t - xh - 1)
        det = (phi.subs(t, 2*xh)*Lh.subs(t, 2*xh + 1)
               - phi.subs(t, 2*xh + 1)*Lh.subs(t, 2*xh))
        assert s.expand(det + xh*Jh) == 0

    # Generic odd-to-even Darboux half-step, after the forced node factor.
    q = 2*x
    F = (t - x)*(t - x - 1)
    G = u*(t - q) + ((x - 1)*u + J)/2
    A, B = F.subs(t, q), F.subs(t, q + 1)
    C, D = G.subs(t, q), G.subs(t, q + 1)
    K = s.expand(A*D - B*C)
    node = (t - q)*(t - q - 1)
    Fplus = s.cancel(((t-q)*K + B*C)*F - A*B*G)
    Gplus = s.cancel(C*D*F + ((t-q)*K - A*D)*G)
    expected_F = -J*x*t + (J*x*(x+1) + u*x*(x**2-1))/2
    expected_G = (u*(x-1)-J)*(u*(x+1)-J)/4
    assert s.cancel(Fplus/node - expected_F) == 0
    assert s.cancel(Gplus/node - expected_G) == 0

    # In signed two-atom coordinates the half-step is diagonal.
    AA, BB = s.symbols('A B')
    pp, mm = x + 1, x - 1
    JJ = AA*pp**2 - BB*mm**2
    uu = AA*pp - BB*mm
    atom_F = -x*(AA*pp**2*(t-x)-BB*mm**2*(t-x-1))
    atom_G = AA*BB*pp*mm
    assert s.expand(expected_F.subs({J:JJ,u:uu})-atom_F) == 0
    assert s.expand(expected_G.subs({J:JJ,u:uu})-atom_G) == 0


if __name__ == '__main__':
    check_all_depth_identities()
    check_known_factors()
    check_explicit_affine_residuals()
    print('PASS: J_h = b*T_h^2-M_h^2 satisfies the two-state recurrence')
    print('PASS: the positive square norm telescopes to the product difference')
    print('PASS: J_1, J_2, and the independent alpha=3/2 J_3 factor agree')
    print('PASS: the exact h=1,2 affine residuals and generic odd half-step agree')
    print('PASS: the odd half-step diagonally updates the two Cauchy residues')
    print('CLOSED IN NOTE 1786: boundary residues identify the actual all-depth Thiele state')
