# T4 exact-order critical-collar selection audit

## 0. Verdict

Let `G_short` be the actual family of individually Waldschmidt--Roy-small
affine-box differences, let

```text
S_short=span_Q G_short,
nu_min=min_(0!=P in S_short) ord_0 P(z,e^z),
```

and use the active disk estimate

```text
sup_(|z|<=R)|P(z,e^z)|<=exp(-U+O(1)).                (0.1)
```

There are two different proposed targets.

1. `nu_min=T_cons+O(r/polylog N)`, where
   `T_cons=floor(U/(2 log U))`.
2. `nu_min=O(U/log U)` with an unspecified constant.

The first target is **false**.  Cauchy integrality forces every short
generator, and hence the whole short span, to vanish through

```text
T_forced(epsilon)
 =floor((1-epsilon)U/log(U/R)),                      (0.2)
```

for every fixed `epsilon>0`.  On the active schedule

```text
U=N^(27/20+o(1)),       R=N^(33/50+o(1)),
r=N^(3/5+o(1)),                                        (0.3)
```

one has

```text
T_forced(epsilon)-T_cons=Theta(U/log N)>>r.          (0.4)
```

Thus no exact-order member exists in the requested conservative narrow
collar, even before height or affine-box selection is considered.

For the second target the strongest current unconditional interval is

```text
T_forced(epsilon)<=nu_min<=C_short,
C_short=N^(17/10+o(1)).                              (0.5)
```

The upper bound can be attained by one of the original individual short
generators; no large rational combination is needed.  Existing dimension,
affine-box, successive-minimum, filtered Siegel, and determinant information
does **not** improve `C_short` to `O(U/log U)`.

The exact missing assertion is any one of the following equivalent forms
for `M=O(U/log U)` anchored beyond the forced collar:

```text
S_short not subset Lambda_(M+1);                    (0.6)
some origin jet j_k, k<=M, is nonconstant on the
selected affine fibre;                              (0.7)
the Roy body meets a nonzero adjacent-jet affine coset
at some level k<=M.                                  (0.8)
```

Condition (0.8) is an inhomogeneous extension/covering statement.  A
filtered Siegel lemma controls the homogeneous kernel `Lambda_(k+1)`, not a
nonzero coset in `Lambda_k/Lambda_(k+1)`.  Its exact metric obstruction is
the same Christoffel plus integral extension distance already isolated for
short exact-order seeds.

The bound `nu_min<=C_short` is sharp for every item of presently used
linear information.  A coordinate affine-box model has optimal fibre size
and dimension, all within-box differences individually small, and first
varying jet exactly `C_short`.  A slope model can simultaneously have
`n-C_short` unit short directions and an arbitrarily large total determinant;
the omitted `C_short` directions absorb every determinant cost.  These are
not claimed to be literal active Roy counterexamples; they prove that the
named tools cannot establish the critical-collar selection without a new
same-object jet-distribution theorem.

```text
EXACT ORDER IN T_cons+O(r/polylog):                 FALSE
FORCED ZERO DEPTH T_forced(epsilon):                PROVED
T_forced-T_cons >> r:                               PROVED
MINIMUM ORDER ACHIEVED BY A RAW SHORT GENERATOR:    PROVED
UNCONDITIONAL UPPER BOUND nu_min<=C_short:          PROVED
DIMENSION/ECT IMPROVES C_short TO O(U/log U):       FALSE
HOMOGENEOUS FILTERED SIEGEL GIVES NONZERO GRADED COSSET: FALSE
AFFINE-FIBRE BOUNDARY-JET VARIATION:                OPEN
ROY CONSTRAINED EXACT-ORDER EXTENSION:              OPEN
nu_min=O(U/log U):                                  OPEN
SCHANUEL ENDPOINT:                                  OPEN
```

## 1. The conservative narrow collar is empty

For every integral short polynomial `P`, put `f_P(z)=P(z,e^z)`.  Then

```text
f_P^(k)(0)=(D^kP)(0,1) in Z.                         (1.1)
```

Cauchy's inequality gives

```text
log |f_P^(k)(0)|
 <=log(k!)-k log R-U+O(1).                           (1.2)
```

Let

```text
k<=(1-epsilon)U/log(U/R).                            (1.3)
```

