# Integral saturation of the radial discriminant

## 1. Factorial-normalized confluent matrix

Let

```text
B=(2L+1)^m,       D=mL,       R=B(D+1).         (1.1)
```

Use the basis

```text
u^d exp(lambda_nu u),
-L<=nu_i<=L, 0<=d<=D.                          (1.2)
```

and the first `R` coefficient rows.  Multiply coefficient row `q` by
`q!`.  Its entry in column `(nu,d)` is

```text
(q)_d lambda_nu^(q-d)
 =partial_lambda^d(lambda^q)|_(lambda=lambda_nu). (1.3)
```

### THEOREM 1.1 -- INTEGRAL CONFLUENT DETERMINANT

Over the integer polynomial ring in the frequencies,

```text
det((q)_d lambda_nu^(q-d))
 =sign * (product_(d=0)^D d!)^B
  *product_(nu<mu)
    (lambda_mu-lambda_nu)^((D+1)^2).            (1.4)
```

### Proof

This is the ordinary confluent Vandermonde determinant with the derivative
columns of orders `0,...,D` at every node.  Coalescing `D+1` ordinary nodes
at each `lambda_nu`, or induction on the nodes, gives the pairwise
difference exponent `(D+1)^2`.  The diagonal derivative block at one node
has diagonal `0!,1!,...,D!`, which gives the first factor.  Both sides are
primitive polynomial identities up to the displayed integer constant, so
the formula holds over `Z`.  QED.

Changing `u^d` to `(1+u)^d` is unitriangular over `Z` and has determinant
one.  Thus (1.4) is also the determinant used in note 175.

## 2. Substitution of the rational frequency arrangement

Substitute

```text
lambda_nu=nu dot x.                             (2.1)
```

and restore the chosen original monomial scalar in each `(nu,d)` column.
The determinant becomes

```text
sign * (product_d d!)^B
 *product_d (x^a(d))^B
 *product_(nu<mu)
   (((mu-nu) dot x)^((D+1)^2)).                 (2.2)
```

The torus monomials cancel by symmetry of the frequency box, as in note
175.

### COROLLARY 2.1 -- EXACT AFFINE SATURATION

In the affine integral coordinate ring, divide the determinant line by the
known monomial and rational-hyperplane base divisor.  The resulting
saturated determinant is the nonzero integer

```text
sign * (product_(d=0)^D d!)^B.                 (2.3)
```

No denominator and no coefficient of the discriminant remains.

This is stronger than bounding the raw discriminant height: its entire
`O(L^(2m+2))` degree is a removable base divisor of the jet determinant.

## 3. Height after saturation

Stirling's estimate gives

```text
log product_(d=0)^D d!
 =O(D^2 log(D+1)).                              (3.1)
```

Therefore

```text
log |(product_d d!)^B|
 =O_m(L^(m+2)log(L+1)).                         (3.2)
```

Dividing by the determinant rank `R asymp L^(m+1)` gives the normalized
cost

```text
O_m(L log(L+1)).                                (3.3)
```

This is compatible with the factorial-free divided-power height ledger of
note 45 and is far smaller than the raw discriminant degree.

One may remove even (2.3) by using divided derivative columns, but that
moves the same factorials into the source lattice.  Formula (3.3) is the
invariant arithmetic cost; it should not be counted twice.

## 4. Geometric meaning

Let `E_L` be the image sheaf of the radial jet map on the affine smooth
part of `W`.  Its determinant has the base divisor (2.2).  Saturating
`E_L` inside its generic vector bundle removes exactly this divisor, and
the determinant of the saturated lattice is constant up to (2.3).

Consequently the large hyperplane arrangement does not create a large
intrinsic determinant height.  It records the failure of the chosen
monomial frame on rational hyperplanes; after changing to the saturated
frame, the generic jet bundle is arithmetically controlled.

### THEOREM 4.1 -- AFFINE GENERIC DETERMINANT GATE

For the scalar radial jet bundle, generic maximal rank and normalized
affine determinant height are both closed in every arity:

```text
rank=min(T,(2L+1)^m(mL+1)),
normalized saturated height=O_m(L log(L+1)).    (4.1)
```

## 5. Exact projective slope

Compactify the additive coordinates by `P^m` and homogenize every rational
linear form in (2.2).  The chosen-monomial factor has additive degree

```text
E_mon=B sum_(d=0)^D d=B D(D+1)/2,              (5.1)
```

and the discriminant factor has degree

```text
E_disc=binom(B,2)(D+1)^2.                      (5.2)
```

### THEOREM 5.1 -- WRONSKIAN SLOPE IDENTITY

The total projective degree is

```text
E_mon+E_disc=R(R-1)/2.                         (5.3)
```

Consequently the determinant-line degree per radial rank is exactly

```text
(R-1)/2=O_m(L^(m+1)).                          (5.4)
```

### Proof

Factor `B(D+1)/2=R/2` from (5.1)--(5.2).  The remaining factor is

```text
D+(B-1)(D+1)=B(D+1)-1=R-1.                    (5.5)
```

This proves (5.3)--(5.4).  QED.

Thus projective saturation has precisely the natural Wronskian slope.  It
costs one half of the full radial jet order per rank, not the raw
`L^(2m+2)` determinant degree per rank.  This is the `O(T)` geometric term
already allowed in the arithmetic jet-height ledger.

The Laurent torus factors cancel before compactification, so no toric
degree is contributed by this generic Wronskian frame.  Boundary charts may
still introduce transition terms when `W` meets the toric boundary, but
they are not part of the frequency discriminant.

## 6. Remaining globalization

The affine identity does not automatically control a projective
compactification.  Dividing by the hyperplane factors can introduce poles
on the divisor at infinity, and different dilation centers can share
components or collide there.

### TARGET MULTICENTER RADIAL SATURATION

Choose the toric-additive compactification used in the arithmetic
Hilbert--Samuel argument and prove:

1. the transition matrices between additive and toric boundary charts have integral content
   one after the same divided-power normalization;
2. collision strata between `[k]W` contribute only their actual
   lower-dimensional Hilbert terms, without reintroducing the raw
   discriminant multiplicity.

The additive projective slope is closed by Theorem 5.1.  What remains is
the toric-boundary transition and interaction among distinct centers; the
one-center generic rank and discriminant height no longer remain unknown.
