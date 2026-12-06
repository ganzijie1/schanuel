# Terminal Hasse saturation: a counter-audit

## 1. The issue

Notes 237--239 treated the passage from ordinary derivatives to Hasse
coefficients as an upper-unitriangular comparison after extracting the
diagonal factorials.  They then asserted that a primitive terminal Plucker
coordinate differs from the corresponding source pivot only by a unit.

This assertion is false for a partial terminal minor.  If the selected row
set is

```text
S={S_1<...<S_r},
```

then the ordinary-derivative and Hasse minors differ by

```text
prod_(i=1)^r S_i!.                                        (1.1)
```

The finite-place valuation of (1.1) depends on `S`.  It is not a fixed
determinant-line gauge and cannot be removed as a unit of the primitive
partial Plucker lattice.

## 2. A decisive sanity check

Let `E` be any `R`-dimensional exponential-polynomial space for which the
first `R` Taylor rows at a point form an isomorphism, and put

```text
L=ker(J^[0],...,J^[T-1]),       dim L=R-T.                 (2.1)
```

This subspace exists identically and every element of it has a zero of
order at least `T`.  Its codimension is only `T`, hence `T/R` can tend to
zero.  The argument of notes 238--239 would give

```text
h_Gr(L)=O(T H)
```

but an archimedean terminal gain of order

```text
(R-T) T log(T/V).                                         (2.2)
```

In the parameter range used there, (2.2) dominates `T H`, producing a
product-formula contradiction to the existence of the explicit subspace
(2.1).  Therefore some omitted arithmetic term must have precisely the
terminal scale.

That term is (1.1), together with the associated partial confluent
Vandermonde content.  For Hasse coefficients, Cauchy's estimate produces
the apparent factor `1/S_i!` at infinity.  At finite places its denominator
contributes `log(S_i!)`; replacing Hasse rows by integral ordinary
derivative rows removes both contributions at once.  A full Wronskian may
redistribute this content through its discriminant formula, but a selected
terminal factor cannot do so without controlling the complementary minor.

## 3. Exact complement identity

Complete a basis of `L` to a basis of `E`.  In every Laplace term of the
full Wronskian, the terminal row set `S` and its complement `S^c` satisfy

```text
sum_(i in S) i + sum_(j in S^c) j = R(R-1)/2.              (3.1)
```

The factorial version is equally exact:

```text
prod_(i in S) i! * prod_(j in S^c) j!
 =prod_(k=0)^(R-1) k!.                                    (3.2)
```

Thus the terminal Cauchy slope can be transferred to the complementary
minor, but it is not destroyed.  Small *dimension* of the complement does
not make its weighted height small: `q` complementary rows may carry
weight as large as `qR`, and with `q>=T` this is already of order `RT`, the
claimed gain.

## 4. Corrections to the previous notes

1. The abstract pivot invariance in note 237 is valid only after fixing a
   genuinely integral unitriangular endomorphism of one lattice.  It does
   not authorize row-dependent division by `S_i!` in a partial Plucker
   coordinate.
2. The small-codimension kernel-height theorem in note 238 remains valid
   for the source kernel.  Its comparison with the terminal Hasse lattice,
   equations (4.5) and the claimed closure of the arithmetic gate, does
   not.
3. Theorems 3.1--5.1 of note 239 are not proved.  In particular the
   high-envelope branches are reopened.
4. This is the same arithmetic obstruction computed explicitly for the
   aligned two-frequency packet in note 269.

## 5. What would be sufficient

A valid replacement must provide information not possessed by the formal
local kernel (2.1).  Any one of the following would suffice:

* a bound on the **weighted** complementary Plucker slope, not merely its
  codimension;
* a second smallness source surviving integral normalization, analogous to
  the approximation-error branch in the proof that `mu(pi)=2`;
* an arithmetic restriction on the global kernel showing that its terminal
  lattice is strictly more divisible than the universal confluent lattice.

Negative predimension and near-full terminal rank alone do not provide any
of these.

