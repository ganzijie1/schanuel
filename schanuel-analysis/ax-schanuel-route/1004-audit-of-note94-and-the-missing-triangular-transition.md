# Audit of Note 94 and the missing triangular transition

Status: the explicit columns are actual relations and give the correct tested
span for `L<=3`.  At `L=4,T=44` the proposed odd-only family already has
sixteen exact dependencies and fails to span the full left kernel; adjoining
the sixteen even-coupling columns restores the full span.  The present audit
does **not** regard the proof of the rank formula in Note 94 as complete.

## 1. The fixed-cutoff question

Put

```text
B=2L+1,                 M=(L+1)B.
```

At cutoff `T<=M`, take the candidate family of Note 1003: the layerwise
columns at `h=0,1`, all layerwise columns at `h>=2`, and only the odd coupled
columns at `h>=3`, on both charts, with a shift retained exactly when its
terminal radial order is less than `T`.

There are two logically different assertions.

1. At a fixed cutoff, these actual row vectors are a vector-space basis of
   the left kernel.
2. As the cutoff varies, they are the degree-zero generators of the claimed
   minimal two-periodic resolution, with the omitted even couplings and the
   later dependencies supplied by explicit differentials.

The first assertion needs independence plus the nullity formula.  It does not
by itself need the whole source differential of the minimal resolution.  The
second assertion does need that differential.

## 2. The first triangular collision

For a lower-chart column, call

```text
r=q+nu B
```

its terminal radial order, where `nu=1` at `h=0,1`, and `nu=h` otherwise.
Because `P` is monic, the terminal row and its coefficient are nonzero.

For a layerwise column of layer `h`, the terminal angular label is

```text
n=h-L-r.                                                   (2.1)
```

For a coupled column of odd layer `h`, it is

```text
n=h+1-L-r.                                                 (2.2)
```

Consequently the only collision of terminal rows on one chart is

```text
K^couple_(-;h,q+B)     versus     K^layer_(-;h+1,q),
h>=3 odd.                                                   (2.3)
```

Both columns in (2.3) terminate at

```text
(r,n)=(q+(h+1)B, h+1-L-r).
```

Normalize each of them to have terminal coefficient one.  In the row

```text
(r-1,n),                                                   (2.4)
```

the contribution with top `m` and `k=1` has coefficient

```text
alpha_1=-L                 for the layerwise column,
beta_1=1-L                 for the coupled column.          (2.5)
```

Their difference is one.  Thus, if one looked only at the two columns in
(2.3), the terminal row together with (2.4) would give a block of determinant

```text
(1-L)-(-L)=1.
```

This calculation is useful but is **not** yet an independence proof.  The row
(2.4) is also the terminal row of the layerwise column of layer `h` and
terminal order `r-1`, because

```text
h-L-(r-1)=h+1-L-r=n.                              (2.6)
```

Therefore a descending induction in terminal radial order cannot use (2.4)
until it controls the coefficient of that lower-terminal shift.  Iterating
this observation produces exactly the cross-layer triangular recurrence
which the missing source differential is supposed to encode.

The determinant one in (2.5) is consequently a promising diagonal block for
that transition, not a substitute for constructing the full transition.
It explains both why top rows alone fail beginning with the `h=3` coupling
versus the `h=4` layer, and what the next chain-level calculation must retain.

## 3. An exact `L=4` counterexample to the proposed minimal family

The checker of Note 1003 was run one degree farther, at

```text
L=4,       B=9,       T=44<M=45.
```

Over `F_1000003` it gives

```text
formal rows                         2288
source columns                      2025
rank of the actual row map          2012
full left nullity                    276
odd-only candidate count             276
odd-only candidate rank              260
residue against the source matrix       0.       (3.1)
```

The rank `260` was independently recomputed over `Q`, so the deficiency is
not a bad-prime artifact.  Thus the odd-only family has sixteen internal
dependencies and misses a sixteen-dimensional part of the kernel, despite
having the correct numerical count `276`.

If all coupling columns are included, including the even `h=4` family, the
same exact modular computation gives

```text
all-coupling candidate count         292
all-coupling candidate rank          276
full left nullity                    276
residue against the source matrix       0.       (3.2)
```

There are exactly sixteen added even-coupling shifts, eight on each chart.
They replace the sixteen directions lost by the odd-only selection.  This
does not mean the 292 columns are minimal; it means that choosing a minimal
basis requires explicit elimination across layerwise, odd-coupling, and
even-coupling columns.  The parity slogan alone does not identify which
actual representatives survive after that elimination.

