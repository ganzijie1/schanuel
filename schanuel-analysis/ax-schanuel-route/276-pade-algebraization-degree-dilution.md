# Padé algebraization of a Khovanskii zero and degree dilution

## 1. Exact diagonal Padé ledger

Use the integer diagonal Padé polynomials

```text
P_N(z)=sum_(j=0)^N ((2N-j)!/N!) binom(N,j) z^j,
Q_N(z)=P_N(-z).                                           (1.1)
```

They satisfy

```text
Q_N(z) exp(z)-P_N(z)=O(z^(2N+1)),                         (1.2)
```

and the first coefficient of the remainder is

```text
(-1)^N N!/(2N+1)!.                                       (1.3)
```

Stirling's formula gives

```text
log max(||P_N||,||Q_N||)=N log N+O(N),                    (1.4)
log |Q_N(z)exp(z)-P_N(z)|=-N log N+O_z(N)                 (1.5)
```

for fixed `z` in a compact set, with the usual uniform remainder bound.
Away from the eventual denominator zeros,

```text
log |exp(z)-P_N(z)/Q_N(z)|=-2N log N+O_z(N).              (1.6)
```

Thus diagonal Padé gives approximation exponent two relative to its
coefficient-height scale.  This is the same critical exponent isolated in
note 270.  Unbalanced one-function Padé approximants cannot exceed two:
the contact order is the sum of numerator and denominator dimensions and
is maximized relative to the larger coefficient block at the diagonal.

## 2. Algebraizing a fixed Khovanskii system

Fix the nonsingular integer exponential-polynomial system `F(x)=0` from
note 275 and an isolated solution `a`.  Replace every occurrence of
`exp(g(x))` by

```text
P_N(g(x))/Q_N(g(x)),                                      (2.1)
```

and clear denominators.  On a sufficiently small fixed neighborhood of
`a`, (1.6) and the inverse function theorem produce a zero `a_N` of the
resulting algebraic system satisfying, in the simple nonnested case,

```text
log ||a_N-a|| <= -2N log N+O_F(N).                        (2.2)
```

The coefficients of the algebraic system have logarithmic height

```text
O_F(N log N),                                             (2.3)
```

and degree polynomial in `N`.  Nested exponential depth increases that
polynomial degree but does not improve (2.2).

The existence assertion is local: one may use Rouche's theorem or the
multivariable quantitative inverse-function theorem on a small boundary
around the nonsingular zero.  Denominator zeros are absent there for all
sufficiently large `N` by compact convergence of diagonal Padé
approximants.

## 3. The algebraic-degree obstruction

If the algebraized square system has `s` variables and degrees `O_F(N^e)`,
Bezout only gives

```text
[Q(a_N):Q] <= O_F(N^(es)).                                (3.1)
```

There is no reason for the particular nearby root to have bounded degree.
The smallness (2.2) occurs at one chosen complex embedding.  In a normalized
product formula its contribution is therefore at most

```text
(2N log N+O_F(N))/[Q(a_N):Q].                             (3.2)
```

Unless the degrees are bounded, or the same approximation holds at a
positive proportion of conjugate embeddings, (3.2) loses the Padé gain.
For degree of order `N^c`, it is only `O(N^(1-c)log N)`.

This is more severe than the exponent-two barrier: growing algebraic degree
can erase even the critical local approximation after global
normalization.

## 4. Comparison with the 2026 period method

Baldi--Binyamini--Urbanik obtain algebraic specializations of bounded field
degree before applying their height argument.  The calculation above shows
why that hypothesis is structural.  Merely producing algebraic points very
close to a numerical exponential point is insufficient when their degrees
grow and only one conjugate is controlled.

## 5. Viable refinements

The Padé/Khovanskii construction becomes useful only if one can add one of:

1. a bounded-degree factor of every algebraized system carrying the nearby
   root;
2. a Galois-equivariant construction for which many conjugates lie near
   controlled Khovanskii zeros;
3. a type-I Hermite--Padé determinant whose small linear form is already an
   algebraic number over a fixed field, avoiding the new root field; or
4. a strict defect-dependent gain beyond the diagonal exponent two that
   survives division by the algebraic degree.

The third option is the closest analogue of the OpenAI `pi` proof and is
the next live direction.

## References

The coefficient normalization (1.1) is recorded in R. Cullinan and
F. Hajir, *On the arithmetic of Pade approximants to the exponential
function*, arXiv:2007.01329.  General Padé contact order is
`deg P+deg Q+1`.

