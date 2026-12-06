# 760. A crude Schur bound proves a polynomial Ferrers chamber

> **Scope audit (Note 766).**  The theorem below closes uniform local
> nonvanishing.  Its `Theta(D^(-8))` guaranteed radius does not satisfy the
> global population/one-jet compatibility requirement `epsilon_D >> D^(-1)`
> for the present complete-triangle ledger, and it supplies no uncharged
> `eta D^2` relative determinant gain.

The exact two-series representation of Note 759 is sufficient to prove a
uniform polynomial cusp radius. The bound is deliberately coarse: it gives
degree scale `d^(-8)` for all Ferrers prefixes, rather than the experimentally
sharp `d^(-4)` terminal-triangle scale. Polynomial width is the analytic
property required by the arithmetic ledger.

## 1. Positive expansion of the deformed power

Recall

```text
H_s(t)=[exp(kappa s^2t/(1-st))-1]/s^2,
0<kappa<=1.
```

Using

```text
(e^A-1)^n
 =n! sum_(m>=n) S(m,n) A^m/m!,
(1-st)^(-m)
 =sum_(ell>=0)binom(m+ell-1,ell)s^ell t^ell,
```

and writing `m=n+h`, one obtains the exact expansion

```text
H_s(t)^n
 =sum_(h,ell>=0)
   [n!/(n+h)!] S(n+h,n) kappa^(n+h)
   binom(n+h+ell-1,ell)
   s^(2h+ell)t^(n+h+ell).                                     (1.1)
```

For `n=0`, only the constant term is present. All coefficients in (1.1) are
nonnegative.

## 2. A coefficient bound for one column

Only Taylor powers `t^p` with `p<M` can contribute to an `M` by `M` jet
determinant. Put

```text
nu=2h+ell,
p=n+h+ell<M.                                                   (2.1)
```

The elementary partition bound

```text
S(n+h,n)<=M^(2h)                                               (2.2)
```

follows by overcounting each of the `h` mergers by an ordered pair among at
most `M` elements. Also

```text
binom(n+h+ell-1,ell)<=M^ell,
n!/(n+h)!<=1,
kappa^h<=1.                                                    (2.3)
```

After removing the common leading factor `kappa^n`, the absolute weight of
a one-column term of `s`-degree `nu` is therefore at most

```text
M^(2h+ell)=M^nu.                                               (2.4)
```

For fixed `nu`, there are at most `nu+1<=2^nu` possible values of `h`.

## 3. Generalized confluent minor bound

After expanding every `H_s(t)^n`, determinant multilinearity leaves base
columns

```text
t^p e^(-jt).                                                   (3.1)
```

Their first `M` exponential Taylor coefficients are the derivative columns
of an ordinary Vandermonde matrix at the repeated integer nodes `-j`. The
leading selection uses depths `p=0,...,m_j-1` at node `-j`. A shifted
selection has total depth excess

```text
D=sum_columns(p-n)<=nu.                                        (3.2)
```

Deconfluence writes its determinant as a mixed derivative of

```text
prod_(alpha<beta)(x_beta-x_alpha).                             (3.3)
```

The leading internal derivatives consume the within-block differences.
Every additional derivative in (3.2) either gives zero or marks one of the
remaining cross-block linear factors. There are fewer than `M^2` such
factors, and after specialization to distinct integer nodes every inverse
gap has absolute value at most one. Factorial normalization can only reduce
the result. Hence the generalized minor divided by the leading confluent
minor obeys

```text
|minor ratio|<=M^(2D)<=M^(2nu).                                (3.4)
```

Equivalently, (3.4) is the elementary absolute bound for the repeated-node
Schur quotient in the confluent bialternant formula.

## 4. Sum over all column selections

Distributing total excess `nu` among at most `M` columns gives no more than
`M^nu` choices: ordered words of length `nu` surject onto the weak
compositions. The choices of `h` inside all nonzero column excesses contribute
at most

```text
prod_columns 2^(nu_column)=2^nu.                               (4.1)
```

For each selection, (2.4) contributes at most `M^nu`, and (3.4) contributes
at most `M^(2nu)`. Therefore the normalized cusp coefficient satisfies the
all-shape bound

```text
|q_(Lambda,nu)(kappa)| <=(2M^4)^nu,
M=|Lambda|,
0<kappa<=1.                                                    (4.2)
```

No sign assumption is used in (4.2).

## 5. Uniform zero-free chamber

For

```text
|s|<1/(4M^4),                                                  (5.1)
```

the geometric majorant gives

```text
|Q_Lambda(s;kappa)-1|
 <=sum_(nu>=1)(2M^4|s|)^nu<1.                                 (5.2)
```

Thus `Q_Lambda` is nonzero in the complex disk (5.1). Since `r=(log 3)s`,

```text
epsilon_Lambda >=log(3)/(4M^4).                               (5.3)
```

Every prefix of the grouped degree-`d` triangle is Ferrers and has

```text
M<=M_d=binom(d+2,2).
```

Consequently all prefix Wronskians are simultaneously nonzero, with their
cusp signs from Note 748, on

```text
0<r<epsilon_d,
epsilon_d=log(3)/(4 binom(d+2,2)^4)=Theta(d^(-8)).             (5.4)
```

This proves a quantitative Markov/ECT chamber for every degree.

## 6. What is and is not closed

The local analytic nonvanishing gate of Note 748 is closed with a polynomial
radius. The exponent eight is not expected to be sharp: Notes 751--755 give
strong evidence for exponent four at the terminal triangle and exponent six
for a direct factorial prefix envelope.

Note 766 subsequently shows that “polynomial” alone is not enough for the
global RTAI ledger.  The present complete-triangle construction needs at
least a `D^(-2)` positive-real chamber for one rational Kummer curve and a
`D^(-1+delta)` chamber for an asymptotic packet.  It also needs a separate
arithmetic or branch-selective `eta D^2` gain.  Thus only the local sign gate,
not packet feasibility or the Philippon wall, is closed here.

## Status

- `THEOREM`: the coefficient bound (4.2) holds for every finite Ferrers shape
  and `0<kappa<=1`.
- `THEOREM`: every grouped degree-`d` reciprocal triangle is a Markov/ECT
  system on the explicit common interval (5.4).
- `CLOSED LOCAL GATE`: a uniform explicit cusp sign interval exists.
- `OPEN GLOBAL GATE`: widen the positive-real interval to the scale required
  by Note 766; a fixed interval is unnecessary and is false in the tested
  ordering.
- `NEXT TARGET`: combine that real sign control with either primitive
  determinant/content bounds or a branch-selective relative determinant
  surplus.
