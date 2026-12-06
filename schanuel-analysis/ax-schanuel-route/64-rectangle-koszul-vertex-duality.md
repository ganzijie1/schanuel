# Rectangle Koszul resolution and cone-vertex duality

## 1. The finite rectangle is a complete intersection

In the Hamiltonian variables of note 59, the source rectangle is

```text
A_L=K[x,y]/(x^(L+1),y^(L+1)).                     (1.1)
```

Its degree-`b` piece has dimension

```text
h_L(b)=b+1             for 0<=b<=L,
h_L(b)=2L-b+1          for L<=b<=2L.              (1.2)
```

The involution

```text
iota(x,y)=(-x,-y)                                      (1.3)
```

splits it into even and odd boundary-degree sectors.  With

```text
R=K[x^2,xy,y^2],       M=direct_sum_(n>=0)K[x,y]_(2n+1),
```

these are finite quotients of the free Veronese module `R` and the odd MCM
module `M` of note 63.

## 2. Exact parity Koszul complexes

Over `S=K[x,y]`, the regular sequence `x^(L+1),y^(L+1)` gives

```text
0 -> S(-2L-2)
  -> S(-L-1)^2
  -> S
  -> A_L ->0.                                      (2.1)
```

Choose the natural `iota` action on the two Koszul generators, of character
`(-1)^(L+1)`.  Then every map in (2.1) is `iota`-equivariant.

### THEOREM 2.1 -- PARITY KOSZUL EXACTNESS

The `+1` and `-1` eigensubcomplexes of (2.1) are exact complexes of
`R`-modules.  Every term is a direct sum of graded shifts of `R` and `M`.
After replacing each occurrence of `M` by its matrix factorization (2.3) of
note 63, they give explicit free `R`-resolutions of the two parity pieces of
`A_L`.

### Proof

Restriction of scalars from `S` to `R` preserves exactness.  Since the
characteristic is zero, the idempotents

```text
(1+iota)/2,       (1-iota)/2
```

are exact projections, so both eigensubcomplexes remain exact.  Finally
`S=R direct_sum M` as an `R`-module, with a grading shift interchanging the
two summands when its parity is odd.  Splicing in the exact
matrix-factorization resolution of `M` proves the last assertion.

### COROLLARY 2.2 -- NO UNACCOUNTED RECTANGLE VERTEX HOMOLOGY

For the pure quadratic-cone symbol module, the finite rectangle creates no
additional vertex homology beyond the two Koszul truncation relations and
the odd Veronese matrix factorization.  In particular, its complete stable
Betti data are determined by `L` and its parity.

This is stronger than reflexive exactness: it includes the finite-length
module at the cone vertex.

## 3. Explicit finite-length corrections

Write

```text
R_n=S_(2n),       dim R_n=2n+1,
M_n=S_(2n+1),     dim M_n=2n+2.                    (3.1)
```

The degree-`b` tail before the upper cutoff is the truncation

```text
N_(2m)=R_(>=m),
N_(2m+1)=M_(>=m).                                 (3.2)
```

### THEOREM 3.1 -- VERTEX LENGTH FORMULA

The discrepancy between a tail and its reflexive hull has length

```text
length(R/R_(>=m))=m^2,
length(M/M_(>=m))=m(m+1).                         (3.3)
```

### Proof

Using (3.1),

```text
sum_(n=0)^(m-1)(2n+1)=m^2,
sum_(n=0)^(m-1)(2n+2)=m(m+1).
```

These are exactly the discarded finite-degree pieces.  No local cohomology
term remains unspecified.

## 4. Gorenstein reflection is exact

The socle of `A_L` is `x^L y^L`.  Define

```text
<f,g>=[x^L y^L](fg).                               (4.1)
```

### THEOREM 4.1 -- RECTANGLE SELF-DUALITY

The pairing (4.1) is perfect and restricts perfectly to each parity sector.
It pairs boundary degree `b` with `2L-b` and Hamiltonian weight `e` with
`-e`.  In particular,

```text
<y^L,x^L>=1.                                       (4.2)
```

### Proof

Every rectangle monomial `x^i y^j` has the unique complementary monomial
`x^(L-i)y^(L-j)`.  Their degrees sum to `2L`, so they have the same parity,
and their weights `(i-j)` and `(L-i)-(L-j)` are opposite.  This proves all
claims.

The Koszul complex (2.1) is self-dual up to the shift `2L+2`; after the
Veronese split and matrix-factorization splice, this is the algebraic source
of the reflected boundary differential predicted in note 59.

## 5. Frequency-box tensor product

Tensor (1.1) with the frequency complete intersection from note 60:

```text
B_L=A_L tensor K[X,Y]/(X^B,Y^B).                  (5.1)
```

It is again Artinian Gorenstein.  Its perfect pairing is the tensor product
of (4.1) with the frequency Macaulay pairing.  The rational anchor dual is

```text
y^L Phi_(-1/2)(X)Phi_(-2/3)(Y),                    (5.2)
```

up to the `x,y` convention exchanging the two angular charts.  Both `Phi`
factors are units, as proved in note 60.

### COROLLARY 5.1 -- GEOMETRIC EXTREMAL NONVANISHING

Inside the source Gorenstein box, the lowest-weight anchor vector is
nonzero and has the nonzero complementary highest-weight vector `x^L`.
No cone-vertex or rectangle-truncation phenomenon can annihilate this
pairing.

This does not yet prove that the jet row space is an isotropic/self-adjoint
subcomplex for (5.1).

## 6. The remaining comparison map

Notes 58, 62, and 63 identify the associated-graded ingredients of the
actual boundary restriction matrix with those of the complex above:

```text
Hamiltonian degree pieces  <-> S_b,
frequency annihilator      <-> ordinary Weyl chains,
odd/even tails             <-> M/R,
upper reflection           <-> Gorenstein duality.
```

One compatibility is still required.

### TARGET SYMBOL-COMPARISON

Construct a filtered chain map from the actual centered Stirling row
complex to the parity Koszul--matrix-factorization complex such that:

1. its associated-graded map is the identifications above;
2. it is an isomorphism through the last nonsaturated radial block;
3. its transpose agrees with the Gorenstein pairing (4.1) tensored with the
   frequency Macaulay pairing;
4. its triangular diagonal is a nonzero constant in the integral Stirling
   basis.

Because the filtration is finite, an associated-graded isomorphism implies
an isomorphism of the filtered complexes.  Condition 4 is needed to retain
arithmetic height control when undoing the Appell normalization.

## 7. Consequence

The former `VERTEX-SATURATION` target has been proved for the complete
symbol module.  Full one-center normality is now reduced to
`SYMBOL-COMPARISON`, not to an unknown local-cohomology calculation:

```text
SYMBOL-COMPARISON
 -> exact `4,2` boundary resolution including the vertex
 -> one-center Hilbert formula
 -> self-dual terminal class
 -> lowest-weight anchor survival modulo frequency-unit stability.
```
