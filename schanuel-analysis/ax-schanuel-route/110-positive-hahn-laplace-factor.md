# The positive Hahn Laplace factor

## 1. Exact finite transform

Put `N=2L`.  Let `p_k(a)` be the monic centered Hahn polynomial of degree
`k` on `a=-L,...,L`, and set `z=exp(x)`.

Define

```text
R_(N,k)(z)=sum_(j=0)^(N-k)
  binom(j+k,k) binom(N-j,k) z^j,                 (1.1)
gamma_k=k!/binom(2k,k).                          (1.2)
```

### THEOREM 1.1 -- POSITIVE-HAHN-LAPLACE-FACTOR

For every `0<=k<=N`,

```text
sum_(a=-L)^L p_k(a) exp(ax)
 =gamma_k exp(-Lx)(exp(x)-1)^k R_(N,k)(exp(x)).  (1.3)
```

Every coefficient of `R_(N,k)` is a positive integer, and the coefficient
sequence is symmetric.

### Proof

For `alpha=beta=0`, the Hahn weight on `0,...,N` is one.  Its Rodrigues
formula writes the degree-`k` polynomial, up to its leading normalization,
as the `k`-th backward difference of

```text
(j+1)_k (N-k+1-j)_k.                             (1.4)
```

Finite summation by parts transfers the differences to `z^j`, producing
`(z-1)^k`.  Since

```text
(j+1)_k (N-k+1-j)_k
 =(k!)^2 binom(j+k,k)binom(N-j,k),               (1.5)
```

the residual polynomial is (1.1).  Comparing leading coefficients of the
monic polynomial gives (1.2).  Finally, replacing the uncentered node by
`a=j-L` gives the factor `z^(-L)`.

Symmetry follows by replacing `j` with `N-k-j` in (1.1).

The checker `check-hahn-laplace-factor.py` verifies the complete polynomial
identity and the scalar (1.2) exactly in every requested degree.

## 2. Even positive unit form

Define

```text
S_(N,k)(x)=exp(-(N-k)x/2)R_(N,k)(exp(x)).        (2.1)
```

Symmetry of (1.1) makes `S_(N,k)` even.  It is a positive linear
combination of `cosh(mu x)`, so all its even Taylor coefficients are
positive.  Equation (1.3) becomes

```text
sum_a p_k(a)exp(ax)
 =gamma_k (2sinh(x/2))^k S_(N,k)(x).             (2.2)
```

After extracting `x^k`, the normalized factor

```text
E_(N,k)(x)=gamma_k
 (2sinh(x/2)/x)^k S_(N,k)(x)                    (2.3)
```

is an even analytic unit with strictly positive even coefficients.

## 3. Full column normal form

Apply (2.2) in both frequency coordinates to the Newton amplitude column of
note 104.  Up to a positive column scalar, the column `(e,r,k,l)` is

```text
t^(r+k+l) z^(e+k-l)
(1+t)^|e|(2+t)^r
E_(N,k)(tz) E_(N,l)(t/z).                        (3.1)
```

Thus

```text
radial valuation = r+k+l,
angular leading weight = e+k-l,                  (3.2)
```

and every spectral correction beyond the amplitude unit has even radial and
angular displacement.  Formula (3.1) is exact and uses the special uniform
Hahn measure; it fails for the arbitrary positive Jacobi weights ruled out
in note 109.

## 4. Refined determinant target

### TARGET EVEN-UNIT-STAIRCASE-REGULARITY

Order columns by `(r+k+l,e+k-l)` and rows by `(q,n)`.  Use the even-unit
structure in (3.1), together with the two-periodic central-boundary quotient
of note 94, to eliminate equal leading monomials.  Prove that each collision
class has a nonzero confluent determinant formed from the Taylor jets of
`E_(N,k)` and `E_(N,l)`.

This is a more rigid form of `HAHN-BISPECTRAL-TERMINAL-INTERTWINER`: the
joint eigenvalues `k(k+1),l(l+1)` from note 109 should separate the even-unit
jets inside every collision class.

