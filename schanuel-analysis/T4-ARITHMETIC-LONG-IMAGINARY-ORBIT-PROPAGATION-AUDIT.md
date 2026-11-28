# T4 arithmetic long-imaginary-orbit propagation audit

Date: 2026-11-27

## 0. Verdict

Let

```text
P(Z,W)=sum_(0<=i<=A,0<=j<=B)c_(i,j)Z^iW^j in Z[Z,W],
H(P)<=exp(N),
f(t)=P(L+t,3exp(t)),       L=log 3.                 (0.1)
```

The exact complex-time Euler recovery found in
`T4-COMPLEX-TIME-DFLOW-EULER-PACKET-NOGO-AUDIT.md` needs values of `f` at
imaginary height `Theta(A)`.  This audit asks whether integrality, the
integer frequencies `0,...,B`, or a classical uniqueness theorem propagates
the Roy estimate from `|t|<=r` to those values with loss `o(N^u)`.

There is a useful refinement, but it does not close the propagation.  On
each period cell,

```text
g(y)=f(iy),
g(phi+2 pi ell)=sum_(a=0)^A h_a(phi) ell^a.          (0.2)
```

Thus the integral spectrum reduces translation between complete period
cells to degree `A`, not to a generic rank-`(A+1)(B+1)` problem.  Exact
recovery nevertheless needs `A+1` cells.  The Roy disk supplies only
`O(r)` cells.  More importantly, this deficit is forced throughout the
whole Roy admissible chamber:

```text
s_1<t_0,       r=N^(s_1+o(1)),       A=N^(t_0+o(1)). (0.3)
```

The coefficient-height bound gives a subcritical *unsigned* ceiling at all
required imaginary points,

```text
log^+ |f(iy)|=O(N+A log(A+2)+B)=N^(6/5+o(1))=o(N^u),
|y|=O(A),                                             (0.4)
```

but it does not attach the factor `exp(-N^u)` to the unobserved cells.
Consequently Carlson, Phragmen--Lindelof, Cartwright, Paley--Wiener,
Logvinenko--Sereda, and Turan--Nazarov do not prove the required statement.

Raw finite-place integrality also does not repair it.  At a Fourier angle
`theta=2 pi a/M`, the distant sample is

```text
P(L+i(theta+2 pi ell),3 zeta_M^a),                  (0.5)
```

a polynomial in the single chosen branch
`log(3 zeta_M^a)=L+i theta` translated by `ell*2 pi i`.  Thus an individual
cell is a one-log polynomial value over `Q(zeta_M)`, rather than an
arbitrary two-period polynomial value.  It is still not algebraic, so the
ordinary product formula does not apply directly.  The fixed central
one-log measure costs power `18/5`; taking a cyclotomic norm at prime
`M asymp B` has degree exponent `3/5` and already gives the optimistic cost
exponent `27/5`, both far above `u=27/20`.  Uniform constants for the growing
algebraic number and its compatible logarithm branches are an additional
unproved requirement.

This originally suggested an **arithmetic period-cell observability
theorem**.  The subsequent same-object audit
`T4-ACTUAL-ROY-SHORTSPACE-BRANCH-ESCAPE-AUDIT.md` proves that the uniform
all-phase version is false: every nonzero actual Waldschmidt polynomial has
some Fourier phase and some unobserved cell where the branch packet escapes.
The calculations below still identify why analytic propagation fails, but
the former interface is retained only as a refuted candidate.