Stirling's formula, uniformly in this range, yields

```text
log(k!)-k log R
 =k log(k/R)-k+O(log k)
 <=(1-epsilon/2)U                                    (1.4)
```

for all sufficiently large `N`.  Hence (1.2) is negative and the integer
in (1.1) is zero.  This proves (0.2).

At the active powers,

```text
log U=(27/20+o(1))log N,
log(U/R)=(69/100+o(1))log N.                         (1.5)
```

Therefore

```text
T_cons=(10/27+o(1)) U/log N,
T_forced(epsilon)=((100/69)(1-epsilon)+o(1))U/log N. (1.6)
```

For, say, `epsilon=1/4`, the second leading constant is `25/23`, still
strictly larger than `10/27`.  The gap has power `27/20`, up to a logarithm,
whereas `r` has power `3/5`.  This proves (0.4), including after division of
`r` by any polylogarithm.

The use of a fixed factor or polynomial loss in (0.1) changes only the
`O(log N)` term and does not affect the conclusion.  Thus moving from
`T_cons` by `O(r)` cannot reach the first possibly nonzero jet.

## 2. The exact minimum-order theorem for a generated short space

Let `g_1,...,g_m` be any spanning family of nonzero exponential
polynomials and set

```text
nu=min_(0!=P in span_Q(g_i)) ord_0 P.                (2.1)
```

Every `g_i` has order at least `nu`.  If all had order at least `nu+1`,
their span would lie in `Lambda_(nu+1)`, contradicting the definition.
Therefore

```text
nu=min_i ord_0 g_i.                                  (2.2)
```

In particular, rational linear combinations can cancel leading jets and
**raise** the order, but can never create an order below the minimum order
of the generators.  The least order is achieved by one original
individually bounded affine-box difference.  There is no coefficient-height
loss in selecting it.

Let `n=(A+1)(B+1)` and suppose

```text
dim S_short>=n-C_short.                              (2.3)
```

The first `n` origin derivative rows form an invertible confluent
Vandermonde matrix, so `dim Lambda_k=n-k`.  Since
`S_short subset Lambda_nu`,

```text
n-C_short<=dim S_short<=n-nu,
nu<=C_short.                                         (2.4)
```

Combining Sections 1--2 proves (0.5).  ECT supplies eventual injectivity of
the full flag and is exactly what justifies `dim Lambda_k=n-k`; it gives no
better location for the first pivot of a particular large subspace.

## 3. Affine-fibre interpretation

Let `A_c` be the coefficient points retained in one selected value box, and
let `S_c=span_Q(A_c-A_c)`.  A jet functional `j_k` vanishes on `S_c` if and
only if it is constant on `A_c`.  Consequently

```text
nu_min(S_c)
 =min{k:j_k is nonconstant on A_c}.                  (3.1)
```

If several boxes are used and only within-box differences are retained,
the same formula holds with "nonconstant on at least one retained fibre."
Thus critical-collar exact-order selection is a fixed-projection
anti-concentration theorem for one occupied affine fibre.

The ordinary box proof supplies only

```text
|A_c|>=total_points/number_of_boxes,
dim aff(A_c)>=n-C_short.                             (3.2)
```

It does not say which coordinate or jet directions occur in the affine
span.  The sharp coordinate model colours `{0,...,X}^n` by its first
`C_short` coordinates.  Every fibre has exactly `(X+1)^(n-C_short)` points
and affine dimension `n-C_short`, while its first varying coordinate is
`C_short`.  Taking all fibres does not change the span of within-fibre
differences.  This realizes equality in (2.4) and (3.2).

To improve (2.4), one needs a theorem that the actual analytic box map
cannot encode all origin jets through a critical-scale `M`, or a theorem
constructing Roy-small cross-box differences whose first varying jet lies
before `M`.  Neither follows from point count or affine dimension.

## 4. Why filtered Siegel and successive minima stop

Fix one level `k` and write

```text
F_k=Lambda_k,Z,
F_(k+1)=ker(j_k|F_k),
G_k=F_k/F_(k+1).                                     (4.1)
```

