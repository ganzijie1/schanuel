# T4 stable top-conormal affine-slice audit

Date: 2026-11-27

## 0. Verdict

The Waldschmidt affine-box construction cannot presently be modified by
simply appending

```text
tau(P)=1
```

or by deleting the ideal `(W-3)`.  The first condition can be arithmetically
inconsistent.  On the saturated origin lattice `Lambda`, write

```text
tau=c_tau g,             g(Lambda)=Z.                  (0.1)
```

Then `tau(P)=1` has an integral solution only when `c_tau=1`.  In the exact
sample `(A,B,T,c)=(2,3,8,3)`, `c_tau=4`.  The correctly normalized affine
condition is therefore `g(P)=1`.

Primitivity proves that this affine lattice is nonempty, but gives no point
inside the coefficient cube of logarithmic radius `Delta`, much less inside
the exponentially thin analytic strips.  Selecting the slice first and
applying the box lemma only gives differences with `g=0`; translating by one
Bezout point changes the problem into an inhomogeneous covering problem.
Its height is governed by the augmented lattice `[O;g]`, not by the
homogeneous Siegel determinant for `ker O`.

There is also a sharp entropy obstruction to excluding the return-zero ideal
by the same largest-cell argument.  If `H=exp(Delta)`, the optimistic
condition needed to stop one analytic cell from lying wholly in a
codimension-`r` exceptional lattice is

```text
r Delta > log B_box.                                  (0.2)
```

For `(W-3)` inside the origin lattice, `r=A+1`; at the active tuple,

```text
(A+1)Delta: exponent 1+t0 = 11/5,
log B_box: exponent 2u = 27/10,
deficit: 1/2.                                          (0.3)
```

For the scalar hyperplane `ker g`, the left exponent is only `1`.  Thus even
the weaker request `P notin (W-3)` is not forced by current box entropy, and
it would still not imply `tau(P)!=0` because nonzero returns can lie in the
conormal kernel.

The exact Farkas/polar alternative makes the missing input explicit.  If
`A_an` is the realified analytic-row matrix, `|A_an x|_infinity<=epsilon`,
`|x|_infinity<=H`, and

```text
g=A_an^t y+r,
```

then every `g(x)=1` point obeys

```text
1 <= ||y||_1 epsilon + H ||r||_1.                     (0.4)
```

Hence affine survival requires a quantitative separation of `g` from the
analytic polar row span at resolution `(epsilon,H)`.  The current Smith
order, conormal divisibility, and homogeneous short-space rank provide no
such separation.

