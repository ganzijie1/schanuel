# T4 small-prime origin-content stability audit

Date: 2026-11-27

## 0. Verdict

The remaining small-prime part of `OriginContentIncrementSubcritical` has
not been proved or disproved.  The stronger half-rank stability statement
suggested by the scans in this audit is now disproved by the explicit
certificate in `T4-SMALLPRIME-HALFRANK-STABILITY-COUNTEREXAMPLE-AUDIT.md`.

This audit proves two structural reductions to that statement:

1. a node finite-difference transform isolates the new endpoint as the
   single block `z^i(exp(z)-1)^B`;
2. a `p`-adic Taylor elimination moves every new endpoint column into a
   top-derivative boundary remainder with an explicit depth filtration.

Neither reduction by itself proves the required exterior-minor comparison.
The scans below remain reproducible evidence about a limited range, but they
must not be extrapolated to a theorem.

```text
FINITE_DIFFERENCE_ENDPOINT_BLOCK:                  PROVED
PADIC_TAYLOR_BOUNDARY_FILTRATION:                  PROVED
SMALL_PRIME_HALF_RANK_STABILITY:                   FALSE
INITIAL_DERIVATIVE_LOAD_FORMULA:                   FALSE
SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL:            NOT_PROVED
ORIGIN_CONTENT_INCREMENT_SUBCRITICAL:              NOT_PROVED
SCHANUEL_PROVED:                                   FALSE
```

## 1. The exact local target

Put `q=A+1`.  Let `O_(A,B,k)` be the ordinary-derivative jet matrix on
the nodes `0,...,B`, and write

```text
Delta_(A,B,k)=gcd of the k by k minors of O_(A,B,k),
a_(A,B,T)=Delta_(A,B,T+1)/Delta_(A,B,T),
gamma_T=a_(A,B-1,T)/a_(A,B,T).                     (1.1)
```

The previous audit proves, for `p>B`,

```text
v_p(gamma_T)
 =v_p(floor(T/B)!/floor(T/(B+1))!).                (1.2)
```

The following small-prime candidate was suggested by the original scan but
is false:

```text
q>=2 ceil(T/B), p<=B  ==>  v_p(gamma_T)=0.          (1.3)
```

The proposed prefix statement was:

```text
SmallPrimeHalfRankStability:
  p<=B and k<=floor(qB/2)+1
  ==> v_p Delta_(A,B,k)=v_p Delta_(A,B-1,k).        (1.4)
```

Indeed, the hypothesis in (1.3) gives `T<=qB/2`, so (1.4) applies to
both `k=T` and `k=T+1`; subtracting the two equalities gives (1.3).

Had (1.4) been true, `gamma_T` would have been exactly the `B`-rough part of
the factorial quotient in (1.2).  In particular

```text
log gamma_T
 <=(T/[B(B+1)]+1)log T=o(T)                       (1.5)
```

at the active scales.  The counterexample `(A,B,T,p)=(11,8,47,3)` has
`gamma_T=3` while the factorial quotient equals one, so this route is
closed.  The remaining target is instead a weighted asymptotic bound on
the positive variation of the endpoint determinantal-divisor gain.

## 2. Finite differences isolate the endpoint block

Represent the jet column `(i,j)` by the exponential generating function

```text
C_(i,j)(z)=z^i exp(jz).                              (2.1)
```

For every fixed `i`, apply the unit lower-triangular binomial transform in
the node label:

```text
D_(i,h)=sum_(j=0)^h (-1)^(h-j) binom(h,j) C_(i,j)
         =z^i(exp(z)-1)^h.                          (2.2)
```

The row-`n` entry is exactly

```text
(n)_i h! S(n-i,h),                                  (2.3)
```

with the convention that it is zero for `n<i+h`.  Hence the matrix on
the old nodes `0,...,B-1` consists of the blocks `0<=h<B`, while adding
the endpoint `B` adds precisely the block

```text
D_(i,B), 0<=i<q.                                    (2.4)
```

Every entry of (2.4) is divisible by `B!`.  This divisibility is real but
is not sufficient: the old terminal Smith increments can have
`p`-valuation larger than `v_p(B!)`, even inside the half-rank range.
Mixed minors must therefore use the triangular zero pattern in (2.3),
not merely the common content `B!`.

