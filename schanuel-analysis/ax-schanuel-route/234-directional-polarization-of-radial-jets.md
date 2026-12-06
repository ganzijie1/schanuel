# Directional polarization of radial jets on the high envelope

## 1. The universal divided-power symbol

Write

```text
D_i=partial_(x_i)+y_i partial_(y_i),
R=sum_i x_iD_i.                                             (1.1)
```

Filter `R^q` by the number of derivatives falling on the input section,
so derivatives of the coefficient functions `x_i` are lower filtration
terms.  Its top divided-power symbol is

```text
sigma_q(R^q/q!)
 =sum_(|alpha|=q) x^alpha D^alpha/alpha!.                   (1.2)
```

### THEOREM 1.1 -- DIRECTIONAL VERONESE SYMBOL

Let `C` be the scalar direction cone of note 227 and `A=K_0[C]`.  The
degree-`q` radial symbol over the generic direction is the canonical pairing

```text
A_q tensor (divided differential symbols of degree q)
 -> generic radial q-jet.                                  (1.3)
```

Its direction rank is `H_C(q)=dim_K0 A_q`, and

```text
H_C(q)=Theta(q^(d-1)),       d=dim C.                       (1.4)
```

### Proof

The multinomial theorem gives (1.2).  Two coefficient combinations define
the same direction section exactly when their homogeneous polynomial
difference lies in `I(C)_q`; quotienting `K_0[x]_q` by this space gives
`A_q`.  The Hilbert polynomial of the `d`-dimensional affine cone has degree
`d-1`, proving (1.4). QED.

Thus, in the high-envelope branch `d>=2`, one radial order carries a growing
family of polarized direction conditions.  Treating it as one scalar row
throws away precisely the extra geometry that creates the source/target
surplus in note 229.

## 2. Integral polarization

The coefficients in (1.2) are one after using the divided multi-derivative
basis `D^alpha/alpha!`; no multinomial coefficient remains.  Passing between
ordinary powers and divided powers is the tensor product of the Stirling
changes used in notes 176 and 221.  After extracting the explicit factorial
content, these changes are integral triangular.

### COROLLARY 2.1 -- NO NEW MULTINOMIAL DETERMINANT DIVISOR

Polarizing the radial rows over `A_q` introduces no determinant divisor
beyond:

1. the coordinate divided-power factorials already present in the radial
   Wronskian saturation;
2. the fixed arithmetic lattice of the cone coordinate ring `A`; and
3. the normal divisor `Delta_(theta_R)` of note 228.

### Proof

Equation (1.2) has coefficient one in divided-power bases.  The remaining
basis changes are tensor products of integral triangular Stirling matrices;
their explicit diagonal factorials are exactly the factors listed in note
176. QED.

## 3. Monomial degeneration of the direction cone

Choose an integral term order after clearing a fixed denominator of the
projective model of `C`.  A flat Groebner degeneration replaces `A` by

```text
A_0=K_0[x_1,...,x_m]/in(I(C)).                              (3.1)
```

The standard monomials form a lower set in `N^m`, and their degree-`q`
slice has cardinality `H_C(q)`.  On the associated graded, (1.2) becomes a
multivariate divided-moment map indexed by this lower set.

This converts the near-full univariate partitions of note 232 into a
multigraded Ferrers module.  Frequency monomials remain a Cartesian box, so
the ambient moment lattice is a tensor product of the one-coordinate
Newton/Stirling lattices.

## 4. Revised slope target

### TARGET 4.1 -- POLARIZED LOWER-SET SMITH BOUND

For every monomial initial cone `A_0` arising above, prove that the primitive
terminal quotient of the polarized divided-moment map has maximum slope

```text
O_K((U+V)log(U+V)+q+log H_C(q)),                             (4.1)
```

uniformly over its standard-monomial lower sets.

Such a bound is negligible against the analytic factor
`q log(q/V)` in the abundant regime.  Flatness and Corollary 2.1 would then
transport it back to `C`, modulo the fixed degeneration discriminant.

For `d=1`, `H_C(q)=1` and this polarization gives no gain; that is exactly
the minimal-envelope branch already requiring the scalar Jacobi analysis.
For `d>=2`, Target 4.1 is a genuinely multivariate replacement for the
Schur--Plucker target of note 232.

The missing theorem is now combinatorial/arithmetic: a Smith-slope bound for
arbitrary lower-set subquotients of a tensor divided-moment lattice.  The
geometric polarization and its integral content are closed above.