```text
LITERAL_TAU_EQUALS_ONE_AFFINE_SLICE:                 MAY_BE_EMPTY
PRIMITIVE_G_EQUALS_ONE_AFFINE_SLICE:                 NONEMPTY_ABSTRACTLY
PRIMITIVITY_GIVES_ROY_HEIGHT_BOUND:                  FALSE
HOMOGENEOUS_AFFINE_BOX_DIFFERENCES_ON_G_EQUALS_ONE: G_EQUALS_ZERO
W_MINUS_3_IDEAL_CODIMENSION_IN_ACTIVE_ORIGIN_SPACE: A_PLUS_ONE
IDEAL_EXCLUSION_ENTROPY_CONDITION:                   (A_PLUS_ONE)DELTA_GT_LOG_BBOX
ACTIVE_IDEAL_EXCLUSION_EXPONENT_GAP:                 MINUS_ONE_HALF
EXACT_CONORMAL_ROW_SUBCRITICAL_HEIGHT:               NOT_PROVED
AFFINE_FARKAS_POLAR_SEPARATION:                      NOT_SUPPLIED
STABLE_TOP_CONORMAL_SHORTBODY_SURVIVAL:              OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. The only legitimate unit slice

Let `K_0:Z^d -> Lambda` be a saturated basis, let `a` be the primitive
truncated-log target row, and let `m` be its certified target modulus.  Put

```text
tau=(a R_3 K_0)/m in Z^(1xd),
c_tau=gcd(tau_1,...,tau_d),
g=tau/c_tau.                                          (1.1)
```

Then `g` is primitive, so Bezout gives some `z in Z^d` with `g z=1`.
However,

```text
tau z in c_tau Z.                                     (1.2)
```

Consequently a literal prescription `tau(P)=1` is invalid unless the source
content has first been proved to be one.  At `(2,3,8,3)` the checker finds

```text
a=(315,3996,-17920),    m=16,    c_tau=4.             (1.3)
```

The primitive source row in the computed saturated basis begins

```text
g=(-103,87156,229813368,1670967194287).               (1.4)
```

It is primitive but has no unit coordinate.  One exact Bezout point is
`z=(-33847,-40,0,0)`, and its corresponding coefficient polynomial has
sup norm `1648416`.  This finite value is not an asymptotic lower bound; it
is a concrete warning that `g` primitive and `g=1` inside a prescribed
coefficient box are different statements.

In invariant terms, solving

```text
O P=0,       g(P)=1                                  (1.5)
```

is an inhomogeneous lattice problem.  Bounds for a basis of `ker O`, or for
many points in a centrally symmetric short body, do not bound the covering
radius of the nonzero coset in (1.5).  A bound obtained from Hermite or Smith
normal form charges maximal minors of the augmented matrix and is exactly
the missing affine determinant.

## 2. Why preselecting the affine slice does not repair the box proof

Let `C=[0,H]^d intersect Lambda` and let the analytic partition have
`B_box` cells.  The original proof chooses two points in one cell and takes
their difference.  If one starts instead from

```text
C_1={x in C:g(x)=1},                                  (2.1)
```

then any two points in `C_1` differ by a vector in `ker g`.  Thus the same
argument produces precisely the wrong output:

```text
x_1,x_2 in C_1  =>  g(x_1-x_2)=0.                    (2.2)
```

Keeping one point rather than a difference does not help.  The occupied
cell is arbitrary; the box proof only controls its diameter, not its
distance from the zero analytic cell.  If `x_0` is a Bezout point, writing
`x=x_0+y` asks for

```text
g(y)=0,       A_an y approximately -A_an x_0.         (2.3)
```

This is inhomogeneous simultaneous approximation.  Homogeneous Minkowski,
Bombieri--Vaaler, and the multivector fibre estimate control the target
zero, not the target in (2.3).

The same issue appears if one adds a finite residue to the partition.
Two points in the same analytic cell but different residues are forced only
when the residue quotient has more entropy than the analytic partition.
At one fixed level, even optimistically,

```text
log q = N^(u+o(1)),       log B_box=N^(2u+o(1)),       (2.4)
```

so this route also fails.

## 3. Excluding the return-zero ideal by counting

Set

```text
I_3=(W-3) Z[Z,W],       I_3 cap Lambda subset Lambda. (3.1)
```

Under the active full-return-rank condition `T<=B(A+1)`, evaluation at
`W=3` has rank `A+1` on `Lambda`.  Therefore

```text
codim_Lambda(I_3 cap Lambda)=A+1.                     (3.2)
```

This is visible already at `(A,B,T)=(2,3,8)`: `Lambda` has rank four and
the image of the `(W-3)` origin-kernel family has rank one.

Suppose, optimistically, that lattice contents cost nothing.  A rank
`d-r` affine exceptional slice meets a coefficient cube in at most order
`H^(d-r)` points.  The largest analytic cell is only guaranteed order
`H^d/B_box` points.  To force that cell to escape the exceptional slice one
needs

```text
H^d/B_box > H^(d-r),
equivalently r Delta > log B_box.                     (3.3)
```

The Waldschmidt count has `log B_box=O(U^2)` and the active parameters are

```text
t0=6/5, t1=3/5, u=27/20, Delta=N.                     (3.4)
```

With `r=A+1=N^(t0+o(1))`, (3.3) would require

```text
1+t0>2u.                                              (3.5)
```

But `1+t0=11/5` and `2u=27/10`; the failure margin is exactly `1/2`.
Lattice determinants and boundary losses can only worsen this optimistic
comparison.  For the single conormal hyperplane `ker g`, (3.3) would require
`Delta>U^2`, which fails by exponent `17/10`.

Deleting `(W-3)` from the initial cube by hand also does not create a
convex or additive set to which the difference argument applies: the
difference of two points outside an ideal may lie inside it.

## 4. Origin jets and coefficient height

The origin equations have rank

```text
T=N^(u+o(1))=N^(27/20+o(1)),                         (4.1)
```

below the coefficient dimension `N^(t0+t1)=N^(9/5)`.  This leaves many
homogeneous variables but says nothing about the affine covering radius.

There are two different conormal heights.  Before primitive cancellation,
the explicit cleared truncated-log row uses

```text
M_T=lcm(1,...,T-1)^A.
```

The elementary bound gives

```text
log ||a_raw|| = O(A T),                              (4.2)
```

whose exponent is `t0+u=51/20`.  Reduction modulo the certified modulus can
give a representative with logarithmic height `O(T)`, but that represents
a finite character.  It cannot be substituted into the exact equation
`g(P)=1`.  Primitive gcd cancellation may improve (4.2), but no current
theorem proves an exact source representative of logarithmic height
`o(U)` or an affine preimage of height `exp(Delta)`.

Thus adding the conormal equation to the Siegel system is not a free
rank-one condition.  Its coefficient and augmented-minor costs must be
owned explicitly.

## 5. Exact Farkas/polar obstruction

Realify all complex analytic forms and write their matrix as `A_an`.  For
any real vectors `y,r` with

```text
g=A_an^t y+r,                                         (5.1)
```

every vector satisfying `g(x)=1`, `||x||_infinity<=H`, and
`||A_an x||_infinity<=epsilon` obeys

```text
1 = y dot A_an x + r dot x
  <= ||y||_1 epsilon + H ||r||_1.                    (5.2)