## 3. A second, p-adic endpoint elimination

Let `p<=B`, choose a power `d=p^e<=B`, and put `b=B-d`, which is an old
node.  If `c_i(x)` denotes the column of the `i`-th ordinary derivative at
the node `x`, Taylor's identity in the node variable gives, on rows
`0,...,K-1`,

```text
c_i(B)=sum_(h=0)^(K-1-i) d^h/h! c_(i+h)(b).         (3.1)
```

All coefficients in (3.1) are `p`-integral because

```text
v_p(d^h/h!)=eh-v_p(h!)>=0.                          (3.2)
```

The terms with `h<q-i` are old columns.  Legal column operations over
`Z_p` therefore replace the new column by the exact boundary remainder

```text
R_i=sum_(h=q-i)^(K-1-i) d^h/h! c_(i+h)(b).          (3.3)
```

In particular

```text
R_i is divisible by p^mu_(p,e)(q-i,K),
mu_(p,e)(m,K)=min_(m<=h<K) [eh-v_p(h!)].             (3.4)
```

For odd `p`, or for `e>=2`, Legendre's bound gives

```text
mu_(p,e)(m,K)>=(e-1/(p-1))m.                        (3.5)
```

Thus every endpoint column is an old-column combination plus a remainder
supported beyond the derivative boundary, with explicit increasing depth
away from the top boundary.  What is still missing is an exterior Smith
estimate showing that the shallow top-boundary remainders cannot improve
the first `qB/2+1` determinantal ideals.  Entrywise divisibility alone
does not establish that statement.

## 4. Exact evidence and sharp exclusions

The reproducible compact scan

```text
1<=A<=9, 2<=B<=6,
1<=T<=min(25,(A+1)B-1)                              (4.1)
```

contains 814 shapes.  There are 495 shapes satisfying
`q>=2 ceil(T/B)` and no failure of (1.3).  Among the lower-multiplicity
shapes, 87 have a nontrivial small-prime contribution; the first is

```text
(A,B,T)=(1,4,7), gamma_T=9.                         (4.2)
```

The corresponding direct half-rank-plus-one scan checks 571 prefixes and
1382 prime-local equalities in (1.4), again with no failure.  A separate
extended scan with `A<=12`, `B<=7` checks 1206 half-rank prefixes and 3438
prime-local equalities, also with no failure; the next two layers are
likewise clean in that scan.  The stability cannot be extrapolated
indefinitely: the fourth layer beyond half rank already fails at

```text
(A,B,p,k)=(1,4,3,8),
v_p Delta_(A,B,k)=2,
v_p Delta_(A,B-1,k)=4.                              (4.2a)
```

An extended characteristic-increment scan with `A<=15`, `B<=7`, `T<=35`
contains 1631 high-multiplicity shapes and has no failure of (1.3).

The factor `2` in the high-multiplicity threshold cannot currently be
replaced by `3/2`.  At

```text
(A,B,T)=(5,5,20),
q=6=(3/2)ceil(T/B),
gamma_T=3,                                           (4.3)
```

so the small prime `3<=B` survives.

There is also no exact formula obtained by minimizing only the valuations
of ordinary confluent Vandermonde determinants with initial derivative
segments at each node.  For example, at

```text
(A,B,T,p)=(5,5,13,2),
v_p Delta_(A,B,T)=21,
initial-segment load minimum=22.                    (4.4)
```

The gap grows at `T=14,15`.  Noninitial derivative columns and their
Schur factors improve the determinantal divisor even in the
high-multiplicity range.  Therefore a proof of (1.4) must compare the
full ordinary-derivative Smith spectra; a load-balancing formula for
initial derivative segments is false.

## 5. Reproduction and status

Run:

```powershell
python computations/check_t4_smallprime_origin_content_stability.py
```

The checker verifies (2.2)--(2.3), the exact Taylor boundary elimination
(3.1)--(3.4), the compact half-rank-plus-one and characteristic-increment
scans, the failure beyond the stability platform (4.2a), the threshold
counterexample (4.3), the load-model counterexample (4.4), and the report
status contract.

The structural reductions remain valid, but the scanned conjectural
interface is false.  This is not a proof of Schanuel's conjecture and not
yet a proof of `OriginContentIncrementSubcritical`.
