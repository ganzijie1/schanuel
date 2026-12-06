# Cartier content ideals and an adelic determinant line

## 1. Coefficient selection should be ideal-valued

The local target in `19-gorenstein-cartier-residue.md` was phrased using a
prime-dependent multiplier `c_p`. That scalar formulation is unnecessarily
rigid. The Gorenstein pairing canonically packages all possible selections
into one ideal.

Let

```text
B=A[T_0,...,T_r]/(T_0^p-a_0,...,T_r^p-a_r)
```

and let `lambda` extract the coefficient of
`T_0^(p-1)...T_r^(p-1)`. For `b` in `B`, define

```text
I_lambda(b) = (lambda(cb) : c in B) subset A.
```

This is invariant under changing a basis of the finite free algebra and does
not require choosing one complementary monomial at each prime.

## 2. Exact content theorem

### THEOREM 2.1 (Cartier image ideal equals coefficient ideal)

Write uniquely

```text
b=sum_alpha b_alpha T^alpha,
0<=alpha_i<p.
```

Then

```text
I_lambda(b)=(b_alpha : alpha).
```

Moreover, every coefficient is extracted without contamination:

```text
lambda(T^(p-1-alpha)b)=b_alpha.
```

### Proof

Consider first one coordinate. Multiplying `T^j` by `T^(p-1-i)` has top
coefficient one if `j=i`. If `j<i`, its degree is below `p-1`. If `j>i`,
reduction by `T^p=a` leaves degree `j-i-1<=p-2`. Hence the top coefficient
is zero in both off-diagonal cases. Applying this independently in every
coordinate proves the extraction formula. It gives one inclusion of ideals;
the reverse inclusion follows because every `lambda(cb)` is an `A`-linear
combination of the coefficients. QED.

### COROLLARY 2.2 (primitive vector form)

The element `b` is primitive as an `A`-module vector if and only if
`I_lambda(b)=A`. Thus local primitivity is a basis-free statement about the
image of the duality map, not a choice of a unit coordinate.

The checker

```text
python ax-schanuel-route/tools/check-cartier-content-ideal.py
```

verifies exact coefficient isolation and equality of integer content for
several primes and tensor dimensions.

## 3. Adelic consequence

For a vector over a number field, the local projective norm

```text
max_alpha |b_alpha|_v
```

is unchanged, up to the standard lattice equivalence, by an integral basis
change. If the coefficient ideal is the unit ideal, then at every finite
place at least one coordinate is a unit. No single coordinate needs to be a
unit at all places.

This is precisely the setting of an adelic vector bundle or determinant
line: finite-place contributions are measured by the norm of the content or
Fitting ideal, while the archimedean contribution is measured by a norm of
the whole coefficient vector. The scalar product formula is replaced by the
Arakelov degree of that line.

## 4. The rank defect produces a Fitting ideal

Let an integral arithmetic model of the hypothetical counterexample be
fixed. For a Frobenius packet of size `N=p^(nm)`, form its Cartier-coordinate
evaluation map

```text
E_(p,n): O^N -> C_(p,n).
```

This map is a target construction, not the natural power-evaluation
Vandermonde. The latter can remain full rank even when the Frobenius p-rank
is small, as proved in 23-prank-vandermonde-mismatch.md. The Smith gain below
applies only after a genuinely Cartier-linear integral map has been
constructed; any comparison with the full Vandermonde must include the
determinant cost from 24-determinant-conservation-barrier.md.

On the special fiber its rank is at most

```text
R=p^(nr).
```

Consequently, all minors of size `R+1` vanish on that fiber, and the relevant
determinantal/Fitting ideal has positive vertical order. With a saturated
integral square lift, Smith theory amplifies this to the exact lower bound

```text
(N-R) log p.
```

### THEOREM 4.1 (Smith rank-defect bound)

Let `V` be a discrete valuation ring with uniformizer `pi`, and let `M` be an
`N` by `N` matrix over `V`. If

```text
rank(M mod pi)<=R,
```

then either `det(M)=0`, or

```text
v_pi(det(M))>=N-R.
```

### Proof

In Smith normal form, at most `R` diagonal elementary divisors are units,
because their reductions give the rank modulo `pi`. Every other nonzero
elementary divisor has valuation at least one. Their valuations sum to the
determinant valuation. QED.

For `N=p^(nm)` and `R=p^(nr)`, this proves a finite-place gain of at least
`p^(nm)-p^(nr)` valuation units for every nonzero integral determinant whose
reduction is the Cartier evaluation matrix. The remaining issue is not the
size of this local gain, but constructing the same nonzero determinant line
with controlled global and archimedean norms.

Unlike a selected scalar coefficient, the Fitting ideal is canonical and is
compatible with localization and base change. The Gorenstein functional in
Theorem 2.1 supplies the primitive dual lattice needed to define it without
the spurious extra mixed-characteristic factor `p`.

## 5. Remaining obstruction: arithmetic degree, not coefficient choice

Primitivity alone does not lower-bound evaluation at a transcendental
complex point. Integer polynomials can be arbitrarily small there. The new
object is useful only if the same determinant complex carries both:

1. the vertical Fitting order forced by Frobenius rank; and
2. the archimedean interpolation norm at the chosen exponential point.

This requires an arithmetic slope or determinant-of-cohomology inequality
on the spread, not the number-field Liouville inequality for one scalar.

## 6. TARGET ADELIC-FITTING

Construct determinant complexes `E_(p,n)` on one fixed arithmetic model such
that:

1. their special-fiber Fitting order is at least `N-R` after the primitive
   Cartier quotient;
2. horizontal divisors and denominators contribute `o(N log p)` uniformly;
3. their archimedean determinant norm is bounded by the analytic
   tensor-confluent small-value estimate;
4. the arithmetic degree formula has a strict negative upper bound when
   `r<m`, contradicting nonzero integrality;
5. the construction remains nonzero after quotienting genuine algebraic
   subgroup collisions.

Theorem 2.1 removes the prime-dependent coefficient-selection problem from
this target. The unproved core is now a uniform Arakelov slope inequality for
the Frobenius--Cartier evaluation complex.
