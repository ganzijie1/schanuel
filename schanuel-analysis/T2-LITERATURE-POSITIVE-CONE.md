# T2 positive-cone literature audit: what the classical theorems do and do not prove

> **Scope correction (2026-11-25).**  The matrix family audited below was
> built from a mode step whose cross-ratio indices were shifted: it used
> `Delta_e^(-1)Delta_(e+1)` where the raw local solve requires
> `Delta_(e-2)^(-1)Delta_(e-1)`.  The theorem-hypothesis checklist remains a
> valid methodology asset, but every numerical minor count and every spectral
> conclusion below applies only to that misindexed auxiliary family until the
> corrected transfer is recomputed.  None of them may be cited as a T2 result.

Date: 2026-11-25

## 1. Object to which a theorem would have to apply

After the graph and color gauges in `T2-MODE-CROSSRATIO-PENCIL.md`, one full
regular step is

```text
F_(j,e)=diag(((j+1)/j)^w) M_e,
```

and the first viable positive object is the coupled two-step matrix

```text
P_(j,e)=F_(j+1,e-2) F_(j,e).                         (1)
```

The exact bounded computation found fixed sign vectors

```text
l=(-,+,+,-,+,-,+,-,-,-),
r=(+,+,+,+,+,+,+,+,+,-)
```

such that

```text
A_(j,e)=diag(l) P_(j,e) diag(r)                       (2)
```

is entrywise positive on the tested range.  Notice that `l != r`: (2) is a
map from one signed orthant to another, not a conjugation preserving one
orthant.

More importantly, the determinant chain does not propagate vectors.  Before
the central defect it propagates a four-plane, and afterwards a two-plane.
If `p_k(V)` is the Plucker vector of a `k`-plane, then

```text
p_k(PV)=C_k(P) p_k(V),                               (3)
```

where `C_k(P)` is the `k`th multiplicative compound.  Thus the relevant
positivity tests are on `C_4(P)` and `C_2(P)`, followed by positivity against
the bottom dual two-plane.  Entrywise positivity of `P` is only the `k=1`
test.

## 2. Theorems with directly checkable hypotheses

### 2.1 Perron--Frobenius and invariant proper cones