```text
INTEGER_FREQUENCY_PERIOD_CELL_DEGREE:                 A
ROY_OBSERVED_PERIOD_CELLS:                            O(r)
ROY_CHAMBER_FORCES_r_SMALLER_THAN_A:                  TRUE
LONG_IMAGINARY_UNSIGNED_CEILING_EXPONENT:             6/5
UNSIGNED_CEILING_PROPAGATES_NEGATIVE_EXPONENT:        FALSE
GENERIC_CONFLUENT_REMEZ_EXPONENT:                     9/5
AVAILABLE_NEGATIVE_EXPONENT:                          27/20
RAW_PRODUCT_FORMULA_APPLIES_TO_BRANCH_SAMPLES:        FALSE
ALL_PHASE_ARITHMETIC_PERIOD_CELL_OBSERVABILITY:       FALSE_AS_STATED
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact period-cell decomposition

Write

```text
g(y)=sum_(j=0)^B 3^j p_j(L+iy) exp(ijy),
p_j(Z)=sum_(i=0)^A c_(i,j)Z^i.                       (1.1)
```

For `y=phi+2 pi ell`, integrality of `j` gives

```text
exp(ij(phi+2 pi ell))=exp(ij phi),                   (1.2)
```

and binomial expansion gives

```text
g(phi+2 pi ell)
 =sum_(j=0)^B 3^j exp(ij phi)
   sum_(i=0)^A c_(i,j)sum_(a=0)^i binom(i,a)
      (L+i phi)^(i-a)(2 pi i ell)^a
 =sum_(a=0)^A h_a(phi)ell^a.                         (1.3)
```

This is an exact improvement over treating (1.1) as an arbitrary
confluent exponential polynomial of dimension `(A+1)(B+1)`: for fixed
`phi`, its cell index has degree only `A`.

It does not yield the needed estimate.  Evaluation of an arbitrary
degree-`A` polynomial at a nonintegral cell coordinate requires `A+1`
independent cell values.  Equivalently, any set of at most `A` observed cell
indices has a nonzero degree-`A` polynomial vanishing there.  For example,

```text
Q_S(X)=product_(ell in S)(X-ell)                     (1.4)
```

vanishes on `S` but generally not at `X=-theta/(2 pi)`.  Formula (1.4) is
an analytic observability witness, not an integral `P(Z,W)` counterexample:
turning it into such a `P` introduces `L` and `2 pi i`.  Precisely this last
step is where a genuinely arithmetic improvement would have to act.

The disk `|t|<=r` meets only `O(r)` complete or partial period cells.  Since
`r=o(A)`, it supplies fewer than the `A+1` values required by exact cell
interpolation.  The periodic Lagrange identity therefore still has
unobserved inputs.

## 2. The cell deficit is forced by every admissible Roy tuple

The relevant strict Roy inequalities are

```text
max(1,t_0,2t_1)<s_0,
max(s_0,s_1+t_1)<u<(1+t_0+t_1)/2.                   (2.1)
```

First, `1<s_0<(1+t_0+t_1)/2`, hence

```text
t_0+t_1>1.                                          (2.2)
```

If `s_1>=t_0`, then the second line of (2.1) would imply

```text
t_0+t_1<=s_1+t_1<(1+t_0+t_1)/2,
```

and hence `t_0+t_1<1`, contradicting (2.2).  Therefore

```text
s_1<t_0                                                   (2.3)
```

for every admissible tuple, not only for the selected values

```text
(t_0,t_1,s_0,s_1,u)=(6/5,3/5,32/25,33/50,27/20).    (2.4)
```

There is a second chamber-wide obstruction.  By (2.2),

```text
u<(1+t_0+t_1)/2<t_0+t_1.                            (2.5)
```

Thus a continuation theorem paying the full confluent dimension
`N^(t_0+t_1+o(1))` is supercritical for every Roy-admissible choice of
parameters.  Changing the numerical tuple cannot make either the cell
coverage or generic Turan continuation close.

## 3. What the height bound really gives

At the required imaginary points, `|3exp(iy)|=3`.  Hence, for `|y|<=C A`,

```text
|f(iy)|
 <=(A+1)(B+1) exp(N) (|L|+CA)^A 3^B,                (3.1)
```

so

```text
log^+|f(iy)|
 <=N+O(log((A+1)(B+1)))+A log(|L|+CA)+B log 3.      (3.2)
