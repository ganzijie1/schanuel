# Frobenius p-rank defect from a transcendence-degree drop

## 1. Arithmetic model of a hypothetical counterexample

Let

```text
K=F(c_1,...,c_m,y_1,...,y_m),  y_i=exp(c_i),
r=trdeg_F K < m,
```

where `F` is a number field containing the coefficients of a transverse
simple system. Choose a finitely generated integral `O_F`-model with
fraction field `K`. For almost all vertical primes, a component of the
special fiber has a function field `L` of characteristic `p` and
transcendence degree `r` over a perfect residue field.

The purpose of reduction is not to specialize the complex exponential
identity. It is to turn the assumed dimension defect into exact finite
characteristic linear algebra.

## 2. Why number-field Fermat congruences do not extend

### LEMMA 2.1 (generic-residue obstruction)

Let `R` be a characteristic-zero valuation ring with residue field of
characteristic `p`, and let `y` be a unit. For every positive `n`,

```text
y^(1+p^n) = y  (mod p)
```

holds if and only if the residue `bar(y)` satisfies

```text
bar(y)^(p^n)=1.
```

In particular the congruence fails when `bar(y)` is transcendental over the
prime field.

### Proof

Reduction gives

```text
y^(1+p^n)-y = y(y^(p^n)-1).
```

Since `y` is a unit, the reduction vanishes exactly under the displayed
condition. QED.

This is the vertical-place form of the obstruction already visible in the
failure of `p`-integrability of the exponential foliation. A residue in a
number field is contained in a finite multiplicative group; a generic
function-field residue is not. Therefore ordinary Fermat point content
cannot be imported into `DIL-AI` or `MDIL-SMALL`.

## 3. The exact p-rank saving

### THEOREM 3.1 (Frobenius degree)

Let `k` be perfect of characteristic `p` and let `L/k` be a finitely
generated field of transcendence degree `r`. Then for every `n>=1`,

```text
[L:L^(p^n)] = p^(nr).
```

### Proof

A separating transcendence basis `t_1,...,t_r` is a `p`-basis of the
purely transcendental part. The monomials

```text
t_1^a_1 ... t_r^a_r,  0<=a_i<p^n,
```

form a basis over the `p^n`-th-power subfield. A finite separable extension
does not change the `p`-rank. Equivalently,

```text
dim_L Omega_(L/k) = r
```

and iteration of Frobenius multiplies the degree by `p^r` at each step.
QED.

### COROLLARY 3.2 (torus-box rank defect)

For any `m` elements `z_1,...,z_m` of `L`, the `p^(nm)` monomials

```text
z_1^a_1 ... z_m^a_m,  0<=a_i<p^n,
```

span a vector space of dimension at most `p^(nr)` over `L^(p^n)`. If
`r<m`, their relative rank defect is at least

```text
p^(nm)-p^(nr),
```

and their count-to-rank ratio is `p^(n(m-r))`.

### THEOREM 3.3 (coordinate-free Frobenius bundle)

Let `X` be a smooth scheme of relative dimension `r` in characteristic `p`.
The `n`-fold relative Frobenius is finite flat of degree `p^(nr)`. Hence

```text
F^n_* O_X
```

is locally free of rank `p^(nr)`. The rank defect in Corollary 3.2 is
therefore intrinsic: it is the vanishing of exterior powers above the rank
of this Frobenius bundle, not an artifact of a chosen transcendence basis.

This is the smooth relative-Frobenius form of Kunz's theorem; see the Stacks
Project, Lemma 50.19.5 (tag `0FW2`) and Lemma 51.17.6 (tag `0EC0`).

This is the first object in the route where the assumed Schanuel defect
`r<m` appears as an exact exponentially amplified rank gap rather than as a
desired analytic saving.

## 4. Explicit rank-one model

Take `L=F_p(t)`, `r=1`, and two torus elements

```text
z_1=t,  z_2=t+1.
```

The `p^2` products `t^a(t+1)^b`, `0<=a,b<p`, lie in the `p`-dimensional
`L^p`-space with basis `1,t,...,t^(p-1)`. Writing

```text
f(t)=sum_(beta=0)^(p-1) t^beta g_beta(t^p)
```

gives the Cartier-coordinate matrix explicitly. The checker

```text
python ax-schanuel-route/tools/check-frobenius-prank-defect.py
```

verifies this decomposition for `p=3,5,7`, including the full-rank basis
columns and the generic-residue failure in Lemma 2.1.

## 5. Why the p-rank theorem is not yet the lift

The coefficients of the dependencies in Corollary 3.2 lie in
`L^(p^n)`, not in the constant residue field. Three tempting shortcuts fail:

1. The field trace of a nontrivial purely inseparable extension is zero, so
   an ordinary trace pairing cannot extract constant coefficients.
2. The norm is nonzero but multiplicative; it does not preserve the additive
   Frobenius-linear dependency needed for an interpolation determinant.
