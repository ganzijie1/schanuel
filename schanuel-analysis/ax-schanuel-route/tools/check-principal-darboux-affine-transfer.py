#!/usr/bin/env python3
"""Exact principal Darboux/Thiele transfer and first Jacobi signs."""
import sympy as s


def check_transfer():
    z,A,B,C,D,R0,R1,R = s.symbols('z A B C D R0 R1 R')
    K=A*D-B*C
    Q=s.Matrix([[z*K+B*C,-A*B],[C*D,z*K-A*D]])
    P=s.Matrix([[A,B],[C,D]])
    assert s.simplify(Q-P*s.diag(z,z-1)*P.adjugate()) == s.zeros(2)
    lower=s.expand(C*D*R+z*K-A*D)
    expected=C*D*(R-R0-z*(R1-R0))
    assert s.expand(lower.subs({A:C*R0,B:D*R1})-expected)==0


def check_first_jacobi_parameters():
    t,a,b=s.symbols('t alpha b');q=b-1
    J1=q*(a+1)**2+4*a
    J2=q*(a+1)**2*(2*a+1)**2+12*a*(2*a**2+1)

    # Stage one principal pair.
    phi=lambda j:(t-j*a)*(t-j*a-1)
    F1=-b*q**2*phi(1)
    L1=(-a**2*q-a*b-1)+(a*q+b+1)*t
    G1=a*b*q**2*L1
    K1=s.factor(F1.subs(t,2*a)*G1.subs(t,2*a+1)
                      -G1.subs(t,2*a)*F1.subs(t,2*a+1))
    assert s.factor(K1-a**2*b**2*q**4*J1)==0

    # Stage three principal pair; this is the next odd affine residual.
    L3=(-4*a**4*b+4*a**4+2*a**3*b*t-10*a**3*b-2*a**3*t-8*a**3
        +5*a**2*b*t-8*a**2*b+5*a**2*t+3*a**2
        +4*a*b*t-2*a*b-4*a*t+2*a+b*t+t-1)
    F3=(a**8*b**10*(a*a-1)**2*q**18*J1**2*phi(2)*phi(3))
    G3=(-2*a**9*b**10*(a*a-1)*q**18*J1**2*phi(3)*L3)
    K3=s.factor(F3.subs(t,4*a)*G3.subs(t,4*a+1)
                      -G3.subs(t,4*a)*F3.subs(t,4*a+1))
    expected=4*a**20*b**20*(a*a-1)**4*q**36*J1**4*J2
    assert s.factor(K3-expected)==0

    # The displayed forms themselves are positivity certificates at a>0,q>0.
    aa,qq=s.symbols('aa qq', positive=True)
    assert s.expand(J1.subs({a:aa,b:qq+1})
                    -(qq*(aa+1)**2+4*aa))==0
    assert s.expand(J2.subs({a:aa,b:qq+1})
                    -(qq*(aa+1)**2*(2*aa+1)**2
                      +12*aa*(2*aa**2+1)))==0


if __name__=='__main__':
    check_transfer();check_first_jacobi_parameters()
    print('PASS: principal Darboux update is the adjacent Thiele remainder transform')
    print('POSITIVE: J_1 and J_2 have manifest positive-square forms')
    print('OPEN: prove J_h>0 for every residual affine two-step transfer')
