# Block moment rank and the logarithmic Gauss exception

## 1. The associated-graded moment matrix

At a smooth noncharacteristic point, let `a` be the radial frequency form
and let `v_1,...,v_(m-1)` span the tangent frequency forms. For columns

```text
(b,nu),       0<=b<=U,       nu in [-V,V]^m,               (1.1)
```

the generic divided row with radial order `q` and tangent multi-index
`kappa` is

```text
binom(q,b)(a dot nu)^(q-b)
 product_j(v_j dot nu)^(kappa_j).                          (1.2)
```

This is the finite block-observability model underlying Target 4.1 of
note 254.

## 2. Exact aligned-frame rank

Assume after relabeling that the tangent forms are the first `m-1`
coordinate projections and that the last coefficient of `a` is nonzero.
Take the complete tangent Newton packet

```text
0<=kappa_j<=2V.                                            (2.1)
```

### THEOREM 2.1 -- ALIGNED BLOCK PERFECTNESS

For every

```text
T<=(U+1)(2V+1),                                            (2.2)
```

the rows (1.2) with `0<=q<T` and (2.1) are independent. The
rank increment at every radial order is exactly `(2V+1)^(m-1)`.

### Proof

Apply the tensor Newton interpolation matrix in the first `m-1`
frequency coordinates. It is integral unitriangular and separates every
fixed tuple `(nu_1,...,nu_(m-1))`. On such a fibre, (1.2) becomes the
confluent univariate moment matrix for the `2V+1` distinct nodes

```text
a_1nu_1+...+a_(m-1)nu_(m-1)+a_m nu_m,                     (2.3)
```

each with multiplicity `U+1`. The exponential system at distinct nodes
is perfect, so its first `(U+1)(2V+1)` divided rows are independent.
Taking the direct sum over all tangent tuples proves the theorem. QED.

Thus the natural observability-string length is `O(UV)`, not `O(V)` and
not the full source dimension `O(UV^m)`.

## 3. Computed generic profiles

The script

```text
tools/analyze-block-observability.py
```

computes (1.2) modulo a large prime with an injective radix-separated
radial form. It gives the following saturation orders:

```text
(m,U,V,K)=(2,1,1,1): 9,
(2,2,1,2):           9,
(2,2,2,4):          15,
(3,1,1,1):          14 with the last block partial,
(3,2,1,2):           9.                                   (3.1)
```

In the complete tangent packets, these equal
`(U+1)(2V+1)` exactly. Every preterminal increment equals the tangent
block size. These computations verify the finite model only; they are not
used as evidence for a universal transcendence statement.

## 4. The actual tangent frame

For a general tangent hyperplane, a linear change sends the Cartesian
frequency grid to an oblique grid. A rectangular tangent Newton packet is
not invariant under this change. Consequently Theorem 2.1 does not follow
from the noncharacteristic determinant `dh(a)!=0` alone.

For fixed `(U,V,T)` choose a maximal minor of (1.2). Its determinant is a
polynomial in the frame entries and is nonzero by Theorem 2.1. Hence rank
failure defines a proper algebraic subset

```text
Z_(U,V,T) subset Gr(m-1,m)                                 (4.1)
```

of tangent hyperplanes. Let

```text
gamma_W:W --> Gr(m-1,m)                                   (4.2)
```

be the logarithmic Gauss map of the invariant image of `W`.

### REDUCTION 4.1 -- GAUSS-MAP DICHOTOMY

If `gamma_W(W)` is not contained in `Z_(U,V,T)`, the generic block jet
map has the maximal rank required in (4.2) of note 254. If it is contained
for every member of an asymptotic sequence with `T=o(UV)`, the remaining
problem is to classify the persistent exceptional locus

```text
Z_infinity=intersection_eventually Z_(U,V,T).              (4.3)
```

## 5. Geometric target

Note 284 proves that finite toric stabilizer is equivalent to generic
finiteness of the logarithmic Gauss map.  This is weaker than the target
below: a generically finite Gauss image may still lie in a prescribed
proper determinantal subvariety.  In any case Notes 265--266 subsequently
proved the needed two-frequency rank directly, so this target is no longer
the active arithmetic bottleneck.

### TARGET 5.1 -- PERSISTENT GAUSS EXCEPTIONS ARE TORIC

Prove that every positive-dimensional irreducible variety whose
logarithmic Gauss image lies in `Z_infinity` has a constant rational
conormal direction. Equivalently, it is foliated by a positive-dimensional
algebraic subtorus, after passing to the fixed characteristic flag.

Such a conclusion feeds directly into the Ax--Schanuel exceptional-
intersection dichotomy: finite characteristic contact restores the full
frame, while infinite contact is the additive-cylinder/toric branch of
notes 246--247.

### REDUCTION 5.2

Target 5.1 supplies the rank part of Target 4.1 in note 254. The only
remaining part of that target would then be the normalized arithmetic
lower bound for a maximal minor.

## 6. Why this is a sharper target than generic perfectness

Fibrewise Hermite--Pade perfectness controls the radial matrix after the
tangent fibres have been separated. The actual issue is whether the
degree-`O(V)` tangent output module separates enough fibres uniformly in
the moving Gauss frame. Equation (4.3) records precisely the frames where
it does not. Classifying this persistent algebraic rank defect is an
exceptional-intersection problem, and is therefore naturally aligned with
the Ax--Schanuel route rather than an arbitrary matrix-height conjecture.
