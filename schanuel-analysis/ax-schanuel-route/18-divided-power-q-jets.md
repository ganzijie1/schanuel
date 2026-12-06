# Divided-power q-jets and primitive confluent minors

## 1. The factorial cost is removable

The confluent matrix in `15-coordinatewise-dilation-packet.md` used ordinary
logarithmic jets

```text
M[k,(nu,mu)] = k^mu lambda_nu^k.
```

Its determinant contains `prod_mu mu!` for every node. At primes below the
jet order these factorials create a large, but artificial, finite-place
valuation. Integral divided-power jets remove it exactly.

### THEOREM 1.1 (divided-power confluent determinant)

Let `lambda_0,...,lambda_(B-1)` be distinct and nonzero, let `0<=k<AB`,
and define

```text
H[k,(nu,mu)] = binom(k,mu) lambda_nu^k,
0<=nu<B, 0<=mu<A.
```

Then

```text
det H =
  prod_nu lambda_nu^(A(A-1)/2)
  * prod_(nu<rho) (lambda_rho-lambda_nu)^(A^2).
```

### Proof

The falling factorials

```text
k_(mu)=mu! binom(k,mu)
```

are obtained from `1,k,...,k^mu` by a unitriangular integral change of
basis. Replacing `k^mu` by `k_(mu)` therefore leaves the determinant
unchanged. Dividing column `(nu,mu)` by `mu!` removes exactly the factorial
factor in the ordinary confluent formula. QED.

The exact checker

```text
python ax-schanuel-route/tools/check-multidilation-vandermonde.py
```

verifies both determinant formulas for several nontrivial multiplicities and
node sets using fraction-free exact arithmetic.

## 2. Primitive content on a dilation orbit

Take `lambda_nu=Y^nu`. Up to a monomial and sign, the determinant is

```text
prod_(nu<rho) (Y^(rho-nu)-1)^(A^2).
```

Each factor is primitive in `Z[Y]`, and their product is primitive by Gauss's
lemma. Thus the divided-power confluent determinant has content one. There is
no unavoidable factorial divisor shared by all its coefficients.

For several independent coordinates, the interpolation matrix is a
Kronecker product. Its determinant is a product of powers of these primitive
one-coordinate determinants and remains primitive up to the explicit
monomial factors.

### CONSEQUENCE 2.1

Any remaining universal extra factor `p` in a mixed-characteristic lift does
not come from confluence or jet multiplicity. It comes from the vertical
coefficient thickening, the Cartier-coordinate change, or a nonprimitive
projection. This isolates `VERTICAL-QUOTIENT` more sharply.

## 3. q-expansion interpretation

The Hasse derivative in the q-coordinate satisfies

```text
D_q^[mu](q^k)=binom(k,mu) q^(k-mu).
```

Hence

```text
q^mu D_q^[mu](q^k)=binom(k,mu)q^k,
```

which is exactly the column operation in Theorem 1.1. This is the concrete
place where modular q-expansions can contribute an integral structure:
divided-power jets are integral before any appeal to estimates.

There is an important qualification. `q^mu D_q^[mu]` is defined in a cusp
coordinate; it is not automatically a global modular differential operator.
Changing coordinates or weights can reintroduce denominators. Katz's
Gauss--Manin formalism and powers of the Hasse invariant are candidates for
globalizing it while preserving integrality.

## 4. Ordinary projection as a possible primitive selector

The standard normalized trace viewpoint exposes a cost `1/p`. The ordinary
slope projector suggests a different operation: on a suitable integral Hecke
module, repeated powers of `U_p` can isolate the unit-root part without
explicitly dividing by `p`.

This observation is promising but does not yet prove a saving. The ordinary
projector acts on modular or cohomological sections, whereas the Frobenius
rank defect in `16-frobenius-prank-defect.md` concerns a scalar interpolation
determinant over a general finitely generated field. One must show that the
primitive determinant of Section 2 is realized inside the integral ordinary
summand and remains nonzero there.

### PROPOSITION 4.1 (scalar ordinary projector preserves vertical thickness)

In the local model

```text
B=k[epsilon]/(epsilon^p)[[q]],
U_p(sum a_n q^n)=sum a_(pn) q^n,
```

the ordinary limit on finite q-polynomials is projection to the constant
term. Its image contains

```text
1, epsilon, ..., epsilon^(p-1),
```

and therefore still has length `p` over `k`.

### Proof

After sufficiently many iterations, every positive q-exponent in a fixed
polynomial fails divisibility by the required power of `p` and disappears.
Every constant coefficient is fixed by every iterate of `U_p`, including all
the displayed nilpotent coefficient classes. QED.

Thus the scalar Hida projector removes horizontal q-residue classes but does
not remove the vertical mixed-characteristic factor. A successful use of the
ordinary theory must couple the auxiliary determinant to the Gauss--Manin or
crystalline slope decomposition; applying `U_p` only to its scalar
q-expansion cannot prove `VERTICAL-QUOTIENT`.

## 5. TARGET MODULARIZE-DP

For the auxiliary determinant attached to a transverse simple exponential
zero, construct a modular/automorphic divided-power jet bundle satisfying:

1. at the cusp, its jet matrix is exactly `H`, not merely a rational scalar
   multiple of it;
2. Hasse-invariant weight shifts and Gauss--Manin coordinate changes preserve
   a unit Fourier coefficient;
3. an integral ordinary or unit-root projector maps the relevant determinant
   to a nonzero primitive section without division by `p`;
4. after Cartier restriction its effective rank is `p^r` for a `p^m` packet;
5. level, weight, and archimedean growth remain below the strict
   `p^(m-r)` finite-place gain.

Clauses 1 and the local content statement in clause 2 are now verified by
Theorem 1.1. Clauses 3--5 are open. In particular, this normalization removes
one false source of loss but does not yet construct the required Cartier
lift.
