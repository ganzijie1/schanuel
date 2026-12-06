# Baker closes the frequency-rank-two simple-zero problem

## Status

- `THEOREM`: Weak Algebraic-Multiple Schanuel (`WAMS`) holds for frequency
  rank at most two.
- `COROLLARY`: irreducible algebraic exponential polynomials whose frequency
  differences have `Q`-rank at most two have only simple nonzero zeros.
- `BOUNDARY`: the first unresolved case is rank three, where one needs two
  algebraically independent exponential values.

## 1. Rank-two WAMS

Let `a_1,a_2 in Qbar` be `Q`-linearly independent and let `alpha!=0`.
We claim

```text
trdeg_Qbar Qbar(exp(a_1 alpha),exp(a_2 alpha))>=1.         (1.1)
```

Suppose instead that both exponentials are algebraic.  Then

```text
L_1=a_1 alpha,          L_2=a_2 alpha
```

are logarithms of nonzero algebraic numbers.  They are linearly dependent
over `Qbar`, since

```text
a_2 L_1-a_1 L_2=0.                                      (1.2)
```

Baker's theorem says that logarithms of algebraic numbers which are
linearly independent over `Q` remain linearly independent over `Qbar`.
Therefore (1.2) forces `L_1,L_2` to be `Q`-linearly dependent.  As
`alpha!=0`, this makes `a_1,a_2` `Q`-linearly dependent, a contradiction.

The rank-one case is immediate.  Hence `WAMS` is a theorem for ranks at
most two.

## 2. Consequences for common zeros and multiple roots

By the equivalences in Notes 293--294:

### COROLLARY 2.1

Two coprime constant-coefficient algebraic exponential polynomials whose
combined frequency-difference space has rank at most two have no common
nonzero zero.

### COROLLARY 2.2

An irreducible constant-coefficient algebraic exponential polynomial with
frequency-difference rank at most two has only simple nonzero zeros.

Notice that this is stronger than the elementary trinomial calculation: it
allows arbitrarily many terms, provided all frequency differences lie in a
two-dimensional `Q`-space.

## 3. Maximal-multiplicity sanity check

Let

```text
f(z)=sum_(j=1)^N c_j exp(lambda_j z)
```

with distinct algebraic `lambda_j`.  If `alpha` is a zero of multiplicity
`N-1`, then the vector

```text
(c_j exp(lambda_j alpha))_j
```

lies in the one-dimensional kernel of the first `N-1` Vandermonde rows.
All ratios `exp((lambda_i-lambda_j)alpha)` are therefore algebraic.
Baker's theorem then forces all frequency differences to have `Q`-rank at
most one.  Such a function is Ritt-simple, not irreducible in the full
exponential-polynomial ring.

This recovers the top-multiplicity endpoint directly and is consistent with
Corollary 2.2.

## 4. The first genuinely open rank

For three `Q`-linearly independent algebraic frequencies, `WAMS` asks for

```text
trdeg_Qbar Qbar(exp(a_1 alpha),exp(a_2 alpha),
                         exp(a_3 alpha)) >= 2.             (4.1)
```

Baker proves only that these three values cannot all be algebraic.  The
six-exponentials theorem also does not give (4.1), because there is only one
parameter column `alpha`.

Thus the unknown part begins exactly at:

```text
one algebraic-frequency column of length three,
two required algebraically independent values.           (4.2)
```

This is the smallest scalar instance on which a new arithmetic argument
should be tested.

## 5. Why a minimal Schanuel counterexample need not reduce to rank three

For a minimal cylinder of arity `m`, every proper coordinate subtuple obeys
Schanuel.  Since all logarithms are algebraic multiples of the same
`alpha`, this implies for every proper subset `I`

```text
trdeg_Qbar Qbar((y_i)_(i in I)) >= |I|-1.                 (5.1)
```

while the full tuple has rank `m-2`.  Its algebraic matroid may therefore
be the uniform matroid `U_(m-2,m)`: every proper subtuple can meet (5.1),
with the second global dependence appearing only when all coordinates are
present.  Consequently the rank-three theorem is the correct base case but
does not alone prove the arbitrary-rank statement.

## Reference

- A. Baker, *Linear forms in the logarithms of algebraic numbers*,
  Mathematika 13 (1966), 204--216.
- `293-one-common-zero-gcd-reformulation.md`.
- `294-cusp-encoding-reduces-common-zeros-to-multiple-roots.md`.
