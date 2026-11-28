# Curve norm-Hasse orbit recurrence barrier

Date: 2026-11-26

## 0. Verdict

Translated Roy nodes and invariant Hasse jets are not independent directions.
At the selected branch they are samples and derivatives of one exponential
polynomial orbit.  This observation gives an exact integral recurrence, but
the universal recurrence is too expensive for the epsilon production track.

More precisely, a recurrence which is valid before using the numerical Roy
smallness has unavoidable logarithmic height

```text
Omega_G(A B^2).
```

For `A=N`, `B=N^epsilon` this is `N^(1+2epsilon)`, above
`u=1+3epsilon/8`.  Consequently translated nodes cannot replace the missing
ordinary `U`-Taylor directions by a structural constant-coefficient
recurrence.  A surviving compression theorem must use Roy smallness *before*
forming such a recurrence, for example by proving actual spectral support
collapse.  No such collapse is proved here.

## 1. The one-orbit identity

Put `x=log 2`, `y=log 3`, and let `v_s` be any branch value of the fixed
relation `G(x,V)`.  For

```text
f_s(t)=P(v_s+t,3 exp(t))
```

one has

```text
f_s(mx)=P(mx+v_s,3*2^m),
d^k f_s/dt^k (mx)=(D^k P)(mx+v_s,3*2^m),
D=partial_Z+W partial_W.                         (1.1)
```

Thus increasing `m` and taking invariant Hasse derivatives both stay on the
same `D`-flow.  For the norm block

```text
F(t)=Res_V(G(x,V),P(V+t,3 exp(t)))              (1.2)
```

the coefficients of `d^kF/dt^k` are precisely the symmetric norm-Hasse
expressions used by the corrected Sylvester endpoint.  Formula (1.1) is the
genuine relation-curve/Roy-grid/Hasse interaction; it also shows why counting
`m` and `k` as transverse directions is invalid.

## 2. Exact universal recurrence

If `deg_Z P<=A` and `deg_W P<=B`, then (1.2) is an exponential polynomial

```text
F(t)=sum_(c=0)^(dB) q_c(t) exp(ct),
deg q_c<=dA,                                    (2.1)
```

where `d=deg_V G`.  Hence the sampled sequence `a_m=F(mx)` is annihilated by

```text
R_(A,B,d)(E)=product_(c=0)^(dB)(E-2^c)^(dA+1). (2.2)
```

The same operator annihilates every sampled Hasse derivative
`F^(k)(mx)`, since differentiation preserves the roots and polynomial
multiplicity in (2.1).

This upper statement is sharp for a primitive polynomial.  Take

```text
P_*(Z,W)=Z^A(1+W+...+W^B).                     (2.3)
```

Writing the roots of `G(x,V)` as `v_s`, its norm orbit is, up to a nonzero
fixed leading-coefficient factor,

```text
F_*(t)=product_s(t+v_s)^A
       (1+3 exp(t)+...+3^B exp(Bt))^d.          (2.4)
```

Every frequency `c=0,...,dB` in the second factor has a positive nonzero
coefficient, and its polynomial coefficient has exact degree `dA`.  The
standard linear independence of `m^j lambda^m` for distinct nonzero
`lambda` therefore proves that the minimal shift polynomial of
`F_*(mx)` is exactly (2.2).  Because the zeroth Hasse block is included, the
common annihilator of any collection of its Hasse blocks is also (2.2).

This example works on the actual fixed relation curve: no choice of a fake
linear curve is involved.  It is not asserted to be the selected Roy-small
polynomial.  Its precise role is to rule out every compression argument which
constructs a universal orbit recurrence from degree, relation and Hasse
structure first, and invokes smallness only afterwards.

## 3. The forced height

The constant coefficient of the monic polynomial (2.2) has absolute value

```text
product_(c=0)^(dB) (2^c)^(dA+1)
 =2^((dA+1)dB(dB+1)/2).                       (3.1)
```

Thus even one copy of the primitive integral recurrence has

```text
log H(R_(A,B,d))
 >= ((dA+1)dB(dB+1)/2) log 2
 =Omega_d(A B^2).                              (3.2)
```

On the epsilon track,

```text
A=N^(1+o(1)), B=N^(epsilon+o(1)),
u=1+3epsilon/8,
1+2epsilon-u=13epsilon/8>0.                    (3.3)
```

So the recurrence loses the Roy gain even though its cost is paid only once.
Adding more Hasse levels cannot lower the minimal common annihilator because
the level-zero norm block already forces every factor in (2.2).

## 4. What remains possible

Roy smallness is stronger than the structural hypotheses used in Section 2,
but small numerical values do not by themselves delete exact frequencies.
The remaining positive target has therefore become more precise:

> Prove, for the *selected* primitive Roy polynomial and before integral
> recurrence inversion, a smallness-dependent quotient in which the active
> norm-orbit spectrum has width `S_N` satisfying
> `A S_N^2=N^(1+o(1))` (or another bound below `N^u`), while retaining a
> nonzero corrected Sylvester endpoint.

Equivalently, one needs a nonlinear/adelic mapping-cone compression whose
coefficient control is not the characteristic polynomial of the full
exponential spectrum.  Ordinary confluent recurrence, Hermite interpolation,
and treating grid translations as new tangent directions are ruled out by
(1.1)--(3.3).

## 5. Status

```text
ROY TRANSLATIONS AND D-HASSE JETS = ONE ORBIT          PROVED
UNIVERSAL NORM-ORBIT RECURRENCE                         PROVED
SHARPNESS ON THE FIXED RELATION CURVE                   PROVED
ONCE-PAID RECURRENCE HEIGHT Omega_G(A B^2)              PROVED
EPSILON-TRACK STRUCTURAL RECURRENCE ROUTE                SUPERCRITICAL
ROY-SMALLNESS-DEPENDENT SPECTRAL COLLAPSE                OPEN
CURVE-CONDITIONED GRID/BLOCK COMPRESSION                 OPEN
TWO-LOGARITHM SCHANUEL CASE                              OPEN
SCHANUEL                                                  NOT CLAIMED
```

## 6. Reproduction

Run

```powershell
python computations/check_curve_norm_hasse_orbit_recurrence_barrier.py
```

The checker uses one small exact exponential-polynomial instance.  It checks
the full frequency interval, the exact minimal multiplicities, annihilation
by (2.2), the forced constant coefficient, and the epsilon exponent gap.