## 4. What Note 94 would imply if its rank theorem were independent

The number of candidate columns is

```text
N_L(T)=4 max(T-B,0)
       +2 sum_(h>=2) max(T-hB,0)
       +2 sum_(h>=3, h odd) max(T-hB,0).          (4.1)
```

This is exactly the integrated series

```text
4t+2t^2/(1-t)+2t^3/(1-t^2).
```

Every column is an actual relation by Note 1002.  If one independently proves
both

```text
dim ker d_H=N_L(T)                                (4.2)
```

and linear independence of the displayed columns, then they form a basis for
every `L` and every preterminal cutoff.  No further differential is required
for that fixed-cutoff vector-space conclusion.  Alternatively, a filtered
comparison which sends a model basis to these concrete columns proves the two
facts simultaneously.

The computations of Note 1003 verify precisely this conclusion for `L<=3`.
Equation (3.1) disproves its extension to the stated odd-only family at
`L=4`.  Notice that the nullity itself still equals the series count; what
fails is the identification of those abstract minimal classes with the
particular odd-only actual columns.

## 5. Why Note 94 does not presently prove the concrete basis statement

Note 94 contains the right ingredients, but its written proof skips the
comparison needed for the conclusion.

1. Sections 1--2 assert finite unitriangular coordinate changes and an exact
   overlap automorphism.  They do not display a chain map from the complete
   parity Koszul--Veronese generator complex to the actual Hermite relation
   complex, nor its inverse or a filtered homotopy inverse.
2. The proof of Theorem 4.1 passes directly from the model generator series
   to the dimension of the actual relation space.  Exactness of the pure
   matrix factorization in Note 63 and of the pure rectangle Koszul complex
   in Note 64 only computes the model.  Note 64 itself labels the filtered
   `SYMBOL-COMPARISON` with the actual complex as a target.
3. Note 73 computes local chart homology, and Note 74 removes an abstract
   Cech obstruction, but neither identifies the explicit Note-1002 columns
   with a basis after overlap and vertex descent.
4. The higher-tail justification is circular as presently organized.  The
   higher transition theorem in Note 89 invokes the full transition chain map
   of Note 94, while Note 94 uses the odd-tail matrix-factorization series to
   obtain its global rank law.  Note 70 likewise sends its corrected
   Weyl--Veronese matrices to Note 94 for the overlap compatibility.

Thus an associated-graded Hilbert series and a filtered automorphism of some
factors do not yet establish that the actual relation differential is strict
or that no higher spectral-sequence differential removes or identifies the
displayed classes.

## 6. The exact missing statement

A sufficient repair is an explicit filtered map

```text
kappa_T : K^min_T -> R_T,                         (6.1)
```

where `R_T --d_H--> C_L^*` is the actual two-term Hermite row complex and
`K^min_T` is the truncated parity Koszul--Veronese generator complex, such
that:

```text
d_H kappa_T=0;
gr(kappa_T) identifies the model relation basis with the leading classes
of the columns in Note 1002;
the induced comparison on the remaining complex is a filtered
quasi-isomorphism (or, more strongly, has a filtered homotopy inverse).
                                                               (6.2)
```

For the fixed-cutoff basis assertion, the second line can be weakened to a
block-triangular leading matrix with invertible diagonal blocks.  Equations
(2.3)--(2.6) identify the first nontrivial local block and show why it must be
assembled together with the lower-terminal shift.  Equations (3.1)--(3.2)
show that this transition must also mix even couplings into the chosen
representatives: an odd-only diagonal cannot be invertible.  What remains is
to perform this elimination for general `L`, select 276 rather than 292
columns in the displayed example, and prove that the resulting full
triangular matrix is invertible.

For the uniform minimal-resolution assertion, one must additionally write
the source differential: it must express every omitted even coupling as a
boundary and give the syzygies between successive odd couplings and
layerwise generators.  A Hilbert series cannot substitute for these maps.

## 7. Audit conclusion

The odd-only explicit family has the correct count and passes the stated
`L<=3` tests, but it is not a basis in general: `L=4,T=44` is an exact
characteristic-zero counterexample.  The larger family containing even
couplings still spans in that case, so the evidence points to a missing
triangular change of representatives, not to failure of the predicted
nullity series.

Note 94 gives a convincing model and the expected answer, but the passage
from associated-graded model homology to the actual Hermite kernel still
needs the filtered comparison (6.1)--(6.2), or an equivalent direct upper
bound plus a genuine all-`L` independence proof.  The small-degree results
should consequently remain labelled exact evidence, not an all-`L` theorem.