3. Choosing an arbitrary `p`-basis and lifting its coordinate matrix to
   characteristic zero introduces denominators and basis-change heights
   that have not been bounded uniformly in `p` and `n`.

Thus the theorem does not contradict the nonzero complex Vandermonde
determinants in `15-coordinatewise-dilation-packet.md`. They live before a
Cartier-coordinate projection, while the rank defect appears only after
restriction of scalars along Frobenius.

## 6. The new arithmetic bridge

### TARGET CARTIER-LIFT

For good reductions of the finitely generated field of a hypothetical
transverse simple zero, construct a functorial integral Cartier/Hasse complex
with all of the following properties:

1. its special-fiber rank is at most `p^(nr)` for a `p^(nm)` torus box;
2. its characteristic-zero determinant maps to a nonzero
   tensor-confluent minor after quotienting genuine subgroup collisions;
3. its Smith/denominator and basis-change cost is strictly smaller than the
   amplified gain `n(m-r) log p` per independent block;
4. the construction is compatible across enough primes to yield a global
   product-formula contradiction.

The complex must also account for the additive coordinates. Reduction of
the dilation `[p](x,y)=(px,y^p)` sends `x` to zero rather than to `x^p`; this
is exactly the arithmetic-curvature term that a Cartier or divided-Frobenius
lift must record rather than discard.

## 7. Geometric technologies that could supply the lift

Crystalline/de Rham--Witt theory, arithmetic jet spaces, delta-rings, and
prismatic Frobenius all provide integral ways to compare an object with its
Frobenius pullback. They are relevant only if they produce the four clauses
of `CARTIER-LIFT`; a formal Frobenius action without a saturated determinant
and a height ledger is insufficient.

This also gives a precise role for modular or symplectic geometry. A unit-root
splitting, integral Gauss--Manin lattice, or Frobenius-stable Lagrangian
determinant could provide the required lift. The useful output is not the
geometric interpretation itself, but a primitive integral minor whose
finite-place gain survives the archimedean and denominator costs.
## 8. Mixed-characteristic Kunz lifting charges one vertical dimension

Lurie's mixed-characteristic Kunz theorem, suggested by Gabber, is a precise
candidate for the preceding lift. Let `R` be Noetherian and regular along a
regular element `pi`, with `pi^p` dividing `p`. Then the Frobenius map

```text
R/pi R  -->  R/pi^p R
```

is flat. Under finite-type hypotheses it is finite flat. Flatness is useful,
but its rank has to be entered in the ledger.

### THEOREM 8.1 (local mixed-Kunz rank)

Let `O` be a totally ramified regular local coefficient ring with uniformizer
`pi`, perfect residue field `k`, and `p=u pi^p`. Put

```text
R=O[x_1,...,x_r].
```

Locally, the mixed Frobenius

```text
phi: R/pi R --> R/pi^p R,   x_i |-> x_i^p
```

has rank

```text
p^(r+1),
```

not `p^r`. On the associated graded its basis is represented by

```text
pi^j x_1^a_1 ... x_r^a_r,
0<=j<p,  0<=a_i<p.
```

### Proof

The target has coefficient length `p` over the residue field, represented by
`1,pi,...,pi^(p-1)`. Restriction along polynomial Frobenius contributes the
usual `p^r` residue classes of exponent vectors modulo `p`. Their tensor
product gives `p * p^r=p^(r+1)` generators, and uniqueness follows from the
`pi`-adic filtration and the ordinary Frobenius basis on each graded piece.
QED.

### COROLLARY 8.2 (codimension-one cancellation)

Comparing a `p^m` torus box with the mixed-Kunz bundle gives only

```text
p^m / p^(r+1) = p^(m-r-1).
```

For the minimal possible Schanuel defect `m-r=1`, this ratio is `1`. Hence a
naive passage from the special-fiber Frobenius bundle to the `pi^p` thickening
uses up exactly the entire codimension-one gain. Iteration does not repair the
sign: it repeats the vertical cost together with the horizontal gain.

This is a genuine barrier, not merely a missing estimate. Any successful
mixed-characteristic implementation of `CARTIER-LIFT` must remove, divide
out, or canonically trivialize the vertical `pi`-direction while keeping the
characteristic-zero determinant primitive.

### TARGET VERTICAL-QUOTIENT

Construct a functorial quotient or divided determinant of mixed Frobenius
such that:

1. its effective rank is `p^r`, rather than `p^(r+1)`;
2. passing to the quotient does not annihilate the required complex
   tensor-confluent minor;
3. its saturation or normalization costs strictly less than `log p` per
   Frobenius block;
4. it is compatible with enough primes for a product-formula argument.

The strict inequality in clause 3 is essential. A normalized trace that
simply divides by `p` pays exactly the vertical factor and gives no gain in
the defect-one case.