```

Therefore the affine slice is impossible whenever the right side is below
one.  Conversely, a quantitative real separation theorem must rule out all
such low-cost decompositions before an inhomogeneous construction can
start; integrality then adds the affine covering-radius problem.

At Roy scale `epsilon=exp(-U)`.  A dual representation with
`||y||_1<exp(U-o(U))` and `H||r||_1=o(1)` blocks `g=1`.  Existing
transference results merely locate short polar vectors; they do not prove
the required separation of this specific conormal from the polar body.

This is the precise alternative behind the entropy failure: concentration
of occupied cells in `ker g` is the primal statement, and a cheap polar
approximation to `g` is its dual statement.

## 6. Minimal positive replacement

A successful modification needs substantially more than an extra equation
in the old box lemma.  One sufficient interface is

```text
AffineConormalRoySelection(N):
  primitive_read       g_N in Hom(Lambda_N,Z);
  affine_nonemptiness  P_N in Lambda_N, g_N(P_N)=1;
  coefficient_height  log H(P_N)<=Delta_N+o(Delta_N);
  analytic_smallness  ||A_an,N P_N||<=exp(-U_N+o(U_N));
  polar_separation     quantitative exclusion of (5.1)-(5.2);
  augmented_content    all minors/covering-radius costs charged once.
```

A weaker return-escape theorem would have to beat (3.3) by using special
correlation of the actual exponential rows with evaluation at `W=3`; raw
dimension and entropy cannot do it.  Even that weaker theorem must then be
strengthened from nonzero return to nonzero conormal read.

No such theorem is currently available.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_stable_top_conormal_affine_slice.py
```

The checker verifies the exact source content, the primitive unit slice and
an explicit Bezout point, the `(W-3)` codimension inside the origin lattice,
the Farkas inequality on exact rational data, and every active exponent in
the entropy and height ledger.