For a matrix preserving a proper closed pointed solid cone, its spectral
radius must be a nonnegative real eigenvalue.  Vandergraft gives the finite
dimensional converse criterion: a real matrix has an invariant proper cone
exactly when its spectral radius is an eigenvalue and the largest Jordan
degree at that eigenvalue is at least the Jordan degree of every eigenvalue
of the same modulus.  The original source is
[Vandergraft, *Spectral Properties of Matrices which have Invariant Cones*,
SIAM J. Appl. Math. 16 (1968), 1208--1222](https://doi.org/10.1137/0116101).

**Exact match.**  The one-step mode matrix `M_e` has unique spectral-radius
eigenvalue `-5-2 sqrt(6)`.  Its spectral radius `5+2 sqrt(6)` is not an
eigenvalue.  Therefore no change of basis can make `M_e` preserve a proper
cone.  This is a coordinate-free exclusion, stronger than failure of an
entrywise sign gauge.

**Exact non-match.**  A positive dominant eigenvalue of each sampled
two-step matrix would only give some cone for each individual matrix.  It
does not give one parameter-uniform cone, does not put the cap plane in that
cone, and does not put the bottom covector in the interior of its dual.
Vandergraft therefore cannot close the chain without a separate common-cone
construction.

### 2.2 Birkhoff--Hopf contraction

If a positive linear map sends a proper cone into a subset of finite Hilbert
projective diameter `Delta`, then its projective contraction coefficient is
at most `tanh(Delta/4)`.  See
[Birkhoff, *Extensions of Jentzsch's Theorem*, Trans. AMS 85 (1957),
219--227](https://www.ams.org/tran/1957-085-01/S0002-9947-1957-0087058-6/S0002-9947-1957-0087058-6.pdf).

For a positive matrix on the ordinary orthant this gives an explicit
cross-ratio diameter and strict projective contraction.

**Exact match.**  If one proves alternating cones `K_0(j,e),K_1(j,e)` with

```text
P_(j,e) K_0(j,e) subset int K_1(j,e),
K_1(j,e)=K_0(j+2,e-4),                               (4)
```

and obtains a uniform finite projective diameter, then the entire regular
chain contracts and cannot hit a dual boundary hyperplane.

**Current failure.**  Equation (2) only proves

```text
P_(j,e)(diag(r) R_+^10) subset diag(l) R_+^10.
```

Because `l != r`, the target is not the domain cone for the next two-step
map.  Moreover, (3) requires a cone in an exterior power.  Birkhoff supplies
the contraction after these cone inclusions are proved; it does not supply
the inclusions.

### 2.3 Compound matrices and the exact Grassmann criterion

Cauchy--Binet is the multiplicativity statement

```text
C_k(AB)=C_k(A) C_k(B).                               (5)
```

An authoritative matrix-analysis reference is Horn--Johnson,
[*Matrix Analysis*, 2nd ed., Section 0.8](https://www.cambridge.org/highereducation/books/matrix-analysis/17F2A4CCBD1F7A4D98A7C3D0E3A33127).
For total nonnegativity and bidiagonal factorizations see Fallat--Johnson,
[*Totally Nonnegative Matrices*](https://press.princeton.edu/books/ebook/9781400839018/totally-nonnegative-matrices-pdf).

Let `Gr_>=0(k,10)` be the cone of `k`-planes whose nonzero Plucker
coordinates have one common sign.  Directly from (3), a sufficient condition
for `P` to preserve this Grassmann cone is

```text
C_k(P) >= 0 entrywise.                               (6)
```

It is also necessary if preservation is required on every coordinate
`k`-plane, since their Plucker vectors are the coordinate rays.

**Exact implication for T2.**  One needs only order `k=4` before the defect
and order `k=2` afterwards; total positivity of all orders would be much
stronger than necessary.  Conversely, factoring the 100 entries of (1)
proves only order one and cannot replace the compound tests.

### 2.4 Gantmacher--Krein oscillatory matrices

A square matrix is oscillatory when it is totally nonnegative and some power
is strictly totally positive.  The Gantmacher--Krein theorem then gives
positive simple eigenvalues and the prescribed sign-variation pattern of
the eigenvectors.  A modern precise statement is Pinkus,
[*Totally Positive Matrices*, Definition 5.1 and Theorem 5.3](https://doi.org/10.1017/CBO9780511691713.006);
the original monograph is Gantmacher--Krein,
[*Oscillation Matrices and Kernels and Small Vibrations of Mechanical
Systems*](https://books.google.com/books/about/Oscillation_Matrices_and_Kernels_and_Sma.html?id=_r4jDwAAQBAJ).

**Current non-match.**  Entrywise positivity is not total nonnegativity.
The exact sample audit in Section 3 shows that the sign-normalized two-step
matrix already has both signs among its second minors.  It is therefore not
TN, hence not oscillatory.  The Gantmacher--Krein spectral and
variation-diminishing conclusions cannot be invoked for the full ten-state
two-step matrix.

### 2.5 Strict sign regularity and variation diminution

For a strictly sign-regular matrix, all nonzero minors of each fixed order
have a prescribed common sign.  The classical Schoenberg--Whitney theory
turns these compound-sign conditions into variation-diminishing statements.
See the original paper
[Schoenberg--Whitney, *A theorem on polygons in n dimensions with
applications to variation-diminishing and cyclic variation-diminishing
linear transformations* (1951)](https://www.numdam.org/item/CM_1951__9__141_0/)
and Pinkus,
[*Totally Positive Matrices*, Chapter 3](https://www.cambridge.org/core/books/totally-positive-matrices/variation-diminishing/1607BA5024D99C54E16808AE69E3F21F).

**Possible exact use.**  An `SR_4` statement for the pre-defect maps and an
`SR_2` statement for the post-defect maps would provide the needed exterior
orthants even without proving total positivity in every order.

**Current non-match.**  After the order-one sign gauge has been fixed by
strict entrywise positivity, the second minors have mixed signs.  Therefore
the sampled family is not `SR_2` in that gauge.  Ordinary variation
diminution is not the missing theorem; a narrower cone tied to the actual
orbit is required.

### 2.6 Totally nonnegative Grassmannians and sign variation

For `V in Gr(k,n)`, total nonnegativity means that all nonzero Plucker
coordinates have one sign.  Gantmacher--Krein and Schoenberg--Whitney's
intrinsic criterion says equivalently that every nonzero vector in `V` has
at most `k-1` sign changes.  Karp gives the modern Grassmannian and oriented
matroid formulation in
[*Sign variation, the Grassmannian, and total positivity*, JCTA 145 (2017),
308--339](https://arxiv.org/abs/1503.05622).

**Direct T2 test.**  Instead of expanding all Plucker coordinates of a cap
state, one may prove

```text
var(v)<=3 for every nonzero v in the transported four-plane,
var(v)<=1 for every nonzero v in the post-defect two-plane.              (7)
```

This proves membership in standard `Gr_>=0(4,10)` and
`Gr_>=0(2,10)` respectively.  It does not prove that the next transfer
preserves those sets; that still requires (6), or a restricted-orbit
argument.

### 2.7 Postnikov networks and subtraction-free coordinates

Postnikov's boundary-measurement map assigns positive edge weights of a
planar network to a totally nonnegative Grassmannian cell.  Its Plucker
coordinates are subtraction-free sums of flow weights; reduced plabic graphs
give subtraction-free birational charts.  See
[Postnikov, *Total positivity, Grassmannians, and networks*, Sections 4--6](https://arxiv.org/abs/math/0609764)
and the explicit flow formula in
[Talaska, *A Formula for Plucker Coordinates Associated with a Planar
Network*](https://arxiv.org/abs/0801.4822).

Fomin--Zelevinsky's network parametrizations likewise turn positive edge
weights into total positivity and give efficient minor tests; see
[*Total positivity: tests and parametrizations*](https://arxiv.org/abs/math/9912128).

**Possible exact use.**  It is enough to express the *actual cap orbit* in a
single positroid/plabic chart whose mutation from `(j,e)` to `(j+2,e-4)` is
subtraction-free, and to express the bottom pairing as a positive flow sum.
This would prove nonvanishing without making the full ten-by-ten transfer
TN.

**Current non-match.**  The recurrence has not been identified with a
plabic move or cluster mutation.  Its 45-term final Plucker pairing has both
signs in the present chart.  The Laurent phenomenon alone is insufficient:
one must exhibit the precise chart, positive initial coordinates, positive
denominators, and a subtraction-free formula for the final observable.

## 3. Exact sample obstruction to applying full total positivity

For `(j,e)=(2,6)`, form `A_(2,6)` from (2) exactly over `Q`.  All 100 entries
are positive, but its 2025 second minors split as

```text
904 positive, 1121 negative, 0 zero.                 (8)
```

Two explicit witnesses are

```text
det A[{0,1},{0,1}]
 = -23021954425625986005126389 / 105965584683351513120,

det A[{0,1},{0,4}]
 =  29023749048890328573594811 / 17660930780558585520.
```

The same obstruction persists in the other audited samples:

```text
(j,e)=(2,8):  933 positive, 1092 negative,
(j,e)=(3,10): 887 positive, 1138 negative.            (9)
```

Order four also has both signs already with one fixed row set:

```text
det A[{0,1,2,3},{0,1,2,3}]
 =  4646040372191392283083721 / 86384987513601777,

det A[{0,1,2,3},{0,1,2,6}]
 = -3538243940047540929048916 / 1986854712812840871.  (10)
```

Because strict positivity of all entries fixes the underlying row/column
sign gauge up to global signs, (8)--(10) are not repaired by another
ten-dimensional diagonal reorientation that keeps order one positive.
They rule out the following shortcuts:

1. `P_(j,e)` is totally nonnegative or oscillatory after the discovered
   entry sign gauge;
2. entrywise two-step positivity automatically preserves the positive
   two- or four-Grassmannian;
3. the Gantmacher--Krein or ordinary variation-diminishing theorem closes
   the cap-to-bottom chain.

They do **not** rule out a parameter-dependent exterior-power gauge, a
positroid cell containing only the actual orbit, or a non-simplicial common
cone.

## 4. The literature-reduced proof obligation

The classical theory reduces the remaining T2 sign problem to one of the
following two concrete certificates.

### Route A: orbit-specific exterior cones

For `k=4` above the defect and `k=2` below it, construct proper cones
`K_k(j,e) subset wedge^k R^10` and prove

```text
p_k(S_top) in int K_4,
C_4(P_(j,e)) K_4(j,e) subset int K_4(j+2,e-4),

defect(K_4) subset int K_2,
C_2(P_(j,e)) K_2(j,e) subset int K_2(j+2,e-4),

p_2(bottom dual) in int K_2(final)^*.                (11)
```

Then the final pairing is strictly positive.  Birkhoff--Hopf may be added
for quantitative separation from the boundary, but (11), not the
contraction theorem, is the essential proof.

The smallest plausible cones are generated by the finite collection of
parameterized Plucker rays actually reached from the top cap, together with
their limit rays as `j,e` approach endpoints or infinity.  Pointedness can
be certified by one explicit dual functional positive on every generator.

### Route B: a positive rational Grassmann recurrence

Choose a positroid/cluster chart for the cap four-plane, give every chart
coordinate as a positive rational function of `j,e`, and prove that a
two-step plus the central defect is a composition of subtraction-free chart
moves.  Finally express the bottom determinant as a positive Laurent or flow
polynomial.  The precise certificate is

```text
initial chart coordinates > 0,
every exchange denominator > 0,
every updated coordinate is subtraction-free,
final closure = positive monomial * positive polynomial.                (12)
```

Postnikov/Fomin--Zelevinsky then convert (12) into positivity of the whole
orbit.  Without the explicit identification (12), citing cluster positivity
would be circular.

## 5. Immediate symbolic target

The literature changes the next computation in an important way.  A proof
of the common sign of all 100 entries of (1) remains useful for a two-orthant
description, but it is not the determinant theorem.  The next symbolic
audit should instead do one of:

1. derive the induced rational recurrence on a minimal set of Plucker chart
   coordinates of the actual four-plane/two-plane and test it for
   subtraction-free factorization;
2. find parameterized generators and dual inequalities for the orbit cones
   in (11);
3. test the intrinsic sign-variation bounds (7) on the exact cap states and
   determine whether a fixed or alternating coordinate reorientation makes
   them uniform.

This is the precise contribution of the literature audit: it excludes full
oscillatory/TN machinery for the ambient two-step matrix, identifies the
correct exterior-power hypotheses, and leaves a finite symbolic target.  It
does not replace the required all-parameter factorization or the cap/defect/
bottom compatibility proof.
