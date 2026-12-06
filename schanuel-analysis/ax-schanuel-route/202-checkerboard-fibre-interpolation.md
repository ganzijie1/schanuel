# Checkerboard interpolation and movable collision triangles

## 1. The full amplitude checkerboards

Use the amplitude rectangle

```text
R_L={(i,j): 1<=i<=L, 0<=j<=L}.
```

Put

```text
s=i-j,        r=i+j.                            (1.1)
```

For `epsilon in {0,1}`, let

```text
A_epsilon={(i,j) in R_L: i-j == epsilon (mod 2)}.  (1.2)
```

Since `i-j` and `i+j` have the same parity, `A_epsilon` is the union of
the anti-diagonals `r=rho` of parity `epsilon`.  The two anti-diagonals
of each length `m`, `1<=m<=L`, have labels

```text
rho=m,        rho=2L-m+1.                       (1.3)
```

Their labels have opposite parity.  Thus each checkerboard contains
exactly one anti-diagonal of each length `1,2,...,L` and has cardinality

```text
|A_epsilon|=1+2+...+L=L(L+1)/2.                (1.4)
```

### THEOREM 1.1 -- CHECKERBOARD TOTAL-DEGREE UNISOLVENCE

Evaluation gives an isomorphism

```text
Q[s,r]_(degree<=L-1)  -->  Q^(A_epsilon).       (1.5)
```

### Proof

Both sides have dimension `L(L+1)/2`.  Suppose a polynomial `F(s,r)` of
total degree at most `L-1` vanishes on `A_epsilon`.  Let `r=rho_L` be the
selected anti-diagonal of length `L`.  The restriction of `F` to this
line is a one-variable polynomial in `s` of degree at most `L-1` with
`L` distinct zeros.  Hence

```text
r-rho_L divides F.                              (1.6)
```

Divide by this factor.  On the selected anti-diagonal of length `L-1`,
the removed factor is a nonzero constant, so the quotient vanishes at
`L-1` distinct points and has degree at most `L-2`.  The next line factor
therefore divides the quotient.  Repeating down the uniquely selected
lines of lengths

```text
L,L-1,...,1                                    (1.7)
```

shows that `F` is divisible by `L` distinct linear forms.  This is
impossible for a nonzero polynomial of degree at most `L-1`.  Thus the
evaluation map is injective and hence an isomorphism.  QED.

## 2. Uniform interpolation on every collision fibre

For a lowest exponent pair `(P,Q)`, note 199 gives

```text
c=(P-L-s)/2,        d=(Q-L+s)/2.                (2.1)
```

Consequently all amplitude points in a collision fibre have one fixed
parity of `s=i-j`.  The fibre is therefore a subset of one of the two
checkerboards (1.2).

### COROLLARY 2.1 -- UNIFORM DEGREE `L-1`

Let `F_(P,Q)` be any missing-edge collision fibre.  The restriction map

```text
Q[s,r]_(degree<=L-1) --> Q^(F_(P,Q))            (2.2)
```

is surjective.  In particular there is a set of `|F_(P,Q)|` monomials
`s^u r^v`, all satisfying

```text
u+v<=L-1,                                       (2.3)
```

whose evaluation minor on the fibre is nonzero.

### Proof

The map (1.5) is an isomorphism.  Compose it with coordinate projection
from the complete checkerboard to the subset `F_(P,Q)`.  The composition
is surjective, so some maximal minor in the monomial basis is nonzero.
QED.

This gives an all-degree proof of the uniform local bandwidth suggested
by the computations after note 200.

## 3. Translation to coefficient rows

Write

```text
C=c+d=(P+Q-2L)/2,       n_0=(P-Q)/2.            (3.1)
```

By Theorem 3.1 of note 199, the complete set of coefficient symbols of
total shift at most `L-1` is related by an invertible degree-triangular
change of basis to all monomials `s^u r^v` with `u+v<=L-1`.  A monomial
`s^u r^v` has leading coefficient representative at shift

```text
(Delta P,Delta Q)=(2u+v,v).                    (3.2)
```

In radial/angular coordinates its leading row is

```text
(q,n)=(C+u+v,n_0+u).                           (3.3)
```

### COROLLARY 3.1 -- LOCAL WIDTH `L`

