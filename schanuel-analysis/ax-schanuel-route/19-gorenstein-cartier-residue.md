# Gorenstein--Cartier residue as a vertical quotient

## 1. Ordinary trace is the wrong functional

For a purely inseparable Frobenius extension, the ordinary field trace is
zero. For the mixed thickening in `16-frobenius-prank-defect.md`, the usual
trace pairing is likewise nonprimitive near the ramified special fiber.
Neither fact implies that every integral duality functional is degenerate.

Finite complete-intersection algebras carry a different, primitive
Gorenstein functional: extraction of the top monomial coefficient.

## 2. A primitive one-variable pairing

### THEOREM 2.1 (monic top-coefficient duality)

Let `A` be a commutative ring, let `a` belong to `A`, and put

```text
B=A[T]/(T^p-a).
```

Define the `A`-linear functional

```text
lambda(sum_(j=0)^(p-1) b_j T^j)=b_(p-1).
```

Then

```text
B -> Hom_A(B,A),
b |-> (c |-> lambda(bc))
```

is an isomorphism. In the basis `1,T,...,T^(p-1)`, its pairing determinant is
`(-1)^(p(p-1)/2)`, hence a unit independent of `a`.

### Proof

For `0<=i,j<p`, the top coefficient of `T^(i+j)` is `1` exactly when
`i+j=p-1`. If `i+j>=p`, reduction gives `a T^(i+j-p)`; its exponent is at
most `p-2`, so its top coefficient is zero. Thus the pairing matrix is the
anti-identity matrix. QED.

The key point is that `lambda` is not the ordinary trace. It is a generator
of the relative dualizing module. Its primitivity is exactly what the trace
loses at an inseparable or ramified fiber.

## 3. Tensor Cartier residue

### COROLLARY 3.1

For

```text
B=A[T_0,...,T_r]/(T_0^p-a_0,...,T_r^p-a_r),
```

the functional extracting the coefficient of

```text
T_0^(p-1) ... T_r^(p-1)
```

gives a perfect `A`-bilinear multiplication pairing. Its matrix is the tensor
product of `r+1` anti-identity matrices and has determinant a unit.

For the local mixed-Frobenius model, `T_0` is the vertical uniformizer and
the other variables are Frobenius coordinates. This functional therefore
handles the whole `p^(r+1)` basis without division by `p`.

The exact checker

```text
python ax-schanuel-route/tools/check-gorenstein-cartier-residue.py
```

verifies the dual-basis permutation and determinant sign over several primes
and tensor dimensions.

## 4. What this repairs

This construction repairs two earlier failures:

1. It replaces the zero purely inseparable trace by a nonzero Cartier-type
   functional.
2. It removes the vertical coefficient direction with a primitive integral
   pairing rather than a normalized trace divided by `p`.

It also fits the divided-power determinant in
`18-divided-power-q-jets.md`. If a reduced determinant is nonzero, perfection
of the pairing guarantees that some complementary basis monomial sends it
to a nonzero base coefficient under `lambda`. Thus nonvanishing can in
principle survive coefficient extraction.

## 5. Why this is not yet CARTIER-LIFT

The complementary monomial may depend on the prime and on the determinant.
The local presentation also uses a ramified parameter, for example

```text
T_0^p=p.
```

Although the coefficient functional is integral, adjoining `T_0` changes
the global number field and introduces conjugate embeddings. Moreover, a
local nonzero coefficient need not be the same coefficient at enough primes
to feed one global product-formula determinant.

There is a second mismatch. Corollary 3.1 gives a perfect duality on the
ambient Frobenius algebra; it does not by itself turn the `p^(nr)` rank bound
of the special fiber into a small nonzero characteristic-zero minor. The
rank-defect relation and the selected dual coefficient still have to be
linked functorially.

## 6. TARGET GORENSTEIN-LIFT

For a positive-density set of good primes, construct a common auxiliary
minor `Delta` and controlled multipliers `c_p` such that:

1. the Gorenstein--Cartier residue `lambda_p(c_p Delta)` is nonzero and
   primitive;
2. `c_p` has uniformly bounded multidegree and total logarithmic height
   strictly below the defect gain;
3. the residue realizes the `p^(nr)` Cartier rank bound, rather than merely
   dualizing the ambient `p^(n(r+1))` mixed algebra;
4. the selected coefficients are encoded by one global algebraic integer or
   one compatible determinant complex;
5. additive coordinates and the tensor-confluent complex minor remain
   nonzero after the same selection.

Theorems 2.1 and Corollary 3.1 prove the local denominator-free duality
required by clause 1. The uniform nonvanishing, height, and global
compatibility assertions remain open.
