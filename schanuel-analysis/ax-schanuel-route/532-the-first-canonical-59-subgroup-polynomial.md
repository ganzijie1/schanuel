# The first canonical 59-subgroup polynomial

## Status

`IMPLEMENTATION AUDIT / VERIFIED MOD 59^3 / QUOTIENT SUPERSEDED BY NOTE 539`.
The local
machine has Python 3.10, SymPy 1.13.1, and python-flint 0.9.0.  It has no
SageMath, PARI/GP, or cypari2; the PowerShell command `gp` is only an alias
for `Get-ItemProperty`.  Thus Sage's `canonical_subgroup` and PARI's
elliptic-isogeny routines are not locally available.

Direct construction of the 59-division polynomial has degree 1740.  More
importantly, its canonical factor is poorly conditioned in the affine
`x`-coordinate because canonical nonzero points reduce to the identity.
The effective local coordinate is

\[
 t=-x/y.
\]

Using this coordinate, the accompanying standard-library Python script
computes the canonical-kernel polynomial modulo `59^3` by
formal logarithms and Weierstrass preparation.

**Subsequent audit (Note 536).**  The displayed `w_1,w_2` pass all low
coefficient equations used in their construction, but the current script
does not verify a full unit factor `F=UW` over the range needed by quotient
norms.  Passing the truncated polynomial to finite-flat reciprocal traces
produces a Velu candidate which fails the mandatory special-fibre `j` check.
Thus the numerical digits below remain reproducible formal-factor data, not
a certified input to a quotient routine.

## 1. Independent ordinary check

For

\[
 E:y^2=x^3-\frac7{12}x-\frac5{54},
\]

reduction modulo 59 is

\[
 y^2=x^3+24x+1.
\]

Direct Legendre-symbol counting gives

\[
 \#E(\mathbf F_{59})=64,
 \qquad a_{59}=59+1-64=-4.                                  \tag{1.1}
\]

Hence the curve is ordinary.  Independently, the formal-group computation
below gives coefficient `55=-4 mod 59` at `t^59` in `[59](t)`.  This agrees
with (1.1) and checks the formal parameter, invariant differential, and
series inversion conventions.

## 2. Formal-group algorithm

Put `u=1/x=t^2v`.  The curve equation gives the fixed-point equation

\[
 v=1-\frac7{12}t^4v^2-\frac5{54}t^6v^3.                    \tag{2.1}
\]

For the invariant differential `omega=dx/(2y)`, one obtains

