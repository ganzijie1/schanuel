# T4 Hasse endpoint: finite-difference/log-Toeplitz normal form

Date: 2026-11-27

## 0. Verdict

The consecutive-node Hasse matrix has an exact integral normal form which
isolates the cyclic endpoint problem more sharply than a general confluent
Vandermonde estimate.  Put `q=A+1`, let the old node set be
`E_B={0,...,B-1}`, and write

```text
H_B(k)[n;(a,i)]=binom(n,i)a^(n-i),
0<=n<k, 0<=a<B, 0<=i<q.                            (0.1)
```

After two unimodular integral changes, one on the rows and one on the columns,
the matrix is

```text
diag(0!,1!,..., (k-1)!) C_B(k),                    (0.2)

C_B(k)[n;(m,i)]
 =[z^n] z^m log(1+z)^i/i!
 =[t^i] binom(t,n-m),                              (0.3)
```

where `0<=m<B`, `0<=i<q`, and a coefficient with `n<m` is zero.  Thus adding
the endpoint `B` is exactly the addition of the one block of shifts `m=B` to
the truncated log-power module

```text
M_B(k)=sum_(0<=m<B,0<=i<q)
       Z_p [z^<k](z^m log(1+z)^i/i!).              (0.4)
```

The diagonal in (0.2) is not unimodular.  Nevertheless every full-row-rank
minor contains every row factor, so its valuation contributes
`sum_(n<k)v_p(n!)` to both endpoint systems.  In the adjacent endpoint gain

```text
(D_B(T+1)-D_B(T))-(D_(B+1)(T+1)-D_(B+1)(T))       (0.5)
```

the two occurrences of `v_p(T!)` cancel exactly.  No factorial has been
discarded from either individual characteristic exponent.

There is also an exact zero range.  If

```text
B+q-1>T, equivalently B+q>T+1,                     (0.6)
```

then every new shift is already an integral combination of old shifts modulo
`z^(T+1)`, so the old and augmented column lattices agree through degree `T`
and the endpoint gain is zero.

```text
INTEGRAL_FALLING_FACTORIAL_ROW_CHANGE:              UNIMODULAR
INTEGRAL_NODE_TO_DIFFERENCE_COLUMN_CHANGE:          UNIMODULAR
HASSE_MATRIX_LOG_TOEPLITZ_NORMAL_FORM:               PROVED
BINOMIAL_EGF_COEFFICIENT_FORM:                       PROVED
COMMON_ROW_FACTOR_ENDPOINT_CANCELLATION:             PROVED
HIGH_JET_ENDPOINT_ZERO_RANGE:                        PROVED
CRITICAL_FIRST_TAIL_ENDPOINT_FORMULA:                PROVED
HALF_RANK_FACTORIAL_ENDPOINT_ANNIHILATOR:             FALSE
GENERAL_LOG_TOEPLITZ_DETERMINANTAL_DIVISORS:         OPEN
SATURATED_LAYER_EXCHANGE_LOG_BOUND:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. The two integral unimodular changes

Let `(x)_n=x(x-1)...(x-n+1)`.  The signed Stirling identity

```text
(x)_n=sum_(r=0)^n s(n,r)x^r                         (1.1)
```

has a lower-unitriangular integer coefficient matrix.  Its inverse is the
integer matrix of Stirling numbers of the second kind.  Replacing the monomial
row `x^n` by `(x)_n` is therefore an integral unimodular row operation.  It is
important that the divided polynomial `binom(x,n)=(x)_n/n!` is not used for
this row change.

For each fixed Hasse order `i`, replace the node functionals by

```text
Delta^m D^[i] f(0)
 =sum_(a=0)^m (-1)^(m-a)binom(m,a)D^[i]f(a),
0<=m<B.                                             (1.2)
```

The matrix in (1.2) is lower unitriangular over `Z`; its binomial-summation
inverse is also integral.  Applying it separately for every `i`, together
with the harmless permutation from node-major to order-major columns, is an
integral unimodular column operation.  In particular, neither (1.1) nor
(1.2) changes any determinantal divisor.

## 2. Exact log-Toeplitz entries

On polynomials of degree below `k`, translation is `exp(D)` and hence

```text
Delta=exp(D)-1,             D=log(1+Delta).          (2.1)
```

For a polynomial `P(z)`, falling factorials give the coefficient extractor

```text
P(Delta)(x)_n evaluated at x=0 = n! [z^n]P(z).      (2.2)
```

Indeed `Delta^r(x)_n(0)` is zero unless `r=n`, when it is `n!`.  Taking

```text
P(z)=z^m log(1+z)^i/i!                             (2.3)
```

turns the transformed entry into (0.2)--(0.3).

There are two equivalent coefficient formulas.  If `r=n-m>=0`, then

```text
C_B[n;(m,i)]=s(r,i)/r!,                            (2.4)
```

because `log(1+z)^i/i!=sum_(r>=i)s(r,i)z^r/r!`.
Alternatively,

```text
(1+z)^t=exp(t log(1+z))
       =sum_(i>=0)t^i log(1+z)^i/i!
       =sum_(r>=0)binom(t,r)z^r,                   (2.5)