```

For (2.4), this is `N^(6/5+o(1))`, below `N^u`.  Clearing the periodic
Lagrange weights also costs only `N^(6/5+o(1))`.  Therefore the distant
values and the exact recombination are both arithmetically affordable in
the *positive* direction.

But suppose only `m=O(r)<A+1` of the Lagrange inputs satisfy
`|F_ell|<=exp(-N^u)`, while the remaining inputs satisfy (3.2).  A linear
combination with coefficients `exp(o(N^u))` is then bounded by

```text
exp(-N^u+o(N^u)) + exp(o(N^u)),                     (3.3)
```

which is merely `exp(o(N^u))`.  The negative exponent is lost.  An upper
height bound is not a propagation theorem.

This also explains why a two-constants or Phragmen--Lindelof argument does
not suffice.  Its conclusion has the schematic form

```text
log|f(target)| <= omega log epsilon +(1-omega)log M. (3.4)
```

For a target whose distance from the observed disk tends to infinity in
units of `r`, the relevant harmonic measure `omega` is not `1-o(1)`.
Although `log M=o(N^u)`, (3.4) then retains only `-omega N^u`, not the
required `-N^u+o(N^u)`.

## 4. Audit of the named analytic tools

### 4.1 Turan--Nazarov

Without using the integral spacing, the restriction has confluent order

```text
R=(A+1)(B+1)=N^(9/5+o(1)),                           (4.1)
```

and the standard local estimate loses

```text
(R-1)log(CA/r)=N^(9/5+o(1))>N^(27/20).              (4.2)
```

The period-cell decomposition is the exact benefit of integral spacing.
It reduces cell translation to degree `A`, but it does not manufacture the
missing `A-r` cell observations.

Primary reference: F. L. Nazarov, *Local estimates for exponential
polynomials and their applications to inequalities of the uncertainty
principle type*, Algebra i Analiz 5:4 (1993), 3--66; English translation,
St. Petersburg Math. J. 5:4 (1994), 663--717.

### 4.2 Carlson and Cartwright

Carlson-type uniqueness uses an infinite sampling sequence together with a
strict exponential-type condition.  Here the known small data occupy a
finite interval, the type grows like `B`, and the polynomial multiplicity
grows like `A`.  Qualitative uniqueness of a fixed entire function gives no
uniform `exp(-N^u)` continuation constant.

Cartwright theory controls global zero density and indicator growth for
entire functions of exponential type.  It likewise does not convert a
single finite interval of smallness into near-isometric propagation across
a gap of length `Theta(A)`.

### 4.3 Paley--Wiener and Logvinenko--Sereda

As a function of `y`, (1.1) is the Fourier transform of the compactly
supported distribution

```text
sum_(j=0)^B sum_(a=0)^A gamma_(a,j) delta_j^(a).     (4.3)
```

The support lies in `[0,B]`, but its distribution order is `A`.  The usual
Paley--Wiener `L^2` theorem does not turn (4.3) into an `L^2` bandlimited
function with constants independent of `A`.

Logvinenko--Sereda controls a bandlimited function from a *thick* set: every
interval of a fixed length must contain a fixed proportion of observations.
The central Roy interval is not thick in `[-CA,CA]`; it leaves gaps of order
`A`.  Windowing (4.3) into `L^2` introduces derivative/window costs and does
not restore thickness.  Thus the theorem's hypothesis, rather than merely
its constant, fails.

For a modern statement with explicit dependence on thickness and spectral
width, see M. Egidi et al., *A Logvinenko--Sereda theorem for vector-valued
functions and application to control theory*,
<https://arxiv.org/abs/2401.09159>.

### 4.4 Integer coefficients are invisible to homogeneous analytic bounds

Remez, three-lines, Cartwright, and Paley--Wiener estimates are homogeneous
under `f->lambda f`.  They depend on order, type, geometry, or norms, not on
the fact that the pre-evaluation coefficient vector lies in `Z^R`.  To use
integrality one needs a lower bound for the evaluated lattice's distance
from the relevant analytic near-kernel.  No named analytic theorem supplies
that lower bound.

## 5. Why the ordinary product formula and p-adic extrapolation do not apply

At a root-of-unity rotation, put

```text
alpha=3 zeta_M^a,       z_(a,ell)=L+i(theta+2 pi ell).
```

Then `exp(z_(a,ell))=alpha`, so `z_(a,ell)` is one branch of `log alpha`,
and (0.5) is a polynomial in one logarithm over `Q(zeta_M)`.  This corrects
the coarser description as an arbitrary polynomial in two independent
periods.  Nevertheless the value is not algebraic, so its archimedean
absolute value still cannot be paired directly with ordinary
nonarchimedean absolute values by the algebraic product formula.

There is also no literal p-adic copy of the complex branch orbit.  The
complex exponential has kernel `2 pi i Z`; the p-adic exponential is
injective on its convergence disk, so its local kernel is zero.  In
Fontaine's period rings the Tate period has a p-adic comparison avatar, but
it is not an algebraic scalar carrying the usual number-field product
formula.  Using it would require a separately proved adelic period norm
inequality.

At the fixed central logarithm, the effective one-log transcendence measure
audited in
`T4-LOG3-POLYNOMIAL-TRANSCENDENCE-MEASURE-ROY-BUDGET-AUDIT.md` costs

```text
N^(18/5+o(1)),                                       (5.2)
```

against the available `N^(27/20)`.  A natural attempt for rational angles is
to take a norm from `Q(zeta_M)`.  For prime `M asymp B`, its degree has
exponent `3/5`; even an optimistically uniform one-log estimate for the norm
polynomial has degree exponent `9/5` and cost exponent `27/5`.  In reality
the known constants also vary with the growing algebraic number, field and
chosen branches.  Thus the corrected one-log formulation remains
supercritical without invoking a circular two-period independence claim.

The p-adic Hermite-interpolation theory does give sharp zero and coefficient
bounds for genuinely p-adic exponential polynomials, but its hypotheses
require p-adic frequencies inside the exponential convergence disk.  It
does not transport the complex monodromy points `2 pi i ell`.  See A. J.
van der Poorten, *Hermite interpolation and p-adic exponential
polynomials*, J. Austral. Math. Soc. 22 (1976), 12--26,
<https://doi.org/10.1017/S144678870001332X>.

## 6. Former interface and its same-object refutation

The initially proposed closing theorem was the following.

> **ArithmeticPeriodCellObservability.**  For the same integral
> Waldschmidt--Roy polynomial `P_N`, assume the complete Roy disk/grid bound
> at radius `r=N^(s_1+o(1))`.  Then, uniformly for all Fourier angles used by
> the Euler selector and all centered integers `|ell|<=C A`,
> ```text
> |P_N(L+i(theta+2 pi ell),3exp(i theta))|
>       <=exp(-N^u+o(N^u)).                          (6.1)
> ```

It would have been enough to prove (6.1) for the `A+1` samples appearing in
the exact periodic interpolation.  However, it cannot hold uniformly over
the Fourier phase packet.  For the same nonzero Waldschmidt polynomial,
Parseval applied to its highest nonzero Z-coefficient row selects a phase
whose leading coefficient has modulus at least one.  Finite differences
then force a later cell to have modulus at least `k! pi^k`, while the disk
prefix is exponentially small.  Thus (6.1) is contradicted by the actual
Roy object, including its full real grid and D-jet constraints.

The three formerly proposed inputs remain informative only after weakening
the target to a signed/exterior combination or to a phase-specific object:

1. An adelic comparison norm for the mixed Kummer/Tate period-cell vector,
   with total finite and metric charge `o(N^u)` and a product formula on the
   same nonzero quotient.
2. A lattice-restricted observability lower bound separating
   `Z^(A+1)(B+1)` from the long-orbit near-kernel at cost `o(N^u)`.
3. A two-period transcendence measure for the exact quotient selected by
   the relation, strong enough at degrees `(A,B)` and height `exp(N)`.

Standard analytic continuation proves none of these.  A surviving theorem
must not imply scalar smallness of the complete long branch packet; it must
either recover Euler information locally or pair the forced escaping cell
with an independently owned finite-place/exterior gain.

## 7. Reproduction

Run

```text
python computations/check_t4_arithmetic_long_imaginary_orbit_propagation.py
```

The checker verifies the chosen-tuple exponents, the chamber-wide
implications `s_1<t_0` and `u<t_0+t_1` on exact rational samples, the exact
period-cell polynomial identity, the `A+1` cell-rank requirement, and the
subcritical unsigned height ceiling.
