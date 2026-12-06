# The remaining flag is exactly a finite radial-saturation problem

The endpoint identity gives, in toric coordinates `x=tw`, `y=tw^2`,

`t^(-1) B_d = A_d (1+x)^2 A(y)`, with `A(y)=(e^y-1)/y`.

Let `A_old` denote the old-row image plus the triangular packet in the
relative coefficient module. Assume the relative transport identities for
`T,X,Y` have been established. Then the top-face flag has the following
sharper formulation.

## Factorial-kernel reduction lemma

For each selected half string, suppose:

1. `X A_old ⊂ A_old` (successor closure);
2. if a selected string contains `T^ell Y^ell`, then
   `T^ell z ∈ A_old` implies `z ∈ A_old` inside that selected string
   (bounded radial saturation);
3. the pure-`Y` prefixes have one-dimensional successive top classes.

Then, after unitriangular changes of lifts and diagonal rescaling, the
half-face matrix is `(1/(r_i+c_j)!)` for strictly increasing integer sets
`(r_i)` and `(c_j)`. Therefore it is nonzero by the reciprocal-factorial
strict-sign-regularity theorem.

### Derivation

The first condition makes `(1+X)^2` an automorphism of the quotient, so the
Pascal factor in the endpoint identity disappears by determinant-one column
operations. The toric relation `X^2=TY` converts every surviving quadratic
branch into `T^ellY^ell`. Condition 2 permits cancellation of the finite
`T^ell` factors on the selected strings; it does not assert global
`T`-torsion-freeness, which would be false at the wall. Condition 3 orders
what remains by pure `Y` degree. Since

`A(Y)=sum_{k>=0} Y^k/(k+1)!`,

its coefficient matrix is the displayed reciprocal-factorial minor, with
row/column offsets determined by the surviving depths.

Thus the all-order top-face problem has been reduced to proving bounded
radial saturation and the one-dimensional prefix flag. The latter is the
same initial-module exclusion `E_J=0`; no new determinant identity is
needed.

## Current evidence

The relative ITL/old-image tests through `s=4` show that the first condition
survives the finite wall in the tested windows. The Hermite packet theorem
supplies the triangular elimination. What is still unproved is condition 2
for every selected half string, followed by the characteristic-zero proof
of condition 3. This is a smaller and more precise target than the original
sum over equal-weight Plücker matchings.
