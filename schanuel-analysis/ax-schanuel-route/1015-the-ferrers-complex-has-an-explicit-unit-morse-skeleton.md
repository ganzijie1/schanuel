# The Ferrers complex has an explicit unit Morse skeleton

Status: theorem for the full two-term Pascal complex on every finite
`H`-truncation.  The fixed-layer unit matching extends across the strictly
lower-`H` Weyl perturbation by finite triangular elimination.  There is no
degree-two square differential in this complex.

## 1. The two-term edge complex

Retain the notation of Notes 1013--1014.  On the edge indexed by `(c,H)`,
the same-layer part of the differential is

```text
 P^a_N G_(c+1,H) - P^a_L G_(c,H),

 a_N=R-r_(c+1,H),  a_L=R-r_(c,H),
 R=max(r_(c+1,H),r_(c,H),r_(c,H-1)+1).          (1.1)
```

The remaining term is strictly lower triangular in `H`:

```text
 -(zP^(R-r_D)+R P'P^(R-1-r_D))G_(c,H-1).       (1.2)
```

The chart object considered here is exactly

```text
C_1 --d_1--> C_0.                                (1.3)
```

It has no `C_2`.  A Pascal square is an identity among the unnormalized
functions, but it is not a syzygy among the normalized Weyl edge columns.
The unit contraction below proves directly that `d_1` is injective on every
finite truncation, in agreement with the independent Weyl-domain audit.

## 2. Closed unit matching

Fix `H>=4` and put

```text
 u_0(H)=H-1-2 floor((H-1)/3),
 u(H)=min(u_0(H),L-1).                           (2.1)
```

Match all edges by

```text
 v=0:      match vertex (0,H) with edge (0,H) using its L coefficient;
 1<=v<u:   match vertex (v,H) with edge (v,H) using its L coefficient;
 u<v<L:    match vertex (v,H) with edge (v-1,H) using its N coefficient.
                                                               (2.2)
```

Every pivot is exactly `+1` or `-1`.  Thus all `L-1` edges are removed by
integral unitriangular elimination, leaving the single cokernel vertex

```text
 (u(H),H).                                       (2.3)
```

The order

```text
0,1,...,u-1, L-1,L-2,...,u+1                   (2.4)
```

is acyclic.  The off-diagonal Weyl terms lower `H`, so they cannot create a
cycle in the lexicographic order `(H,c)`.

For `1<=H<=3`, every N coefficient is a unit.  Match edge `(c,H)` with
vertex `(c+1,H)` and retain `(0,H)`.  At `H=0`, Note 1014's original
rectangle has no edge.  For the uniform statement below we adjoin the
tautological actual relations

```text
G_(c+1,0)-G_(c,0)=0,                            (2.5a)
```

because `F_(c,0)=T_0` and `r_(c,0)=1` for every `c`.  These added unit
edges match all but `V_(0,0)`.  Without this explicit bottom augmentation,
all `L` vertices at `H=0` remain as bottom-boundary cokernel generators.

Writing `H=3k+t`, the uncapped survivor is

```text
 H=3k+1: u_0=k,
 H=3k+2: u_0=k+1,
 H=3k+3: u_0=k+2.                               (2.5)
```

Hence `(k,3k+1)` is exactly the odd-tail corner.  The other two states in
the triple are propagation states, not new minimal corners.

The rectangle wall must be distinguished from this intrinsic pattern:

```text
u_0<L-1 and H=3k+1:  interior odd corner;
u_0<L-1 otherwise:   interior propagation state;
u_0=L-1:             state on the rectangle wall;
u_0>L-1:             boundary-capped state.      (2.6)
```

The wall equality can contain the last odd corner, but it is no longer an
interior corner and belongs to the terminal-attachment analysis.

## 3. The residual `P` coefficient is not torsion

Temporarily postpone the pivot `(edge 0,vertex 0)` and perform all other
unit eliminations.  The transported coefficient has exponent

```text
 A(H)=sum_(0<=c<u(H)) a_N(c,H)
     =min(floor((H-1)/3),L-1).                  (3.1)
```

Thus the intermediate Schur row is

```text
 -G_(0,H)+P^A(H)G_(u,H) + terms of lower H.      (3.2)
```

This is not a `P`-torsion or matrix-factorization block.  The coefficient
of `G_(0,H)` is the unit `-1`; the postponed pivot removes the row and
leaves `G_(u,H)` free in the cokernel.  The power `P^A` is only a change-of-
representative coefficient.  No inverse of `P` occurs.

At the symbol-count level this is compatible with the `4,2` profile.  For
each interior `k`, the lower and reflected upper copies of the survivor at
`H=3k+1` give the two odd-tail corner classes (`b=2k-1`); the two baseline
chart strands give the persistent pair.  The two intervening survivors in
(2.5) are propagation representatives.  This identifies the correct
classes, but the global frequency-grid totalization is still needed to
identify their final grading with the abstract `4,2` complex.

## 4. Full lower-triangular contraction

Write `d_1=d_0+delta`, with `d_0` given by (1.1).  The matching gives an
integral contraction `(i,p,h)` of `d_0`, with one cokernel representative
per `H`.  Since `delta` in (1.2) strictly lowers `H`, on `0<=H<=T`

```text
(h delta)^(T+1)=(delta h)^(T+1)=0.               (4.1)
```

Consequently all perturbation inverses are finite, for example

```text
(1+h delta)^(-1)=sum_(j=0)^T (-h delta)^j.       (4.2)
```

Equivalently one clears layers in increasing `H`, always using the same
unit pivots.  This proves on every finite truncation, after the explicit
tautological `H=0` augmentation (2.5a), that

```text
d_1 is injective;
coker(d_1) is free with one chosen survivor per H-layer.        (4.3)
```

For the unaugmented rectangle of the independent Betti audit, the same
proof applies in positive layers and leaves `L` rather than one bottom
representative.  Its cokernel rank is therefore `L+Hmax`, exactly as that
audit found; after augmentation it is `Hmax+1`.

There is no missing local square or `P''` differential.  The remaining
interface is global: identify the wall/capped representatives of (2.6)
with the terminal source/Macaulay attachment, and identify the interior
corner representatives with the reflected frequency-grid totalization.
For an unbounded direct-sum complex one must also state the locally finite
filtration under which (4.2) stabilizes; every fixed coefficient has finite
downward `H` support, but that completion statement is separate from the
finite-truncation theorem.

## 5. Verification

Run

```text
python tools/check-ferrers-unit-morse-skeleton.py
```

It verifies all unit pivots (including the separately declared bottom
augmentation), the unique cokernel survivor, and (3.1) in
3611 slices

```text
2<=L<=24, 0<=H<=12L.                             (5.1)
```