```

which proves the binomial EGF form in (0.3).  Formula (2.5) identifies the
owner as a finite block-Toeplitz coefficient module of the binomial sequence,
not as the algebra of all mixed divided differences.

Although `C_B(k)` is rational, (0.2) is integral: for `r=n-m`, the entry is
`n!s(r,i)/r!`.  The rational normalization is only a bookkeeping device; the
actual lattice remains the integral Hasse column lattice.

## 3. Exact cancellation in the endpoint gain

Let `D_B(k)` be the `p`-valuation of the rank-`k` determinantal divisor of
`H_B(k)`.  Let `d_B(k)` denote the minimum valuation of a full-row-rank minor
of the rational matrix `C_B(k)`.  Since every such minor uses all rows,
(0.2) proves

```text
D_B(k)=sum_(n=0)^(k-1)v_p(n!)+d_B(k).               (3.1)
```

Thus

```text
D_B(T+1)-D_B(T)=v_p(T!)+d_B(T+1)-d_B(T).            (3.2)
```

Subtracting (3.2) for `B+1` from the same identity for `B` cancels the one
common `v_p(T!)`.  This proves that the cyclic endpoint gain is exactly the
adjacent determinantal marginal of `C_B -> C_(B+1)`.  It does not say that
`v_p(T!)` vanishes from either endpoint characteristic sequence separately.

This is a same-owner reduction: both normalized modules arise from the same
integral row and column equivalences of the actual Hasse matrices.

## 4. Exact high-jet zero range

Write `L=log(1+z)`.  Since `z=exp(L)-1`, for every `i<q`,

```text
z^B L^i/i!
 =sum_(h>=1) binom(i+h,i) z^(B-1)L^(i+h)/(i+h)!.
                                                               (4.1)
```

All terms with `i+h<q` are old columns with shift `B-1`.  Every omitted term
has `i+h>=q`, hence `z`-adic order at least

```text
(B-1)+q.                                            (4.2)
```

If (0.6) holds, (4.2) exceeds `T`; the omitted tail vanishes modulo
`z^(T+1)`.  Equation (4.1) is then an integral column relation, because all
its displayed coefficients are binomial integers.  Therefore

```text
M_(B+1)(T+1)=M_B(T+1),                              (4.3)
```

and truncating also gives equality at rank `T`.  All four determinantal
divisors in (0.5) agree pairwise, so the endpoint gain is exactly zero.

The strict index in (0.6) is necessary for this proof.  If
`B+q-1=T`, the first omitted term lives precisely in the last retained row
and need not vanish.

### 4.1 Exact formula on the first tail row

The boundary case just excluded is nevertheless completely explicit.  Assume

```text
T=B+q-1.                                             (4.4)
```

At rank `T`, the tail in (4.1) is still invisible, so the old and augmented
column lattices agree.  At rank `T+1`, only the term with `i+h=q` reaches the
new last row.  In the normalized matrix its residual there is

```text
binom(q,i)/q!,              0<=i<q.                  (4.5)
```

Restoring the common last-row factor `T!`, the residual ideal generated by
the complete new endpoint block is

```text
(T!/q!) Z_p e_T,                                    (4.6)
```

because `binom(q,0)=1`.  Let `alpha_B(T)` be the old adjacent Hasse
characteristic exponent.  The old vertical intersection is
`p^alpha_B(T) Z_p e_T`; adjoining (4.6) replaces it by the ideal generated by
these two scalars.  Therefore

```text
alpha_(B+1)(T)=min(alpha_B(T),v_p(T!/q!)),

