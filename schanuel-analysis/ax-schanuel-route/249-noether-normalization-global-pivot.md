# Noether normalization and the global opposite-pivot lattice

## 1. The fixed finite-module model

Let `X` denote either the fixed projective model of `W` in note 244 or of
`Y` in note 247. After replacing the chosen ample bundle by one fixed
Veronese power, homogeneous Noether normalization gives a finite graded
map

```text
B=O_K[z_0,...,z_d] -> A,       d=dim X,                    (1.1)
```

after inverting one fixed integer. Choose once and for all homogeneous
`B`-module generators `e_1,...,e_r` of `A` and generators of

```text
A^dagger=Hom_B(A,B).                                      (1.2)
```

The rank `r`, all generator degrees, the different, and the excluded
vertical divisor depend only on `X`, not on `V,T,S`.

### THEOREM 1.1 -- COLUMNWISE NOETHER HEIGHT

Every degree-`V` coordinate monomial on the original projective model has
a representative in

```text
direct_sum_j B_(V-deg e_j)e_j                              (1.3)
```

whose individual coefficients have logarithmic height `O_X(V+log(V+2))`.
The analogous statement holds in the dual module (1.2). The same bound
holds for one column of any fixed-band multiplication or duality map.

### Proof

Multiplication by each original coordinate is represented on the fixed
finite generating module by a matrix whose entries are homogeneous
polynomials of bounded degree and fixed height. A degree-`V` monomial is
obtained by at most `V` such multiplications. At every archimedean place,
submultiplicativity bounds the logarithmic norm of the product by `O_X(V)`;
expanding its polynomial entries adds only the logarithm of the number of
degree-`V` base monomials, namely `O_X(log(V+2))` per coefficient. At
finite places, each multiplication introduces only the fixed denominator
and different, hence total valuation `O_X(V)`. The dual assertion follows
from the fixed presentation of `A^dagger`. QED.

The point is columnwise rather than determinantwise control. The number
of base monomials is `asymp V^d`, but it does not multiply the height of
one normalized column.

## 2. Cohomology does not force a rank factor

For all twists beyond a fixed regularity, (1.3) presents global sections
by direct sums of polynomial spaces `B_n`. The latter have their monomial
lattices and no higher cohomology. The finitely many lower twists are
absorbed into the fixed constant.

The curvilinear thickening has the graded filtration

```text
gr A_T = direct_sum_(q=0)^(T-1) z^q O_X.                  (2.1)
```

Thus its associated-graded global model consists of `T` copies of the
same Noether lattice. Passing through the extension data costs at most
`O_X(T)` if the comparison is a bounded-band triangular chain map. It
does not intrinsically cost `T V^d` or the rank of the full section
space.

### COROLLARY 2.1

The passage from sheaves to global sections in Target 4.1 of note 248 can
be performed in fixed arithmetic lattices with column height

```text
O_X(V log(V+2)+T),                                        (2.2)
```

provided the opposite Gorenstein flag is represented by a bounded-band
filtered chain map in the Noether bases.

The harmless `V log V` form is retained to match the divided-power and
Jacobi gauges used elsewhere, although Theorem 1.1 itself is linear up to
`log V`.

## 3. Compatibility with the tensor Newton pivot

Tangential Hasse polarization acts on the polynomial base monomials by
tensor lower-set shifts. Notes 235 and 237 show that the corresponding
Pascal comparison preserves every reverse pivot and its primitive pivot
coordinate. The active normal factor is the anti-diagonal Gorenstein
pairing of note 248, while note 241 separates its `O_X(T)` divided-power
gauge from the tangential frequency lattice.

Consequently, if the sheafwise pointed Rees comparison admits a chain map
whose associated graded is exactly this tensor shift times the
anti-diagonal normal pairing, its opposite terminal vector is one column
of a product of:

1. fixed Noether multiplication/duality matrices;
2. tensor Pascal/Stirling reverse-pivot matrices; and
3. the length-`T` bounded-band normal extension.

Theorem 1.1 and the bounds already proved in notes 193, 221, 235, and 241
then give precisely (4.1) of note 248, without a factor `V^d`.

## 4. The remaining chain-map statement

### TARGET 4.1 -- FILTERED NOETHER--GORENSTEIN CHAIN MAP

Construct, over the fixed arithmetic Noether model, a filtered chain map
between the pointed Rees complex and its Gorenstein adjoint such that:

```text
gr(Phi) = tensor Pascal/Hasse map x anti-diagonal socle map, (4.1)
```

and every off-diagonal block changes Noether degree and normal order by a
bounded amount with fixed arithmetic height.

The requirement on off-diagonal blocks is essential. A merely
quasi-isomorphic perfect complex can be conjugated by an integral
unitriangular matrix with arbitrarily large archimedean entries, exactly
the counterexample in note 248.

### REDUCTION 4.2

Target 4.1 implies the Bounded Global Opposite-Pivot Realization of note
248. Hence it implies the pointed-height estimates in notes 244 and 247
and completes their product-formula contradictions.

### Proof

The associated-graded reverse pivot is primitive by notes 237 and 248.
Bounded-band filtered lifting expresses its lift as one column of the
three types of matrices in Section 3. Theorem 1.1 bounds the global
Noether factors, note 241 bounds the normal lift, and the Jacobi/Smith
bounds control the terminal rank-two factor. Summing their logarithmic
operator norms gives

```text
O_X(U log(U+2)+V log(V+2)+T+log(S+1)),                    (4.2)
```

with `U=0` on the toric cylinder. Local primitive duality removes all
additional finite-prime elementary divisors, and note 245 cancels the
remaining total boundary determinant. QED.

## 5. Relation to general slope theorems

Arithmetic Hilbert--Samuel estimates and general maximal-slope tensor
inequalities control total section lattices or extremal slopes under
specified morphisms. They do not select the particular opposite pivot in
this varying filtered complex. Note 248's hyperbolic example shows why no
formal appeal to self-duality can do so.

Noether normalization contributes something more specific here: a
fixed-rank arithmetic recurrence for each candidate pivot column. The
only remaining issue is proving that the actual Rees/Gorenstein
comparison respects that recurrence in bounded-band form.

## 6. Status

Global cohomology has been reduced to a fixed finite-module normal form,
so a factor equal to the Hilbert state count is not inevitable. The open
statement is now the explicit filtered chain-map compatibility in Target
4.1, rather than an unrestricted maximum-slope theorem.
