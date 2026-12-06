# Height jumps see monodromy orders, not the logarithm product

## Status

`THEOREM` for the Tate-curve asymptotic and the arithmetic-surface
intersection test.  `BARRIER` for using a standard polarized
semiabelian degeneration to make `log(2)log(3)` into the nonflat divisor
missing from Note 467.

## 1. The minimal nonflat symmetric model

A polarized semiabelian degeneration over a normal-crossings base can
turn the alternating Poincare biextension into a symmetric height pairing
by pulling back along a polarization.  A strict height jump requires at
least two boundary directions: in one variable a homogeneous recession
function of degree one is linear and has no jump.  In several variables,
a function of the form

\[
 f(x)=c(x)^tA(x)^{-1}c(x)
\]

can be nonlinear and produce an effective jump divisor.

For this mechanism to help here, the same algebraic section would have to
carry a nonzero divisor/curvature and the relation
`log(2)log(3) in Q` would have to force either its theta-divisor incidence
or its monodromy orders.  Merely changing a flat trivialization is
insufficient.

## 2. Tate curve calculation

For `E_t=C^*/t^Z`, a standard local height has the form

\[
 \lambda_t(u)
 =-\frac12B_2(r_u)\log|t|-\log|\theta(u,t)|,
 \qquad
 r_u=\frac{\log|u|}{\log|t|}\pmod1.
\]

The polarized bilinear Gaussian term contains

\[
 -\frac{\log|u|\log|v|}{\log|t|}.
\]

For fixed `u=1/2` and `v=1/3`, the desired logarithm product is therefore
divided by `log|t|` and tends to zero.  It is not the coefficient of the
height jump.

More generally, with `u=a t^m` and `v=b t^n`,

\[
 -\frac{\log|u|\log|v|}{\log|t|}
 =-mn\log|t|-m\log|b|-n\log|a|
  -\frac{\log|a|\log|b|}{\log|t|}.
\]

The recession function retains only the first term, which is determined
by the integral monodromy orders `m,n`.  The target product remains in a
decaying tail.  With several boundary parameters, rational linear forms
in the integral monodromy vectors replace `m,n`; fixed logarithms still
do not enter the jump coefficient.

## 3. Theta divisors detect multiplicative relations

In Tate multiplicative coordinates, a Kronecker/Poincare theta divisor
tests conditions such as

\[
 u\in t^\mathbb Z,
 \quad v\in t^\mathbb Z,
 \quad uv\in t^\mathbb Z
\]

up to torsion.  These are multiplicative relations.  The assertion
`log(2)log(3) in Q` forces none of them.  Using
`exp(log(2)log(3)/(2 pi i))` as a new coordinate returns to the flat,
nonalgebraic phase of Note 467.

## 4. Arithmetic surfaces give the same no-go

An arithmetic intersection of horizontal divisors is supported at primes
where those divisors meet.  On `P^1_Z`, the sections `2` and `3` meet only
at primes dividing `2-3`, hence nowhere.  Constant Green functions have
zero curvature, and two degree-zero constant metrics have zero symmetric
cross term.  Higher star products likewise need at least one genuine
divisor or curvature factor.

`DEGENERATION NO-GO.`  A polarized two-boundary degeneration is the
smallest standard source of a symmetric, nonflat height jump, but its
jump is controlled by integral monodromy and algebraic theta-divisor
incidence.  The logarithm product appears only in a lower-order analytic
tail and the truth of the proposed rational relation does not change the
algebraic degeneration data.  A successful replacement would need a new
framed higher-period object in which the symmetric shuffle product becomes
a branch-invariant primitive class with a nonzero finite realization.

