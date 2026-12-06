# 761. The double Kummer order has an exact discriminant ledger

At a reduced rational time `r=m/n`, the two Newton variables are algebraic
integers. Their tensor Kummer order has an explicit discriminant and norm
ledger. This identifies the available finite-place mass, but also shows that
large norms alone are not yet a strict Philippon gain.

## 1. The double Kummer order

Put

```text
alpha=2^(m/n),  beta=3^(n/m),
R_(m,n)=Z[A,B]/(A^n-2^m, B^m-3^n).                            (1.1)
```

As a `Z`-module, `R_(m,n)` is free of rank `mn`, with monomial basis

```text
{A^iB^j : 0<=i<n, 0<=j<m}.                                   (1.2)
```

The changes

```text
A^i ->(A-1)^i,
B^j ->(B-1)^j                                                 (1.3)
```

are integer triangular with diagonal one. Thus the double Newton basis is
unimodular and has exactly the same trace discriminant, Smith invariants,
and primitive lattice index as (1.2).

## 2. Exact discriminant

For `X^N-c`,

```text
|disc(X^N-c)|=N^N |c|^(N-1).                                  (2.1)
```

The discriminant of a tensor product of free orders of ranks `r,s` is

```text
disc(R tensor S)=disc(R)^s disc(S)^r.                          (2.2)
```

Applying (2.1)--(2.2) gives

```text
|disc R_(m,n)|
 =(mn)^(mn)
  2^[m^2(n-1)]
  3^[n^2(m-1)].                                                (2.3)
```

In particular,

```text
v_2(disc R_(m,n))=mn v_2(mn)+m^2(n-1),
v_3(disc R_(m,n))=mn v_3(mn)+n^2(m-1).                        (2.4)
```

The terms from `mn` are the ramification of the derivative coefficients;
the displayed powers of `2,3` come from the Kummer constants themselves.

## 3. Newton-variable norms

Resultants at `1` give

```text
|Norm_(Q(alpha)/Q)(alpha-1)|=2^m-1,
|Norm_(Q(beta)/Q)(beta-1)|=3^n-1.                             (3.1)
```

In the rank-`mn` tensor order,

```text
|Norm_R(A-1)|=(2^m-1)^m,
|Norm_R(B-1)|=(3^n-1)^n.                                      (3.2)
```

Thus the Newton shift preserves integrality but does not turn either variable
into a global unit. Its finite mass is concentrated at divisors of the two
cyclotomic-type integers in (3.2), not at the ramified primes `2,3`.

## 4. Trace dual and discriminant mass

Let

```text
R^vee={x in R tensor Q : Tr(xR) subset Z}.
```

Then

```text
[R^vee:R]=|disc R|.                                           (4.1)
```

Equivalently, the determinant of a trace-pairing matrix in either monomial
or Newton basis is (2.3). This is the exact finite denominator available when
linear conditions are transferred to the trace-dual lattice.

Inside the cusp `m<epsilon n`, the dominant ramified term per Kummer order is

```text
n^2(m-1)log 3.                                                (4.2)
```

It can be much larger than the individual Chow-height term `n^2 log 3`, but
it is also the finite-place side of the same full conjugate determinant.
Product-formula bookkeeping is therefore essential.

## 5. Why the discriminant is not yet the required saving

Taking a full norm or full trace determinant charges all `mn` conjugate
branches. Its archimedean determinant naturally carries the same scale as
(2.3). Hence the statement

```text
the discriminant is large
```

does not by itself lower the normalized height.

The RTAI content target is more selective:

```text
find a minor tied to the chosen real branch whose finite valuations retain
a positive fraction of (2.4), while its archimedean size follows the cusp
degree sum sum mn rather than the full trace-discriminant scale.             (5.1)
```

Exact unimodularity of both Newton transforms means that such a selective
gain, if found, is intrinsic and survives passage between monomial,
one-Newton, and two-Newton bases.

## 6. Cusp packet scales

For reduced pairs `m<epsilon n<=epsilon H`, the aggregate main terms have
different scales:

```text
number of orders                  Theta(epsilon H^2),
sum mn                            Theta(epsilon^2 H^4),
sum (m^2+n^2)                     Theta(epsilon H^4),
sum m^2 n                         Theta(epsilon^3 H^5),
sum n^2 m                         Theta(epsilon^2 H^5).         (6.1)
```

The last two lines are the Kummer-constant parts of the discriminant ledger.
They have an additional factor of `H` compared with Chow height because the
full trace determinant includes every conjugate branch.

This confirms that the desired strict gain cannot be obtained by inserting
the whole discriminant into Note 750. A branch-selective primitive minor or
a trace-dual quotient is necessary.

## Machine check

`tools/check_double_kummer_discriminant.py` verifies (2.3), (3.1), and
unimodularity of the shifted power bases for a range of small coprime pairs.

## Status

- `THEOREM`: formulas (2.3)--(4.1) are exact for the presented Kummer order.
- `THEOREM`: the two Newton transforms preserve the full arithmetic lattice.
- `AUDIT`: the full discriminant is product-formula neutral and cannot be
  counted wholesale as a strict height saving.
- `TARGET`: isolate a selected-branch minor retaining finite-place mass
  without paying the full conjugate archimedean determinant.

