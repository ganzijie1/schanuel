# T4 next-jet rank: filtration gauge and affine-fibre audit

## 0. Verdict

Let `S_short` be the rational span of the simultaneous Waldschmidt--Roy
affine-box differences and write

```text
f_P(z)=P(z,e^z)=sum_(k>=0) b_k(P)z^k.
```

The proposed next-jet condition is

```text
NJ_r(T): rank(P |-> (b_T(P),...,b_(T+r-1)(P)) on S_short)=r.  (0.1)
```

This condition is not invariant under the choice of origin-filtration
cutoff.  For the explicit conservative cutoff already used in the corpus,

```text
T_cons=floor(U/(2 log U)),
r=N^(3/5+o(1)),
U=N^(27/20+o(1)),                                  (0.2)
```

Cauchy's inequality and integrality force every displayed next jet to
vanish for all sufficiently large `N`.  More precisely,

```text
S_short subset Lambda_(T_cons+r),
rank NJ_r(T_cons)=0.                                (0.3)
```

Thus `(NJ_r)` is **FALSE in the conservative filtration gauge**, not merely
unproved.  This does not refute every filtered pairing route.  One may move
`T` to the edge of the actual common zero flag, but then the affine-box
theorem supplies no rank statement for the new boundary block.

At an arbitrary cutoff `T` with `S_short subset Lambda_T`, the exact missing
condition has three equivalent forms:

```text
dim S_short-dim(S_short intersect Lambda_(T+r))=r;       (0.4)
Ann_(Lambda_T)(S_short) intersects NextJet_T,r^*=0;      (0.5)
no nonzero next-jet combination is constant on every
selected affine fibre used to form the short differences. (0.6)
```

Equations (0.4)--(0.6) are the sharp dual certificate.  Existing affine-box
cardinality, even when differences from **all** boxes are retained, does not
exclude (0.6).  An exact coordinate-colouring model attains the affine-fibre
dimension bound in every box while every next-jet difference is zero.

Multi-box differences can repair the rank only after a new theorem proves
that cross-box edges remain in the Roy body and that their projected edge
labels span `Q^r`.  Christoffel positivity controls only the continuous
projection.  Theta/Poisson can prove the required fixed lattice projection
only with a target-fibre Fourier-tail estimate.  Neither supplier currently
exists for the actual Roy body.

Accordingly:

```text
NJ_r(T_cons):                                      FALSE, RANK ZERO
NJ_r(at an adaptively anchored boundary cutoff):   OPEN
dual annihilator/affine-fibre criterion:            PROVED
affine-box counts imply boundary next-jet rank:     FALSE
all-box intra-fibre differences imply it:           FALSE
cross-box Roy-small edge expansion:                 OPEN
fixed-projection theta/Poisson estimate:             OPEN
Schanuel endpoint:                                  OPEN
```

## 1. The conservative cutoff kills the proposed block

Every integral affine-box difference retained in `S_short` obeys the same
disk estimate, up to an irrelevant fixed factor,

```text
sup_(|z|<=R) |f_P(z)| <= exp(-U+O(1)),       R>=1.       (1.1)
```

The invariant origin derivatives are integers:

```text
f_P^(k)(0)=(D^kP)(0,1) in Z.                            (1.2)
```

Cauchy's inequality gives

```text
log |f_P^(k)(0)| <= log(k!)-k log R-U+O(1)
                  <= k log k-U+O(1).                   (1.3)
```

Let `T_cons` be as in (0.2).  Since

```text
r=o(U/log U),
T_cons+r=(1/2+o(1))U/log U,                            (1.4)
```

uniformly for `k<T_cons+r`,

```text
k log k <=(1/2+o(1))U.                                 (1.5)
```

The right side of (1.3) is therefore negative by `Theta(U)`.  The integer
in (1.2) is zero.  This proves (0.3) for every generator, hence for their
rational span.

The conclusion is robust under polynomial changes in the disk bound and
under replacing `r=N^(3/5+o(1))` by any `r=o(U/log U)`.  It is not a
dimension estimate and does not depend on the exceptional affine-box
codimension.

There is a broader safe cutoff.  Stirling shows that all derivatives vanish
whenever

```text
log(k!)-k log R-U+O(1)<0.                              (1.6)
```

If `U/R` tends to infinity, this includes

```text
k <=(1-epsilon)U/log(U/R)                              (1.7)
```

for fixed `epsilon>0`.  The conservative half cutoff leaves much more than
an `r`-sized collar inside this forced-zero region.