\[
 \omega=\left(1+\frac{tv'}{2v}\right)dt.                   \tag{2.2}
\]

Integrate (2.2) to get the formal logarithm `L(t)`, revert it to the formal
exponential `G=L^(-1)`, and compute

\[
 [59](t)=G(59L(t)).                                         \tag{2.3}
\]

Let

\[
 F(t)=[59](t)/t=U(t)W(t),                                  \tag{2.4}
\]

where `U` is a unit and `W` is the monic distinguished polynomial of degree
58.  The canonical subgroup is `W(t)=0`.  Write

\[
 U=U_0+59U_1+\cdots,
 \qquad W=t^{58}+59w_1+59^2w_2+\cdots.                     \tag{2.5}
\]

Modulo 59, `F=t^58 U_0`, and `U_0(0)=55`.  In degrees below 58,

\[
 \frac{F_{<58}}{59}=U_0w_1\pmod {59,t^{58}}.               \tag{2.6}
\]

Thus

\[
 w_1=U_0^{-1}\frac{F_{<58}}{59}\pmod {59,t^{58}}.          \tag{2.7}
\]

Determining `U_0` through degree 57 requires `[59](t)` through degree 116.
This is far smaller and better conditioned than `psi_59`.

## 3. First canonical-kernel data

The verified output is

\[
 \boxed{W(t)=t^{58}+59w_1(t)\pmod {59^2}},                 \tag{3.1}
\]

where the nonzero coefficient pairs `(degree, coefficient mod 59)` of
`w_1` are

```text
(0,44), (4,33), (6,2), (8,22), (10,32), (12,3), (14,54),
(16,27), (18,41), (20,22), (22,11), (24,6), (26,47),
(28,25), (30,33), (32,25), (34,52), (36,15), (38,32),
(40,18), (42,13), (44,4), (46,26), (48,9), (50,7),
(52,17), (54,34), (56,36).
```

In particular, the constant term is

\[
 W(0)=59\cdot44=2596\pmod {3481},                           \tag{3.2}
\]

and `W=t^58 mod 59`, as required for a connected canonical subgroup.  The
absence of odd powers follows from the odd formal group law in this short
Weierstrass model; the additional zero at degree two is computed, not
assumed.

Extending the same computation through degree 174 gives

\[
 \boxed{W(t)=t^{58}+59w_1(t)+59^2w_2(t)\pmod {59^3}},       \tag{3.3}
\]

with nonzero coefficient pairs of `w_2`:

```text
(0,41), (2,18), (4,2), (6,10), (8,49), (10,8), (12,10),
(14,21), (16,9), (18,19), (20,17), (22,21), (24,28),
(26,5), (28,3), (30,49), (32,22), (34,54), (36,13),
(38,17), (40,22), (42,52), (44,40), (46,49), (48,14),
(50,3), (52,27), (54,24), (56,48).
```

Thus `W(0)=59*44+59^2*41=145317 mod 205379`.  The script verifies all
low 58 coefficients of `F=UW` modulo `59^3`, not merely the constant term.

Run

```text
python compute_q7_p59_canonical_kernel.py
python compute_q7_p59_canonical_kernel.py --json
python compute_q7_p59_canonical_kernel.py --precision 3
```

from `ax-schanuel-route`.  Precision two takes about 18 seconds and precision
three about 103 seconds on this machine.  The script verifies (2.6), the
Hasse coefficient, all denominator units, and the relevant coefficients of
the Weierstrass factorization before printing `PASS`.

## 4. From the kernel to the quotient

For completeness, the second preparation digit used above satisfies

\[
 \frac{F-59U_0w_1}{59^2}=U_0w_2+U_1w_1\pmod {59}.          \tag{4.1}
\]

The coefficients `U_1` through degree 57 are read from degrees 58 through
115 of (2.4).  Removing `U_0w_1` there requires `U_0` through degree 115,
which is why the verified precision-three run extends `[59](t)` through
degree 174.  Fast truncated composition over `Z/59^3Z` using python-flint
would reduce its current 103-second runtime.

Now that `W mod 59^3` is known, there are two reproducible quotient routes:

1. convert the 58 formal roots to symmetric sums in `x(t)` and apply Velu's
   formulas without adjoining individual roots; or
2. construct the finite flat subgroup algebra
   `O[t]/(W)` and evaluate the Velu sums as traces in that algebra.

The second avoids splitting fields.  It outputs the coefficients of `E'`
and the rational functions of `phi:E->E'` modulo `59^3`; these must then be
checked by substitution into the target Weierstrass equation and by the
declared pullback of invariant differentials.

## 5. Why the modular-polynomial route is secondary here

Hensel lifting the ordinary root of `Phi_59(j(E),Y)` would efficiently give
`j(E')`, but the local installation contains neither `Phi_59` nor a backend
that generates it.  Moreover, `j(E')` alone does not give the isogeny or
the transported `Gamma(14)` basis required by Note 526.  Downloading a
large unverified coefficient table would add a provenance problem.  The
formal-group route derives the subgroup and eventually the isogeny directly
from the displayed curve, while exposing independent checks at every stage.

The present result is therefore real progress but not yet the complete Note
526 Frobenius input: `W mod 59^3` is verified, while `E'` and `phi` modulo
`59^3` remain to be computed from its finite-flat algebra.
