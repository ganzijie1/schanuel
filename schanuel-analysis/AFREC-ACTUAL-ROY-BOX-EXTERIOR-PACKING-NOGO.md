# AFREC first-arrow audit: actual Roy-box exterior packing

Date: 2026-11-26

## 1. Verdict

The first AFREC arrow, if its target is the **complete** origin-filtered
principal-Borel cellular complex, is asymptotically impossible in the actual
Roy box.  This is stronger than failure of a particular interpolation
formula: the degree-zero coefficient map misses a specified Borel generator,
so no chain map that is onto in degree zero (even after localization) can
exist.

The obstruction survives arbitrary mixing of the second flow, all available
positive invariant jets, all spectral colours, and arbitrary linear
combinations of actual cofactor charts.  The finite mixed-layer certificate
at additive rank four is consistent with this theorem: it has four distinct
principal nodes and uses the second flow only to repair a different defect.

Thus AFREC cannot use the full principal-Borel complex as its literal target.
A possible replacement is the actual image module, or a quotient deleting
the inaccessible principal-root direction, but neither replacement is
constructed here.  FREA and Schanuel remain open.

## 2. Same actual box and filtration

Put

```text
A=floor(N^t0),  B=floor(N^t1),  T=floor(N^s0),
M=floor(N^s1),  h0=floor(T/(B+1)).                 (2.1)
```

Let `E=K_(A,B,T)` be the coefficient space satisfying the first `T` origin
conditions, and let `F_h` be its additive-degree filtration.  The perfect
system rank formula gives

```text
dim F_h=max(0,(h+1)(B+1)-T).                        (2.2)
```

Choose a flag chain `x_h`, `h0<=h<=A`, with the top additive coefficient in
one fixed spectral colour.  The forced target monomial is

```text
R*=x_h0^(2(h0+1)) product_(h=h0+1)^A x_h^2.         (2.3)
```

It is a generator allowed by the Mahler principal-Borel ideal.

The actual two-flow nodes are

```text
Z=mU+nV,  W=2^m 3^n,  0<=m,n<=M,                  (2.4)
```

with every available invariant jet and both output parities.

## 3. Pole-leading rank theorem

Use the monic quadratic chart

```text
U=V^2+sV-c,
R_h=Q[V]_(<=2h+1).
```

In the associated graded piece `R_h/R_(h-1)`, the zero-lowering part of
`(mU+nV)^h` depends on the node only through `m^h`.  The `nV` term has lower
pole degree.  The uniqueness-of-lowering argument for (2.3) forces every
factor above level `h0` to use this zero-lowering part.  Positive jets cannot
occur in those forced high rows.

Projecting the high-row coefficient matrix to either parity therefore
factors through

```text
(m^h)_(h=h0,...,A).                                 (3.1)
```

Consequently

```text
[R*](any actual chart) != 0
  => number of distinct m values >= A-h0+1.         (3.2)
```

This statement already allows arbitrary `n`, jets, and spectral colours.
It also applies to a chart mixing many `n` layers.  A linear combination of
charts cannot repair the obstruction, because every summand has zero
`R*`-coordinate when (3.2) fails.

The tempting encoding `m+(M+1)n` is invalid for this filtered target.  It
would require changing the pole-leading graded line.  Every coordinate
change preserving `R_h` still has

```text
gr_2(mU+nV)=m gr_2(U),                              (3.3)
```

so the second flow remains invisible in the required principal-root rows.

## 4. Chain-map consequence

Let `C_PB` be either the Eliahou--Kervaire or shellable cellular resolution
of the complete Mahler principal-Borel target.  Its degree-zero module has
the Borel monomial (2.3) as a basis generator.  If the source orbit-Pluecker
complex maps to `C_PB` and is onto in degree zero after inverting a structural
integer `D_N`, then some source degree-zero combination must have nonzero
`R*`-coordinate.  Localization cannot turn an identically zero coordinate
functional into a nonzero one.

Therefore, whenever `M+1<A-h0+1`, there is no such degree-zero-surjective
chain map.  Higher cellular homotopies cannot fix a failure in `H_0` of the
coefficient presentation.  In particular, target shellability and unit
Borel differentials do not supply the missing actual packing.

This does not rule out an AFREC built on a smaller actual-image complex.  It
rules out precisely the proposed first arrow

```text
actual Roy-box exterior packing
  -> complete principal-Borel cellular chain map.   (4.1)
```

## 5. Roy-scale and epsilon budget

In the general admissible region,

```text
h0=N^(s0-t1+o(1)),  s0-t1<t0,
A-h0+1=N^(t0+o(1)),  M=N^(s1+o(1)),  s1<t0.        (5.1)
```

Hence the required-to-available node ratio is

```text
N^(t0-s1+o(1)) -> infinity.                         (5.2)
```

On the epsilon production track

```text
t0=1, t1=epsilon, s0=1+epsilon/4,
s1=1/2+epsilon/8, u=1+3epsilon/8,
0<epsilon<8/29,                                    (5.3)
```

one has

```text
h0=N^(1-3epsilon/4+o(1)),
required distinct m = N^(1+o(1)),
available distinct m = N^(1/2+epsilon/8+o(1)),
shortage ratio = N^(1/2-epsilon/8+o(1)).            (5.4)
```

Two direct repairs are outside the production budget:

1. extending the `m` horizon to order `A` exposes the raw spectral scale
   `mB`, of exponent `t0+t1=1+epsilon`, which exceeds `u` by
   `5epsilon/8`;
2. charging the consecutive-node Vandermonde separately costs
   `Theta(A^2 log A)`, exponent `2`, which exceeds `u`.

These are route-level budget obstructions, not universal lower bounds on a
future common-bulk cancellation.  They explain why simply enlarging the box
or paying the nonzero determinant cannot prove AFREC.

By contrast, the unavailable formal mixed encoding would cost only
`O(A log M)=N^(1+o(1))`, below `N^u`; the reason it fails is algebraic
(3.3), not metric.  This distinction prevents a false budget-based proof.

## 6. Reduced replacement problem

The next viable first-arrow target must be one of:

```text
(a) the actual coefficient-image module of the Roy packet;
(b) a quotient of the Borel module killing R* and every analogous
    pole-leading inaccessible generator;
(c) a multi-valuation target whose separate boundary maps are proved to
    recombine into the same actual rank-one certificate.
```

For any choice, one must still construct an integral cellular resolution,
bind its degree-zero map to the same actual Roy endpoint, prove Rees
`z`-saturation, and control the returned cofactor chart.  None of those
steps is asserted here.

## 7. Status

```text
POLE-LEADING NODE LOWER BOUND                 PROVED
MIXED SECOND-FLOW REPAIR OF PRINCIPAL ROOT    IMPOSSIBLE
FULL PRINCIPAL-BOREL DEGREE-ZERO SURJECTION   IMPOSSIBLE IN ACTUAL BOX
FULL PRINCIPAL-BOREL AFREC FIRST ARROW        RULED OUT
PARTIAL/ACTUAL-IMAGE CELLULAR TARGET          OPEN
ACTUAL REES z-SATURATION                      OPEN
FINITE-CUTOFF FREA                            OPEN
SCHANUEL                                      NOT CLAIMED
```

## 8. Checker

Run

```text
python computations/check_afrec_actual_roy_box_exterior_packing_nogo.py
```

The checker uses exact rational arithmetic and small matrices.  It verifies
that arbitrarily many second-flow layers at repeated `m` do not increase the
pole-leading Vandermonde rank, that enough distinct `m` values do, the
epsilon exponent inequalities, and the scope/status anchors above.
