# Principalizing the normal row by a fixed blowup

## 1. The codimension-two obstruction as a base ideal

On the fixed arithmetic model `X` of note 249, let

```text
theta=(theta_1,...,theta_r)                                (1.1)
```

be the primitive normal-symbol row of the radial field after its common
height-one divisor has been removed as in note 228. Its base ideal

```text
I_theta=(theta_1,...,theta_r)                              (1.2)
```

has no height-one component, but it need not be the unit ideal. This is
exactly why generic contraction and divisorial saturation left possible
codimension-two Koszul homology.

Let

```text
pi : X_tilde -> X                                          (1.3)
```

be the normalization of the blowup of `I_theta`, followed by one fixed
projective arithmetic compactification. Write `E` for the union of the
exceptional divisor, the old frame divisor, and the finitely many vertical
bad divisors.

## 2. The normalized row is locally unimodular

By the universal property of the blowup,

```text
I_theta O_(X_tilde)=O_(X_tilde)(-E_theta)                  (2.1)
```

modulo the fixed normalization divisor. On the standard chart where
`theta_i` generates (2.1), put

```text
u_j=pi^*theta_j/pi^*theta_i.                               (2.2)
```

Then `u_i=1` and the normalized row `u=(u_1,...,u_r)` is
unimodular.

### THEOREM 2.1 -- UNIT KOSZUL CONTRACTION ON THE BLOWUP

On every standard blowup chart, the normal Koszul complex of `u` has the
integral contracting homotopy

```text
h_i(eta)=e_i wedge eta,       i_u h_i+h_i i_u=1.           (2.3)
```

All transition maps between these contractions have coefficients in a
fixed rational-function lattice with poles supported on `E`.

### Proof

Since `u_i=1`, equation (2.3) is the standard contraction of a Koszul
complex by a unit component. On an overlap, replacing `i` by `j` changes
the frame by the ratios `theta_i/theta_j` and their exterior powers.
These are fixed rational functions on the fixed blowup; their zeros and
poles are supported on `E`. QED.

Thus the former codimension-two base locus has become an ordinary fixed
divisor. No residual normal-symbol Koszul homology remains on
`X_tilde`.

## 3. Differential operators after the blowup

The radial and tangent fields need not lift regularly to `X_tilde`.
They do lift as rational first-order operators whose poles lie on the
fixed divisor `E`. Choose one integer `c_X` such that every frame field,
bracket, divergence, and blowup transition has pole order at most `c_X`.

### THEOREM 3.1 -- LINEAR EXCEPTIONAL-DIVISOR COST

On a truncation of tangent degree at most `V` and active normal order less
than `T`, clearing all exceptional poles costs the selected opposite
pivot at most

```text
c_X(V+T) E                                                  (3.1)
```

and logarithmic height `O_X(V+T)`.

### Proof

Each edge of the first-order Spencer graph applies one frame field,
bracket, divergence, or chart transition. It therefore increases the pole
order by at most `c_X`. The directed paths in Theorem 2.1 of note 250
have length `O_X(V+T)`. Clearing poles along one such path gives (3.1).
The model, divisor, cover, and transition heights are fixed, so the same
path-length estimate holds at all finite and archimedean places. QED.

Importantly, (3.1) is charged to one pivot path. It is not multiplied by
the number of tangent monomials or by the rank of a cohomology group.

## 4. Birational invariance of the relevant row kernel

Let `B_(U,V)` be the original source of auxiliary polynomials. Restriction
to `X` and pullback-restriction to `X_tilde` have the same value in the
common function field. The same is true for every rational radial Hasse
derivative after clearing the fixed exceptional factors.

### THEOREM 4.1 -- THE KERNEL AND FIRST ANCHOR ARE UNCHANGED

Over the number field,

```text
ker J_(U,V,T)(X) = ker J_(U,V,T)(X_tilde).                 (4.1)
```

The first anchor order `S` and its one-dimensional first-survival quotient
are also unchanged. Their integral lattices differ only by the explicit
fixed-divisor factors bounded in Theorem 3.1.

### Proof

