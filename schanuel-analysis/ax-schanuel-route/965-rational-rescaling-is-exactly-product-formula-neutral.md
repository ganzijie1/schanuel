# Rational rescaling is exactly product-formula neutral

Status: THEOREM and correction to the scaling inference in Note 964.

For total paired rank `N=2s`, Note 964 gives

    Delta_N^ord(x)=c_N x^(N^2/2),
    c_N=+-F_s^4/F_N.                                  (1.1)

For a nonzero rational number `a`, therefore

    Delta_N^ord(a x)=a^(N^2/2)Delta_N^ord(x).          (1.2)

## 1. Exact finite/complex cancellation

Take `a=1/M` with `M` a positive integer.  At the selected complex place,

    -log|Delta_N(x/M)|
      =-log|Delta_N(x)|+(N^2/2)log M.                 (1.3)

But the ordinary coefficient lattice now has denominator
`M^(N^2/2)`.  Equivalently, at primes dividing `M`,

    sum_(p|M) v_p(M^(N^2/2)) log p
      =(N^2/2)log M.                                  (1.4)

The apparent gain in (1.3) is exactly the finite-place cost in (1.4).
This is the product formula for the scalar `a^(N^2/2)`.

The same conclusion holds for a rational `a=A/B`: the archimedean change is
balanced by the `A`- and `B`-adic changes with the same quadratic
multiplicity.

## 2. Consequence for the Schanuel normalization

Replacing `z` by `z/M` preserves rational linear independence and changes
the exponential field only algebraically, so it preserves a hypothetical
Schanuel defect.  Nevertheless it does not improve the determinant
inequality.  Algebraic equivalence of fields controls transcendence degree;
it does not bound the height of a determinant in which the scaling scalar
occurs `N^2/2` times.

Hence the useful complex constant is not `log(2/|x|)` by itself but its
Arakelov version after all finite norms of the chosen primitive coordinate
are included.  Any proof must either obtain positivity in a fixed primitive
normalization or use a genuinely non-product-formula finite divisor such as
the nonsplit Katz/Airy quotient.  Rational shrinking alone creates no
surplus.

The checker `tools/check_rational_rescaling_neutrality.py` verifies the exact
exponent and its finite-place logarithmic identity.
