# Can an explicit Hermite--Pade family replace Waldschmidt selection?

## 1. The relevant classical family

Writing

```text
P(Z,W)=sum_(j=0)^B p_j(Z)W^j
```

turns the origin condition into the type-I Hermite--Pade problem

```text
sum_(j=0)^B p_j(z) exp(jz)=O(z^T).                (1)
```

For fixed `B`, this is classical and very explicit.  Borwein treats the
three-function diagonal family and proves exact coefficient recurrences,
remainder asymptotics, and asymptotic minimization on the unit disk:

https://www.cecm.sfu.ca/~pborwein/PAPERS/P32.pdf

Zheng--Wang treat the four-function nondiagonal family
`exp(-3z),...,1`.  Their remainder has order `n+m+s+l+3`, and along rays
its leading scale contains

```text
n! m! s! l! / (n+m+s+l+3)!.                     (2)
```

They also prove an extremal unit-disk statement:

https://doi.org/10.1216/rmjm/1181069396

General fixed finite systems of exponentials and their strong asymptotics
are studied by Astafyeva--Starovoitov:

https://www.mathnet.ru/links/05ebdfbd00c4400f254f08d21ad7f8c6/sm8470_eng.pdf

These results rigorously explain why maximal-origin-order vectors have much
smaller analytic remainders than generic vectors.

## 2. The parameter mismatch

Roy's auxiliary space does not keep the number of exponentials fixed:

```text
B=N^t1,  t1=0.5.
```

The cited asymptotic theorems let the polynomial degrees grow while the
number and locations of the exponential modes remain fixed.  Their error
terms and extremal constants are not uniform for `B -> infinity` at Roy's
rate.  Applying them with `B=N^t1` is therefore unjustified.

The fully maximal relation in the Roy box has order about

```text
(A+1)(B+1)=N^(t0+t1)=N^1.7,
```

but direct integral normalization or confluent-Vandermonde formulas can
carry factorial-size coefficients on that full dimension.  No cited fixed-
`B` theorem gives the required uniform integer height `exp(O(N))` when both
`A` and `B` grow.  Waldschmidt--Siegel selection is precisely what avoids
paying the full maximal-order coefficient cost.

## 3. Exact finite comparison

Maximal-order integer vectors were computed for `(A,B)=(2,2),(3,2),
(3,3),(4,3)`.  Their origin orders are respectively `8,11,15,19`, and their
coefficient heights are

```text
48, 384, 45927, 6003315.
```

With saturated jets and packet lengths `1,...,4`, their curve advantages
remain mostly modest:

```text
(2,2): -0.274, -0.298, -0.295, -0.318
(3,2): -0.274, -0.353, -0.415, -0.340
(3,3): -0.274, -0.431, -0.363, -0.448
(4,3): -0.274, -0.619, -0.975, -1.844.
```

Thus maximal Hermite--Pade order alone does not reproduce the exceptional
partial-kernel gain `-7.343` seen in one `(4,3,12)` LLL vector.

## 4. Verdict and corrected target

The explicit fixed-mode Hermite--Pade literature supplies useful analytic
and zero-counting tools, but it does not currently replace the growing-mode
Waldschmidt auxiliary construction.  The missing theorem would have to be
uniform in all three growing parameters:

```text
A=N^t0, B=N^t1, T=N^u/polylog(N),                (3)
```

and simultaneously control

1. integer coefficient height;
2. disk remainder on radius `N^s1`;
3. the transverse primitive-Plucker divisor after reduction modulo `G`.

Items 1--2 are the quantitative Siegel/Waldschmidt problem; item 3 is not a
standard Hermite--Pade asymptotic and remains the genuinely new requirement.
