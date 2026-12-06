# Algebraic approximation and the affine logarithm obstruction

## 1. The critical transcendence-degree-one case

Let `c=(log(2),log(3))`. Both coordinates are transcendental by
Hermite--Lindemann, and they are `Q`-linearly independent by unique
factorization. If they are algebraically dependent, then

```text
trdeg_Q Q(c_1,c_2)=1.
```

Thus the first unresolved case of `LOG-AI` is exactly the critical
transcendence-degree-one case.

Massold's approximation theorem makes the exponent balance explicit. For a
nonalgebraic point whose Zariski closure has dimension `r`, it supplies,
along an infinite sequence of parameters `D`, algebraic points on that
closure with

```text
degree  <= D^r,
height  <= O(D^r),
-log(distance) >= Omega(D^(r+1)).
```

For `r=1` the approximation gain and the elementary number-field norm cost
are both quadratic in `D`. Constants and logarithmic losses decide the
argument. For `r>=2`, the naive norm cost `O(D^(2r))` dominates the
approximation exponent `D^(r+1)`. A higher-dimensional proof therefore
needs an interpolation determinant or multiplicity estimate.

Massold's paper is a preprint and is used here only to expose the general
exponent scale. The degree-one logarithmic case was treated directly in a
refereed source by Roy and Waldschmidt.

## 2. The Roy--Waldschmidt boundary theorem

Put

```text
L = { z in C : exp(z) is algebraic }.
```

Roy--Waldschmidt prove, using simultaneous algebraic approximation and
Laurent interpolation determinants, the following consequence of their main
linear-algebraic-group theorem.

### RESULT RW-Q2

Let `V` be the zero set of a homogeneous polynomial of degree at most two
over `Q`, and let `lambda in V` have all coordinates in `L`. Then either

1. `lambda` lies in a `Q`-rational vector subspace contained in `V`; or
2. `Q(lambda)` has transcendence degree at least two.

Consequently, if `lambda_1,...,lambda_n` are `Q`-linearly independent
logarithms of algebraic numbers and generate a field of transcendence degree
one, no nonzero homogeneous quadratic form over `Q` can vanish at
`lambda`.

This proves a nontrivial part of `LOG-AI` and validates the architecture

```text
transcendence-degree defect
-> simultaneous algebraic approximation
-> interpolation determinant
-> algebraic-group zero estimate
-> contradiction.
```

## 3. Why this does not prove that log(2)log(3) is irrational

If `log(2)log(3)=q in Q`, the defining polynomial is

```text
X_1 X_2 - q.
```

It is quadratic but not homogeneous. Theorem `RW-Q2` does not apply.
Homogenizing requires a third coordinate equal to `1`:

```text
X_1 X_2 - q X_0^2.
```

But a nonzero algebraic number cannot be the logarithm of an algebraic
number: Hermite--Lindemann says that its exponential is transcendental.
Thus `1` is not in `L`.

Adding the available period `2 pi i=log(1)` does not repair this:
substituting it for `X_0` changes the claimed relation to
`log(2)log(3)=q(2 pi i)^2`.

This is the **affine logarithm obstruction**. The known algebraic-group
method controls cones through the origin, whereas irrationality of a product
asks whether the logarithm point meets an affine level set.

## 4. Period translations

The exact branches are

```text
(c_1+tau n_1, c_2+tau n_2),
tau=2 pi i,  n in Z^2.
```

If `R(c)=0`, every translated point satisfies `R(X-tau n)=0`. Thus the
relation does repeat over the period packet after translating its
coefficients. At an algebraic proxy `rho` for `tau`, the polynomials
`R(X-rho n)` have algebraic coefficients.

This does not yet finish the determinant. If the algebraic proxy for `c`
is chosen on its Zariski closure, the same relations make the arithmetic
determinant vanish, so the product formula gives no lower bound. A usable
determinant must have high-order rank loss at the true packet but remain
nonzero after a controlled transverse algebraic displacement. This is a
confluent, transverse interpolation problem.

## 5. Equivalent mixed rank-one formulation

The affine obstruction can be written without homogenization. If
`c_1 c_2=q`, then

```text
M_q = [ 1    c_1 ]
      [ c_2  q   ]
```

has rank one. Roy--Waldschmidt's Theorem 0.1 treats low-rank matrices whose
entries lie in `C_K intersect K`, where `C_K` consists of logarithms of
elements of `K`. It cannot be applied to `M_q`, because the algebraic
entries `1` and `q` are not nonzero logarithms of algebraic numbers.

Their main theorem does allow a mixed group `G_a^d0 x G_m^d1`, but after
quotienting the dependent additive pair `(1,q)` the parameters are

```text
d0=1, d1=2, n=1, d=3=2n+1.
```

This is the first allowed boundary case, not a contradictory one. The
Clifford linearization used for homogeneous quadrics mixes the additive and
multiplicative entries and therefore does not preserve the block structure
required by the mixed-group theorem.

### TARGET MIXED-RANK-2

Let `K` have transcendence degree one over `Q`, and let `u,v in K` be
`Q`-linearly independent logarithms of algebraic numbers. Prove that for
nonzero algebraic `a,b`,

```text
det [ a  u ]
    [ v  b ] != 0.
```

The special case `(a,b,u,v)=(1,q,log(2),log(3))` proves that
`log(2)log(3)` is irrational. A theorem asserting that the matrix lies in a
`Qbar`-defined linear space of singular matrices would suffice: every
maximal linear space of singular `2 x 2` matrices has a common kernel or a
common cokernel, which here would force one logarithm to be algebraic.

Thus the missing improvement is a strict result at `d=2n+1` for a mixed
additive--multiplicative matrix, not a new classification of homogeneous
quadrics.

## 6. The precise determinant target

### TARGET AFF-LOG-DET

Assume `c_1 c_2=q in Q`. Construct algebraic approximants to the affine
conic `W_q: X_1X_2=q`, algebraic approximants to `2 pi i`, and a
confluent determinant `Delta_D` such that

```text
0 < |Norm(Delta_D)|,
log |Delta_D| <= -A D^2 + o(D^2),
log |Norm(Delta_D)| >= -B D^2 + o(D^2),
A > B.
```

The determinant must include a transverse derivative to avoid vanishing on
`W_q`. The modular Picard--Fuchs realization is relevant precisely here:
its bounded-denominator `q`-expansion may reduce `B`, while logarithmic
monodromy supplies period translations that can increase `A`.

This target sharpens `LOG-DET`: it identifies the missing datum as an
affine constant and fixes the required quadratic scale.

## 7. Consequence for the full route

```text
homogeneous low-degree defects
    Roy--Waldschmidt / algebraic subgroup method
affine level-set defects
    AFF-LOG-DET + arithmetic normalization
higher-dimensional defects
    multiplicity estimates + determinant amplification
general isolated exponential systems
    truncated arithmetic monodromy
```

Ax--Schanuel continues to classify positive-dimensional functional
exceptions. The new arithmetic theorem needed for numerical Schanuel is an
affine strengthening of the logarithmic algebraic-subgroup method, not
another functional transcendence statement.
