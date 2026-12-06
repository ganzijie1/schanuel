# The amplitude source is an even projective-plane moment triangle

## 1. Homogeneous barycentric coordinates

For an amplitude index `(e,r)`, define

```text
A=L-r+e,
B=L-r-e,
C=2r.                                           (1.1)
```

Then

```text
A,B,C>=0,       A+B+C=2L,       C=0 mod 2.     (1.2)
```

Conversely, every degree-`2L` triple satisfying (1.2) gives

```text
r=C/2,       e=(A-B)/2,                         (1.3)
```

and obeys `r+|e|<=L`.

### THEOREM 1.1 -- MOMENT-POLYTOPE IDENTIFICATION

The amplitude source is canonically the even-`C` eigenspace

```text
H^0(P^2,O(2L))^(C-even)                         (1.4)
```

under the involution `C_coordinate -> -C_coordinate`.  Its dimension is

```text
sum_(r=0)^L (2L-2r+1)=(L+1)^2.                 (1.5)
```

The double-cover triangle of note 141 is the same moment polytope in the
affine coordinates

```text
d_x=2L-B,       d_y=2L-A.                       (1.6)
```

## 2. The three toric divisors

The amplitude edges become

```text
E_x: B=0,
E_y: A=0,
E_0: C=0.                                       (2.1)
```

Thus they are exactly the three toric boundary divisors of `P^2`.  Their
three pairwise intersections are the torus-fixed points, matching the
corners listed in note 148.

Symplectically, (1.2) is the integral moment triangle of
`(P^2,O(2L))`; the even-`C` condition is the order-two character inherited
from the Veronese cover.

## 3. Exact boundary gluing

Let `X,Y,Z` be the three homogeneous coordinates corresponding to
`A,B,C`.  The coordinate Koszul complex for the irrelevant ideal
`(X,Y,Z)`, or equivalently the standard toric Cech complex, resolves the
boundary localization data.  Since `2L>=0`,

```text
H^q(P^2,O(2L))=0       for q>0.                 (3.1)
```

This also follows directly by splitting the homogeneous monomial basis
according to which of `A,B,C` is positive and applying inclusion--exclusion.

The involution `Z->-Z` commutes with every map.  Because two is invertible,
projection to the even eigenspace is exact.

### THEOREM 3.1 -- AMPLITUDE BOUNDARY-CECH EXACTNESS

The interior chart, three edge charts, three corner overlaps, and their
incidence maps form an exact Cech resolution of the finite amplitude
triangle (1.4).  No global amplitude cohomology remains after the local
interior, edge, and corner pieces are glued.

### Proof

Use the standard Cech resolution of `O(2L)` on the three coordinate charts.
Its only possible positive-degree cohomology is (3.1), hence it is exact on
global degree-`2L` sections.  Apply the exact even-character projector.  In
the monomial model this is equivalently the elementary inclusion--exclusion
resolution of the finite simplex (1.2).

## 4. Consequence for the A3 comparison

Notes 146--148 prove or identify the local pieces needed by Theorem 3.1:

1. the interior amplitude translation is formally gauge-trivial;
2. the two coordinate edges have the exact Jacobi basis;
3. the bottom edge has unit Ferrers collision blocks;
4. corners have the `mu_4` Gorenstein pairing.

Theorem 3.1 removes a possible purely amplitude obstruction to gluing these
pieces.  The remaining issue is not toric cohomology; it is the compatibility
of the spectral Bernstein/Koszul factors and the selected terminal row
quotient with this Cech resolution.

### TARGET SPECTRAL-TORIC TENSOR COMPATIBILITY

Prove that the filtered tanh chain equivalence tensors the amplitude Cech
resolution with the two spectral Bernstein flags and carries its residue
functionals to the actual terminal rows with unit diagonal.  The associated-
graded rank and row coverage required for this statement are already proved
in note 142.

Once this tensor compatibility is established, Theorem 3.1 and the local
acyclicity of note 148 imply full terminal nonvanishing for every `L`.