Every collision fibre has a nonzero coefficient-symbol minor using only radial
orders

```text
C<=q<=C+L-1.                                   (3.4)
```

Indeed, Corollary 2.1 gives full evaluation rank on the complete polynomial
triangle, and the triangular symbol change preserves that rank; one then
selects a maximal coefficient-row minor.  This does not assert that these
local minors are globally disjoint.  The
union of the rows in (3.4) over all fibres is much too small to hold all
`O(L^4)` columns.  Most fibres must be moved to later radial and angular
positions.

## 4. Movable homogeneous wedges

The local blocks can be delayed without losing interpolation.  Since every
amplitude point has `r=i+j>=1`, the set of slopes `s/r` on a fibre is
finite.  Choose a rational `lambda` outside it and put

```text
ell_lambda=s-lambda r,
W_(A,B)(s,r)=ell_lambda^A r^B.                 (4.1)
```

The multiplier is homogeneous and nonzero at every point of the fibre, so
it is an invertible diagonal operation on the value space.  Therefore

```text
W_(A,B) Q[s,r]_(degree<=L-1) --> Q^(F_(P,Q))   (4.2)
```

remains surjective.  All its polynomial degrees lie between `A+B` and
`A+B+L-1`.  Symbol completeness therefore realizes a full-rank local
coefficient block inside the movable radial band

```text
C+A+B <= q <= C+A+B+L-1.                       (4.3)
```

When the fibre contains no point with `s=0`, one may take `lambda=0`; the
monomial multiplier `s^A r^B` gives the literal translated triangle
`(u,v)->(A+u,B+v)`.  Fibres containing `s=0` require a mixed homogeneous
linear form and produce a wedge supported across several angular shifts.
This distinction is essential: a nonhomogeneous multiplier would introduce
lower radial orders and would not justify a block-triangular packing.

### TARGET FILTERED CHECKERBOARD-WEDGE PACKING

Choose `(A_(P,Q),B_(P,Q),lambda_(P,Q))` and local coefficient minors from
the homogeneous spaces (4.2) so that their rows are pairwise disjoint below
`Q_L`.

This target is sufficient for `MISSING-EDGE RECTANGLE SATURATION` and is
strictly more explicit than the lower-set allocation target of note 199:
every local block has radial width `L`, can be delayed by an arbitrary
homogeneous degree, and only the angular wedge and a maximal subminor vary.

## 5. Exact prefix certificates

The script

```text
tools/analyze-missing-edge-layer-bands.py       (5.1)
```

constructs the normalized coefficient matrix of note 199 over a prime
field.  For every frequency prefix `c+d<=C`, it compares a certified
full-rank cutoff with the first cutoff allowed by the selected-row Hilbert
count of note 198.  For every prefix through `L=4`, full rank is certified
no later than two radial orders after that dimension crossing:

```text
L     number of prefixes     maximum certified delay
1             5                         1
2             9                         1
3            13                         2
4            17                         2.                      (5.2)
```

For the complete prefix the certified saturation orders are

```text
L                 1    2    3    4
saturation        5   13   24   40
selected crossing 4   12   24   40.                         (5.3)
```

A full rank modulo `1000003` supplies a characteristic-zero nonzero
minor, so the displayed upper bounds are exact certificates.  A modular
rank deficiency at an earlier order is not used as a characteristic-zero
lower bound.

### TARGET PREFIX REGULARITY BOUND

For every `L` and `0<=C<=4L`, let `H_L(C)` be the first selected-row
dimension crossing for the columns with `c+d<=C`.  Prove

```text
regularity(c+d<=C) <= H_L(C)+2.                (5.4)
```

The complete prefix has `H_L(4L)=P_L=Q_L-L`.  Thus (5.4) would prove the
required terminal saturation for every `L>=3`, with margin `L-2`; the two
small cases are already exact.  The checkerboard theorem supplies the
uniform local width needed for an induction toward (5.4).  The remaining
issue is global filtered packing, not local interpolation.

## 6. Status boundary

Theorem 1.1 and Corollaries 2.1--3.1 are all-degree results.  Formula
(5.2) is finite exact evidence and is not promoted to a theorem for
arbitrary `L`.  In particular, arbitrary translated local triangles have
not yet been packed below `Q_L`; that is the sole new combinatorial target
isolated here.