## 2. Filtration gauge and the only meaningful boundary formulation

The label `T` has so far denoted a guaranteed common vanishing depth, not an
intrinsic first-nonzero level.  Replacing `T` by `T+r` costs no asymptotic
power in any ledger, but changes the rows called "next jets".  Consequently
a next-jet theorem must declare how its filtration origin is anchored.

For a nonzero short space define its intrinsic common order

```text
nu(S_short)=min_(0!=P in S_short) ord_0 f_P.            (2.1)
```

Then `S_short subset Lambda_nu` but not `Lambda_(nu+1)`, so the first
boundary row has rank at least one.  Nothing in maximality forces the next
`r` rows to have rank `r`; all short vectors may have their boundary data in
one line.  The invariant target is the flag-drop condition

```text
dim S_short-dim(S_short intersect Lambda_(nu+r))=r.     (2.2)
```

One can instead choose another declared `T` near the Cauchy threshold, but
then (0.4), rather than the power size of `T`, is the actual assertion.

This gauge issue also affects the filtered parity reduction.  At the
conservative `T`, the clean block using `b_T,...,b_(T+r-1)` is identically
zero.  The same algebraic lemma remains valid after re-anchoring, but its
clean-rank hypothesis must be reproved at that new anchor.

## 3. Exact dual certificate

Let

```text
J_[T,T+r):Lambda_T -> Q^r,
P |-> (b_T(P),...,b_(T+r-1)(P)).                       (3.1)
```

The consecutive origin-jet rows are independent in the ambient coefficient
box while `T+r<=(A+1)(B+1)`, as holds on the active schedule.  Linear
duality gives

```text
rank(J_[T,T+r)|S_short)<r
```

if and only if there is `0!=a=(a_0,...,a_(r-1))` such that

```text
sum_(h<r) a_h b_(T+h)(P)=0       for every P in S_short. (3.2)
```

Equivalently, the nonzero adjacent-jet covector in (3.2) lies in the
annihilator of `S_short` inside `Lambda_T^*`.  This proves (0.5).  It is the
minimal no-go certificate: one rational row, not an uncontrolled
codimension count.

Now let `A_c` be the integer coefficient points in a selected analytic box
`c`, and let

```text
S_all=span_Q{P-Q:P,Q in A_c, for every retained c}.      (3.3)
```

A linear functional `ell` annihilates `S_all` exactly when `ell` is
constant on each `A_c` (the constants may depend on `c`).  Applying this to
the rows (3.2) proves (0.6).  For one selected box, `(NJ_r)` is simply

```text
dim aff(J_[T,T+r)(A_c))=r.                              (3.4)
```

The ordinary pigeonhole proof controls `dim aff(A_c)` but not the dimension
of this fixed projection.

## 4. Sharp all-box affine-fibre countermodel

The failure is not confined to choosing an unlucky one among many boxes.
Let

```text
V_Z=Z^L,             J(x_1,...,x_L)=(x_1,...,x_r),
r<=C<L,
Q_X={0,...,X}^L.                                        (4.1)
```

Colour every point by its first `C` coordinates.  There are exactly
`(X+1)^C` boxes, and every box contains exactly `(X+1)^(L-C)` points with
affine dimension `L-C`.  Thus every box attains the standard affine-fibre
lower bound with equality.  Differences within any box span

```text
span(e_(C+1),...,e_L),                                 (4.2)
```

so they are zero under `J`.  Taking differences from every box does not
enlarge (4.2).  Observation forms equal to the first `C` coordinates are
even exactly constant, hence satisfy arbitrarily narrow same-box
smallness.

This model preserves the actual logical information emitted by the
affine-box argument:

* a common coefficient grid;
* the declared number of value boxes;
* the optimal point count and affine dimension in every fibre;
* individual smallness of every within-box difference;
* simultaneous use of all fibres.

Yet its fixed next-jet rank is zero.  Therefore neither a many-box union nor
an improved bookkeeping of the existing count proves `(NJ_r)`.

## 5. What a multibox repair must prove

Choose one representative `P_c` from each occupied box.  Put an edge
between boxes `c,d` only when the cross difference `P_c-P_d` still belongs
to the allowed Roy body (including all disk/grid constants).  Let `G_Roy`
be this graph.  Adding cross-box differences changes the next-jet image by
the span of

```text
J_[T,T+r)(P_c-P_d),          (c,d) in E(G_Roy).          (5.1)
```