The quotient `G_k` has rank one when `k<n`.  Bombieri--Vaaler or a filtered
Siegel lemma can produce many short vectors in the homogeneous lattice
`F_(k+1)`.  Exact order `k` asks for a short point in a **nonzero affine
coset** of `F_(k+1)` inside `F_k`.

Let `a_k Z=j_k(F_k)`, let `Pi_k` be the orthogonal projector to
`ker_R J_k`, and put

```text
kappa_k=j_k Pi_k j_k^t.
```

The least-norm real lift of the primitive class has squared norm

```text
a_k^2/kappa_k.                                       (4.2)
```

If `delta_k` is its distance to the integral lift torsor, the shortest
integral exact-order seed has the exact norm

```text
H_k^2=a_k^2/kappa_k+delta_k^2.                       (4.3)
```

For the actual Roy body, (4.3) must be replaced by the analogous anisotropic
constrained lift gauge including all analytic rows.  Average slopes,
determinant, or short homogeneous directions do not bound `delta_k`.

The Fibonacci Bezout family gives an exact finite obstruction.  After
adding arbitrarily many unused coordinate directions, one obtains as many
unit homogeneous directions as desired while the shortest representative
of the nonzero quotient class grows like a Fibonacci number.  Hence neither
near-full short rank nor a product bound for homogeneous minima proves a
critical exact-order seed.

## 5. Determinant information cannot locate the first pivot

Consider a flagged Euclidean lattice with `C` long coordinate directions
followed by `n-C` unit directions, and take the short space to be the span
of the unit directions.  Its first pivot is exactly `C`.  The lengths of
the omitted `C` directions may be chosen arbitrarily, so the full
determinant, average slope, and last uncontrolled minima can match any
prescribed large ledger without altering the short space.

This model is the metric counterpart of the affine-fibre colouring in
Section 3.  It explains why a covolume lower bound for a deep origin kernel
does not suffice.  The `C-k` directions outside an `(n-C)`-dimensional short
space can absorb all of that covolume.  A useful theorem must control a
maximum projected slope, an affine extension distance, or a fixed jet
projection, not the determinant alone.

Counting lattice points by `volume/covolume` has the same boundary problem.
A rank-`n-C` coordinate slice contains `(2H+1)^(n-C)` points independently
of how large the complementary covolume is.  The boundary term is precisely
the possible exceptional short subspace and cannot be dropped in this
anisotropic regime.

## 6. Exact next theorem

Let `B_N=O(1)` be a uniform constant for which the right side of (0.1)
is at most `exp(-U+B_N)`, and define the last Cauchy-forced index

```text
K_C=max{k:log(k!)-k log R-U+B_N<0}.                 (6.1)
```

The transition equation and Stirling give

```text
K_C=U/W(U/(eR))+O(1)
   =(100/69+o(1))U/log N.                            (6.2)
```

Here `W` is Lambert's function.  In particular, a fixed-epsilon lower
bound `T_forced(epsilon)` is still macroscopically inside the forced-zero
region and must not be used as the critical anchor.  The smallest useful
new statement is

```text
CriticalCollarJetEscape:
  for some w=O(r polylog N),
  rank(J_[K_C+1,K_C+1+w)|S_short)>=1.                (6.3)
```

Iterating a rank version of (6.3) could supply the cyclic or multiseed
packet.  Equivalent supplier forms are:

```text
AffineFibreJetVariation:
  one occupied analytic fibre has nonconstant j_k for k<=T_edge+w;

ConstrainedExactOrderLift:
  the actual Roy body meets a nonzero class of G_k for some such k;

FilteredMaximumSlope:
  the corresponding integral extension distance and analytic quotient
  norm put one primitive lift inside the Roy body.
```

No present theorem proves these statements.  They are strictly stronger
than the homogeneous multivector Waldschmidt theorem but much weaker than
random general position of the entire short space.

## 7. Reproducibility

Run

```powershell
python schanuel-analysis/computations/check_t4_exact_order_critical_collar_selection.py
```

The checker verifies the active Cauchy collar, its separation from
`T_cons`, the discrete Cauchy sign-change and its Lambert-W location, the
minimum-order generator identity, the sharp affine-fibre model, the sharp
flagged-slope model, and the Fibonacci affine-extension obstruction using
only small exact matrices and scalar asymptotic tests.
