# Matrix-polynomial Bezout cutoff audit

## 1. Reduction after curve normalization

Away from fixed discriminant primes, the normalized affine curve ring is a
finite free module of fixed rank `g` over `V[t]`, where `V` is a coefficient
DVR. Multiplication by the orbit jets gives a polynomial matrix

```text
F(t) in V[t]^(g x gs),       deg F=O_G(A).              (1)
```

The unit-ideal conclusion of
`VALUATIVE-CURVE-BEZOUT-CANCELLATION.md` says precisely that `F` is right
unimodular: it has a polynomial right inverse whose first column represents
the constant certificate.

## 2. What standard polynomial-matrix theory supplies

Over a field, full row rank at every algebraic value, polynomial-matrix
coprimeness, and a polynomial Bezout identity are equivalent. Minimal bases,
Hermite/Popov forms, and approximant bases give degree control in terms of
the matrix size and degree. Since `g` is fixed, the expected inverse degree
is `O_G(A)`.

The relevant algorithmic literature includes the polynomial-matrix Bezout
criterion used in linear-systems theory and the modern shifted-Popov/minimal-
approximant algorithms of Neiger and collaborators. Those results are over a
field and count arithmetic operations; they do not state the fraction-free
DVR content bound required here.

## 3. The naive arithmetic statement is false

The tempting lemma

```text
If F in V[t]^(g x n) has degree D, g is fixed, and F is right unimodular,
then F has a right inverse of degree O_g(D) whose coefficient content is
bounded by one determinantal exponent of a fraction-free order basis.       (2)
```

is false already for `g=1`: `f=1+pi t^D` and `g=pi^n` form a unimodular row,
but every right inverse has degree at least `(n-1)D`. See
`DVR-BEZOUT-CUTOFF-BARRIER.md`.

Field-valued Popov and Bezout theory controls degree after denominators are
allowed. It does not supply the required integral finite-cutoff theorem. The
remaining viable target is an adelic, metrized determinant-line comparison in
which denominator/content height cancels by the product formula.
