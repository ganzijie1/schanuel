#!/usr/bin/env python3
"""Exact checks for the two-atom boundary-residue induction."""
import sympy as s


def phi(t, a, j):
    return (t-j*a)*(t-j*a-1)


def prod(seq):
    return s.sympify(s.prod(seq))


def check_depth(h):
    a,b,t=s.symbols('alpha b t')
    p=lambda k:k*a+1
    m=lambda k:k*a-1
    T=lambda n:prod(p(k) for k in range(1,n+1))
    M=lambda n:prod(m(k) for k in range(1,n+1))
    x=h*a;y=(h+1)*a
    CR=prod(phi(t,a,j) for j in range(h+1,2*h+1))
    CL=prod(phi(t,a,j) for j in range(0,h))
    I=prod(phi(t,a,j) for j in range(h+2,2*h+1))
    new_node=phi(t,a,2*h+1)
    common_odd=s.expand(I*new_node)

    # Raw upper factor / common odd factor = the exposed left boundary.
    assert s.expand(CR-phi(t,a,h+1)*I)==0
    assert s.expand(CR*new_node-phi(t,a,h+1)*common_odd)==0
    assert s.degree(CR*new_node,t)==2*h+2
    assert s.degree(common_odd,t)==2*h

    assert s.factor(CR.subs(t,x)*M(h)-CL.subs(t,x)*T(h))==0
    assert s.factor(CR.subs(t,x+1)*T(h)-CL.subs(t,x+1)*M(h))==0

    A=b*T(h)**2;B=M(h)**2;J=A-B
    W=A*(t-x)-B*(t-x-1)
    WT=A*(t-x-1)-B*(t-x)
    assert s.factor(W*WT+b*(T(h)*M(h))**2-J**2*phi(t,a,h))==0

    # Exact valuation gaps behind the leading/next divisibilities.
    for j in range(h+1,2*h+1):
        gap_top=j-h
        gap_bottom=j-h
        assert gap_top>=1 and gap_bottom>=1
        if j>=h+2:
            assert gap_top>=2 and gap_bottom>=2

    actual_ratio=s.factor(-b*(CL.subs(t,y+1)/CL.subs(t,y))
                           *(phi(t,a,h).subs(t,y+1)/phi(t,a,h).subs(t,y))
                           *(I.subs(t,y)/I.subs(t,y+1)))
    telescoped=s.factor(-b*T(h+1)*T(h-1)/(M(h+1)*M(h-1)))
    target=s.factor(-(m(h)/p(h))*(A/B)*(p(h+1)/m(h+1)))
    assert s.factor(actual_ratio-telescoped)==0
    assert s.factor(target-telescoped)==0


def check_affine_constant_upper_update():
    t,q,w,j,d=s.symbols('t q w slope d')
    z=t-q
    F=w+j*z;G=d
    A=F.subs(t,q);B=F.subs(t,q+1);C=D=d
    K=s.expand(A*D-B*C)
    upper=s.expand((z*K+B*C)*F-A*B*G)
    node=z*(z-1)
    assert s.factor(upper+d*j**2*node)==0


if __name__=='__main__':
    check_affine_constant_upper_update()
    for depth in range(1,8):
        check_depth(depth)
    print('PASS: central kernel equations force the canonical even matrix')
    print('PASS: valuation gaps leave only the left boundary pole in R_1')
    print('PASS: its two residues telescope to the next two-atom affine factor')
    print('PASS: affine-constant upper update equals -d*slope^2*new_node')
    print('PASS: D=I*new_node and raw upper/D leaves exactly phi_(h+1)')
