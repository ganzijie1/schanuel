# Frobenius p-rank does not lower the dilation Vandermonde rank

## 1. Two different notions of rank

The Frobenius theorem in `16-frobenius-prank-defect.md` says that many torus
monomials lie in a small vector space over the subfield of p-th powers. The
nonvanishing theorem in `15-coordinatewise-dilation-packet.md` concerns a
Vandermonde matrix whose rows take nonlinear powers of those monomials.

These ranks are not the same. A linear dependency over `L^p` need not be
preserved after applying `z |-> z^k` for several integers `k`.

## 2. Exact counterexample

### THEOREM 2.1 (p-rank defect with full Vandermonde rank)

Let

```text
L=F_p(t),  z_1=t,  z_2=t+1,
```

and set

```text
lambda_(a,b)=t^a(t+1)^b,  0<=a,b<p.
```

Then:

1. the `p^2` elements `lambda_(a,b)` span a space of dimension at most `p`
   over `L^p`;
2. the same `p^2` elements are pairwise distinct;
3. consequently the square Vandermonde matrix

   ```text
   V[k,(a,b)]=lambda_(a,b)^k,  0<=k<p^2,
   ```

   has nonzero determinant and full rank `p^2` over `L`.

### Proof

The first assertion is Corollary 3.2 of `16`: `[L:L^p]=p`. For the second,
the valuations at the irreducible divisors `t=0` and `t=-1` recover `a` and
`b` respectively. Hence equality of two nodes forces equality of both
exponents. The ordinary Vandermonde formula now gives

```text
det V=prod_(alpha<beta)(lambda_beta-lambda_alpha) != 0
```

in the field `L`. QED.

The checker

```text
python ax-schanuel-route/tools/check-prank-vandermonde-mismatch.py
```

expands all nodes over `F_p[t]` for `p=2,3,5,7` and verifies their pairwise
distinctness together with the count/rank mismatch.

## 3. Consequence for the Smith gain

The Smith theorem in `20-cartier-content-fitting.md` is correct, but it is
conditional on constructing an integral square matrix whose reduction has
rank at most `p^(nr)`. The natural dilation Vandermonde is not such a matrix.
Applying the Smith bound directly to it would be invalid.

To obtain the Frobenius rank bound, the rows must be `L^(p^n)`-linear
Cartier-coordinate functionals, or arise from a complex whose reduction is
equivalent to those functionals. But replacing power-evaluation rows by
Cartier rows loses the immediate complex nonvanishing supplied by the
confluent Vandermonde formula.

This identifies the exact bridge:

```text
complex power-evaluation minor (full rank)
              |
              | integral comparison required
              v
special-fiber Cartier-coordinate complex (rank <= p^(nr)).
```

The comparison must create p-adic divisibility without asserting that the
two reduced matrices are literally identical.

## 4. TARGET CARTIER-COMPARISON

Construct an integral filtered complex and a determinant line with:

1. generic complex realization equal, up to a controlled unit, to a nonzero
   divided-confluent power-evaluation minor;
2. associated graded special fiber expressed through
   `L^(p^n)`-linear Cartier coordinates and therefore of rank at most
   `p^(nr)`;
3. a spectral-sequence or filtration determinant formula converting that
   associated-graded rank defect into at least `N-R` vertical valuation;
4. Gorenstein top-coefficient duality removing the extra vertical basis
   without a `p` denominator;
5. filtration, extension, and basis-change costs below the normalized
   finite gain.

This target is stricter than `CARTIER-LIFT`: it explicitly forbids identifying
Frobenius-linear rank with nonlinear dilation rank. No Arakelov or capacity
estimate can be used until this comparison complex is constructed.