Together with the intra-fibre images, `(NJ_r)` holds if and only if these
projected edge vectors span `Q^r`.  This is an exact multibox criterion.

Grouping adjacent value boxes is not by itself a proof.  It must supply:

1. representatives with cross differences inside the original or an
   explicitly budgeted dilation of the Roy body;
2. a connected edge pattern whose labels in (5.1) have rank `r`;
3. the same origin-filter anchor, since all edges inside the Cauchy
   forced-zero collar still have zero next-jet label.

No current affine-box theorem supplies items 1--2, and item 3 rules out the
conservative anchor regardless of box geometry.

## 6. Affine residues, Christoffel norms and theta/Poisson

### 6.1 Prescribed adjacent jets

Let `Lambda=Lambda_T,Z` and let `J=J_[T,T+r)` have image lattice `M`.
A strong sufficient statement is the existence of independent
`y_1,...,y_r in M` and points

```text
P_i in Lambda intersect K_Roy,       J(P_i)=y_i.         (6.1)
```

This is an inhomogeneous lattice-fibre problem.  The integral origin-jet
block splitting theorem proves that the fibres are algebraically nonempty
after a controlled common denominator.  It does not put a representative
of a nonzero fibre inside the thin Roy body.

### 6.2 Christoffel/Schur data

For an ellipsoidal metric with Gram matrix `G`, the continuous quotient
Gram is governed by

```text
C=J G^(-1) J^t.                                        (6.2)
```

Positive definiteness of `C` proves continuous transverse width.  The
shortest integral lift of `y` additionally contains the distance from the
orthogonal lift to the kernel lattice.  In rank one this is exactly the
Christoffel plus Bost--Kunnemann extension-distance formula already audited
for an exact-order seed.  In rank `r`, `(NJ_r)` requires `r` independent
fibres with controlled extension distances.  Positivity or determinant of
`C` alone cannot provide them.

The elementary body

```text
[-1/2,1/2] x [-M,M]^(d-1) subset R^d                  (6.3)
```

has positive continuous width in the first coordinate and arbitrarily
large volume, but its integral points all project to zero there.  This is
the exact continuous-versus-integral obstruction relevant to a Christoffel
argument.

### 6.3 Fixed-fibre Poisson criterion

Let `L=ker(J:Lambda->M)`.  For a nonnegative test function `phi` supported
in `K_Roy`, Poisson summation on the affine fibre gives

```text
sum_(P in Lambda, J(P)=y) phi(P)
 =1/covol(L) sum_(xi in L^*) hat(phi|_(P_y+L_R))(xi),   (6.4)
```

with the usual phase determined by one lift `P_y`.  Positivity of the left
side for `r` independent targets would prove (6.1).  A sufficient bound is
zero-frequency dominance over the full nonzero dual tail, or a
target-specific signed estimate using its phases.

Aggregate theta mass on `Lambda`, an average over all `y`, does not imply
positivity for any prescribed independent target packet.  A Gaussian also
needs a tail estimate outside the Roy body.  The missing analytic statement
is therefore a **fixed adjacent-jet fibre local limit/Poisson estimate**, not
another full-lattice theta bound.

## 7. Minimal viable replacements for `(NJ_r)`

There are three logically clean options.

```text
BoundaryFlagDrop:
  anchor T intrinsically or within O(r) of the actual common-order edge;
  prove dim S_short/(S_short intersect Lambda_(T+r))=r.

RoySmallCrossBoxExpansion:
  construct Roy-small cross-box edges whose adjacent-jet labels span Q^r.

FixedJetFibrePoisson:
  produce r independent y_i in the adjacent image lattice and prove a
  positive compactly-supported Poisson sum in each fibre J^(-1)(y_i).
```

The first is the weakest statement needed by the filtered parity lemma.
The second explains how multibox differences could prove it.  The third is
a stronger metric/arithmetic supplier.  None follows from current
affine-box counts, ambient origin-jet surjectivity, continuous Christoffel
positivity, or aggregate theta mass.

## 8. Reproducibility

Run

```powershell
python schanuel-analysis/computations/check_t4_next_jet_rank_filtration_gauge_affine_fibre.py
```

The checker uses exact rational arithmetic for all finite matrices.  It
verifies the conservative Cauchy collar numerically without allocating the
collar, verifies a literal origin-jet kernel with zero next block, exhausts
the all-box coordinate-colouring model, checks the annihilator rank identity
and multibox edge-rank criterion, and exhibits the continuous/integral
Christoffel separation.

