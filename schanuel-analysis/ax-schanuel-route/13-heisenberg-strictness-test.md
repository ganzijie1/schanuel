# Heisenberg strictness test

## 1. Why a noncommutative lift is tempting

The mixed Roy--Waldschmidt parameters for a hypothetical relation
`log(2)log(3)=q` sit at the equality case `d=3=2n+1`. Their strict
alternatives do not fire because the torus supplies no pure additive
subgroup direction. A two-step unipotent group has a central commutator
direction and is the first natural place where such strictness could appear.

The integral Heisenberg group

```text
(x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy')
```

has exactly this shape. The existing `ganzijie1-schanuel` audit constructs
two noncommuting integral nilpotents, computes the full
Chevalley--Eilenberg complex, and finds a primitive nonboundary class in a
resonant `p^4` block. Its checker has been rerun in this workspace and all
Smith-normal-form, Frobenius, and mapping-fibre assertions pass.

## 2. A genuine path torsor carrying log(2) and log(3)

On `P1-{0,1,infinity}`, take

```text
omega_0=dt/t,       omega_1=dt/(1-t)
```

and the path from the tangential base point at zero to `z=1/3`. With the
standard regularization, its depth-one periods are

```text
A = integral omega_0 = log(1/3) = -log(3),
B = integral omega_1 = -log(2/3) = log(3/2).
```

Thus `log(3)=-A` and `log(2)=-(A+B)`. The depth-two ordered iterated
integrals `I_ij` satisfy the shuffle identities

```text
2 I_00=A^2,
I_01+I_10=AB.
```

The truncated path torsor therefore has an explicit Heisenberg quotient
with period matrix

```text
[ 1  A  I_01 ]
[ 0  1  B    ]
[ 0  0  1    ].
```

This supplies the geometric noncommutative monodromy missing from the
abstract integral CE model, at least at the Betti--de Rham level. Integral
`p`-adic comparison and the exact terminal return remain separate tasks.

## 3. RESULT: the target relation is invisible to the primitive centre

The assumed product relation becomes

```text
q=log(2)log(3)=A(A+B)=2 I_00+I_01+I_10.
```

This is the symmetric, decomposable part of the depth-two shuffle algebra.
The primitive Heisenberg central coordinate is represented by the
antisymmetric combination

```text
I_01-I_10.
```

Equivalently, the product lies in `Sym^2 H^1`, whereas the commutator lies
in `Lambda^2 H^1`. The primitive projection kills products. Hence the
survival of a central Heisenberg cohomology class does not by itself use, or
contradict, the hypothesis that `log(2)log(3)` is algebraic.

This is a representation-theoretic obstruction, not a missing choice of
path or basis. A change of the two depth-one generators preserves the
decomposition into symmetric products and the free-Lie commutator.

## 4. Comparison with the exact integral candidate

The verified `ganzijie1-schanuel` model proves:

1. two nilpotents have a rank-one central commutator;
2. the ordinary two-variable Koszul complex is invalid, while the
   Heisenberg CE differential squares to zero;
3. a primitive mixed class survives in integral degree-two cohomology;
4. the only divided-power anomaly is an explicit `Z/2`;
5. the complete alternating `F/V/return` valuation is zero.

Items 3 and 5 must be kept distinct. Cohomological survival prevents
cancellation, but zero return provides no positive arithmetic height with
which to beat the product formula. Section 3 adds a second separation: the
surviving primitive class is not the symmetric product whose algebraicity
is being tested.

## 5. Consequence for the modular-form route

The existing CDT Hadamard system cannot supply the missing strictness for
`log(2)log(3)`. Its exact audit gives

```text
analytic conformal exponent <= 1.4598839219...,
denominator exponent         = 4.
```

The inequality has the wrong sign, and the denominator exponent is proved
exact rather than estimated crudely. Polynomial traces, symmetric powers,
and invariants of the same local system also lose the logarithmic label.

Thus modular forms remain useful only if a genuinely different variation
changes the arithmetic type or supplies an embedding-weighted positive
return. CM, low-level Hecke symmetry, and optimization inside the old
four-dimensional Hadamard tensor space have all been excluded.

## 6. Revised strictness target

### TARGET FRAMED-SYM-RETURN

Construct a depth-two arithmetic variation with:

1. a branch-framed open coefficient equal to
   `2 I_00+I_01+I_10=log(2)log(3)`;
2. integral Betti, de Rham, and finite-place lattices;
3. a confluent determinant that remains nonzero after algebraic
   specialization of the affine value `q`;
4. a strictly positive terminal height after charging the `Z/2`, divided
   powers, comparison indices, and all `F/V` returns;
5. analytic capacity strictly larger than its exact denominator type.

Passing to the primitive commutator, to a pure Tate quotient, or to a
monodromy-invariant contraction is not allowed: each operation discards the
symmetric open coefficient. This target states the additional structure
that a new modular or unipotent construction must actually deliver.

## 7. Implication for Schanuel

The test clarifies the arithmetic-specialization gap in the full
Ax--Schanuel route. Positive-dimensional exceptional intersections are
controlled by functional geometry, and noncommutative path torsors can
create genuine primitive classes. Neither fact controls a framed
decomposable period at one numerical point. The remaining theorem must
retain open symmetric coefficients while producing arithmetic positivity;
ordinary motivic closure removes precisely the data that Schanuel needs.