A rational section vanishes on the irreducible model `X` exactly when its
pullback vanishes at the generic point of the birational model
`X_tilde`. This applies simultaneously to all orders `<T`, proving (4.1).
The anchor functionals are defined on the source coefficient space and
are independent of the chosen model of `X`; hence the smallest `S` that
does not vanish on the kernel is identical. Clearing poles changes only
the integral representatives by (3.1), not their number-field spans.
QED.

## 5. Global unit-pivot elimination

Use the finite standard blowup cover and its fixed Cech complex. On each
chart Theorem 2.1 supplies unit normal pivots. Tangential tensor pivots are
units by notes 235 and 237. The lower Spencer terms are strictly lower in
the PBW filtration, so the homological-perturbation change of basis is
unitriangular. The Cech degree is bounded by the fixed number of charts.

### REDUCTION 5.1 -- ACYCLIC UNIT-PIVOT STRICTNESS

After extracting the divisor in (3.1), the nonterminal truncated
Spencer--Cech complex admits an acyclic unit-pivot matching. Saturation of
its row image is performed by the resulting bounded-band unitriangular
elimination. The only unmatched pointed block is the active normal socle
with its anchor/Jacobi terminal block.

### Proof

On a chart select the least index `i` for which `u_i=1` and match every
normal exterior basis element not containing `e_i` with the one containing
it. Equation (2.3) gives pivot `1`. Order first by chart index, then by
normal order, tangent multi-index, Cech degree, and exterior degree. The
normal matching decreases this lexicographic order; Cech restriction and
all bracket terms are placed strictly later by the PBW filtration.
Therefore no directed matching cycle exists.

Eliminating a unit pivot is an integral elementary row/column operation
and commutes with saturation. The finite homological-perturbation series
adds only strictly triangular entries, so its diagonal remains one. The
tangent Newton comparison preserves the same reverse pivots by note 237.

At active normal order `T-1`, the relative truncation removes the outgoing
normal partner. Exterior complement identifies this unique critical
normal class with the curvilinear socle. Note 252 explains that a
tangent/global-section residual module remains there. Identifying the
diagonal anchor sequence on that residual with the claimed tensor-Jacobi
terminal block is an additional hypothesis, not a consequence of the
unit normal matching. Under that identification the remaining steps above
prove the stated strictness. QED.

## 6. Consequences

### CONDITIONAL COROLLARY 6.1 -- BOUNDED GLOBAL OPPOSITE PIVOT

Assuming the diagonal-anchor/tensor-Jacobi identification isolated in
note 253, Target 4.1 of notes 248--250 holds. The primitive opposite terminal line
has height

```text
O_X(U log(U+2)+V log(V+2)+T+log(S+1)).                    (6.1)
```

### Proof

Theorem 5.1 gives the required acyclic unit-pivot graph. The columnwise
Noether bound of note 249, the Spencer path bound of note 250, and the
exceptional cost of Theorem 3.1 give the first three terms of (6.1). The
terminal Jacobi block gives `log(S+1)`. Primitive finite-prime duality is
Theorem 1.1 of note 248. QED.

### CONDITIONAL COROLLARY 6.2 -- MINIMAL-ENVELOPE PRODUCT FORMULAS

Under the same identification, the conditional pointed-height hypotheses in Reduction 3.1 of note 244
and Target 4.1 of note 247 are satisfied. Consequently their product-
formula arguments exclude both the noncharacteristic minimal-envelope
branch and the additive-cylinder branch.

## 7. Audit boundary

This note principalizes only the fixed primitive normal-symbol ideal. It
does not claim that an arbitrary family of growing ideals can be resolved
with uniform height. Uniformity here comes from the fact that `X`,
`theta`, the blowup, and its cover are fixed while only `U,V,T,S` grow.

Note 252 corrects the terminal description: a tangent/global-section
module remains at the normal socle. It contracts the nonterminal
Spencer--Cech complex explicitly and controls the residual module by a
fixed Groebner/Noether row-echelon basis. The remaining audit is now the
end-to-end identification of the original multigraded source and anchor
maps with those two bounded models.