gain_p=max(0,alpha_B(T)-v_p(T!/q!)).                 (4.7)
```

This is an exact formula for the first nonzero log-Toeplitz tail.  It does not
by itself bound the old exponent `alpha_B(T)`, but it identifies the precise
scalar against which that exponent must be compared and proves that no
ambient quotient torsion away from the last coordinate enters this layer.

## 5. Literature boundary

The normal form uses only classical identities, and no audited source gives
the determinantal divisors of the truncated module (0.4).

* Al-Ezeh--Al-Maktry--Frisch characterize null polynomials on the full ring of
  dual numbers by simultaneous vanishing of a polynomial and its derivative.
  This confirms the infinitesimal interpretation for multiplicity two, but
  their owner is all elements of a finite residue ring, not a consecutive
  finite window, and they do not compute the rank-one truncation kernel.
* Li gives least-degree monic null polynomials modulo prime powers on all
  residue classes.  Those global null ideals do not determine (0.4), which
  keeps only `B` consecutive translates and `q` Hasse orders.
* Standard Hermite--Pade perfectness establishes rational rank/nondefect for
  systems of Taylor series.  It does not give the `p`-adic determinantal
  divisors of this bounded rectangular log-power shift module or the
  factorial-baseline quotient.

Hence the new exact research target is now

```text
LogToeplitzEndpointExchange(q,B,T,p):
 the adjacent determinantal marginal of
 M_B(T+1) subset M_(B+1)(T+1)
 is at most the factorial baseline plus ceil(log_p T).          (5.1)
```

This formulation retains arbitrary derivative-order minors automatically.
It therefore does not make the false initial-segment/confluent-load
assumption ruled out by the existing valuated-matroid counterexample.

### 5.1 The half-rank factorial-extension candidate is false

A tempting stronger candidate has a particularly clean statement in this
normal form.  With `q=A+1` and `q>=2 ceil(T/B)`, it would assert

```text
(q-1)! [z^<T+1](z^B L^i/i!) belongs to M_B(T+1)
for every 0<=i<q, where L=log(1+z).                 (5.2)
```

Equivalently, `(q-1)!` would kill the complete endpoint quotient
`C_(B+1)(T+1)/C_B(T+1)`.  Dualizing the actual integral Hasse matrices gives
the corresponding polynomial extension statement

```text
deg(f)<=T and f^[j](a) in Z_p for a<B,j<q
 ==> (q-1)! f^[i](B) in Z_p for every i<q.          (5.3)
```

The assertion is false, even for the actual cyclic truncation kernel and not
only for the larger ambient quotient.  Take

```text
(A,B,T,p,q)=(3,15,30,5,4),
q=4=2 ceil(30/15).                                  (5.4)
```

Exact Smith reduction gives the adjacent characteristic exponents

```text
alpha_B(T)=5,             alpha_(B+1)(T)=4.          (5.5)
```

Thus the endpoint gain, equivalently the length of the cyclic truncation
kernel, is `1`.  But

```text
v_5((q-1)!)=v_5(3!)=0.                              (5.6)
```

Consequently `(q-1)!` does not kill the cyclic kernel; a fortiori it does not
kill the full endpoint quotient, and (5.2)--(5.3) fail.  The zero theorem in
Section 4 remains valid: this counterexample lies outside its range, since
`B+q-1=18<=30=T`.

The failure also explains why one cannot clear the high-log-order tail of
(4.1) term by term.  Individual divided log powers of order at least `q` have
denominators not controlled by `(q-1)!`, and in (5.4) their coupled
block-Toeplitz cancellation still leaves one factor of `5`.  Any surviving
bound must retain the additional logarithmic term of
`SaturatedLayerExchange`; the factorial baseline alone is insufficient.

Primary sources checked for the boundary statements:

1. H. Al-Ezeh, A. A. Al-Maktry and S. Frisch, *Polynomial functions on
   rings of dual numbers over residue class rings of the integers*,
   Mathematica Slovaca 71 (2021), 1063--1088, Theorem 3.5 and Corollary 3.7,
   arXiv:1910.00238.
2. S. Li, *Null Polynomials modulo m*, Theorems 32 and 34,
   arXiv:math/0510217.

Neither source is used as a substitute for the proof above.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_hasse_finite_difference_log_toeplitz_normal_form.py
```

The checker verifies both unimodular matrices and their integral inverses,
the exact transformed entries, both coefficient formulas, the full-minor
valuation shift, factorial cancellation on certified endpoint examples, the
integral endpoint absorption relation throughout the strict zero range, and
the exact first-tail formula at its boundary.  It also verifies the
exact half-rank counterexample (5.4)--(5.6) by Smith normal form.
