# T4 single-prime confluent high-precision pairing audit

Date: 2026-11-28

## 0. Verdict

The multi-node evaluation used in the derivative-orbit high-precision rank
theorem can be replaced by one large prime node and consecutive Hasse levels.
This removes the node-fold kernel from the redesigned packet.

Let `E_0,...,E_(r-1)` be the high-precision deep-tail polynomials.  They
satisfy

```text
ord_X E_h=r-1-h,                 0<=h<r,              (0.1)
deg E_h<=D=B+2r-1.
```

Define the confluent determinant

```text
W_E(X)=det(partial_X^[k] E_h(X))_(0<=k,h<r),         (0.2)
```

where `partial^[k]` is the Hasse derivative.  At `X=0`, (0.2) is the
anti-triangular matrix of the first `r` coefficients in (0.1).  Hence

```text
W_E(0)!=0,           deg W_E<=rD-r(r-1)/2.           (0.3)
```

After the usual rowwise factorial clearing, choose one prime `p>L` which
does not divide the nonzero integer `W_E(0)` or the corresponding clean
coefficient determinant.  Then

```text
W_E(p)=W_E(0) (mod p),                               (0.4)
```

so the boundary Hasse rows of levels `0,...,r-1` have rank `r` and a
`p`-unit determinant.  The clean quotient is a basis of `Poly_(<r)`; its
Hasse jet map at the same `p` is unimodular up to its already-declared basis
determinant.  The filtered common-label lemma therefore gives paired rank
`2r` on the single label family

```text
(p,0),(p,1),...,(p,r-1).                             (0.5)
```

There are enough admissible primes on the active schedule.  The logarithmic
height of the cleared bad integer is at most the already-booked rowwise
factorial and coefficient height, `N^(39/20+o(1))`, while
`[N^3,2N^3]` contains `N^(3+o(1))` primes.  Thus one may avoid every prime
divisor of that integer and retain `p=N^(3+o(1))`.

The shared `2r`-coefficient halo also has an exact integral return at this
one node.  On `Poly_(<2r,Z)`, the complete Hasse translation matrix is

```text
U_p[k,j]=binom(j,k)p^(j-k),       0<=k,j<2r.          (0.6)
```

It is upper triangular with diagonal one and inverse `U_(-p)`.  Hence it is
a based integral isomorphism of determinant one.  The multi-node Cech fold,
Vandermonde determinant, and node-difference denominators disappear.

This closes single-node confluent rank selection and the algebraic shared
halo return.  It does not yet construct the pullback from the actual growing
weighted-T2 Gram, nor attach the returned halo to the old CommonRoy
determinant line.  Those remain the proof gate.

```text
HIGH-TAIL HASSE WRONSKIAN NONZERO:                   PROVED
ONE LARGE PRIME SUPPORTS r BOUNDARY LEVELS:          PROVED
CLEAN AND BOUNDARY ROWS USE SAME (p,k) LABELS:       PROVED
SINGLE-PRIME PAIRED RANK 2r:                         PROVED ALGEBRAICALLY
BOUNDARY RESIDUAL MINOR IS A p-UNIT:                 PROVED BY SELECTION
MULTI-NODE FOLD REQUIRED:                            FALSE
SHARED 2r-HALO HASSE RETURN:                         UNIMODULAR
INCREMENTAL NODE/VANDERMONDE FINITE COST:            ZERO
LITERAL OLD-T4 HIGH-PRECISION TRANSPORT:             OPEN
ACTUAL WEIGHTED-T2 GRAM PULLBACK:                    OPEN
SCHANUEL PROVED:                                     FALSE
```

## 1. Confluent rank at one node

Write

```text
E_h(X)=sum_(j>=0)e_(j,h)X^j.
```

Equation (0.1) says

```text
e_(j,h)=0 for j<r-1-h,       e_(r-1-h,h)!=0.         (1.1)
```

Since `partial^[k]E_h(0)=e_(k,h)`, the matrix in (0.2) at zero is
anti-triangular with nonzero anti-diagonal.  This proves (0.3).  The degree
bound follows because every determinant term uses each Hasse order once:

```text
sum_(k=0)^(r-1)(D-k)=rD-r(r-1)/2.                   (1.2)
```

Let `s_L` be a common integral clearing for the `E_h`; one may take
`s_L=F_L=(L-1)!`.  Then

```text
W_tilde(X)=det(partial^[k](s_L E_h)(X))
           =s_L^r W_E(X) in Z[X],                   (1.3)
W_tilde(0)!=0.
```

For every prime `p` not dividing `W_tilde(0)`, reduction modulo `p` gives

```text
W_tilde(p)=W_tilde(0) !=0 (mod p).                  (1.4)
```

Thus the same prime is simultaneously a characteristic-zero rank witness
and a primitive local witness.  No separate generic-node argument is
needed.

## 2. Clean half at the same Hasse labels

The clean derivative-orbit quotient is a basis of a degree-`<r`
polynomial space after an invertible triangular coefficient change.  In the
monomial basis, the Hasse jet map at `p` is

```text
J_p(partial)[k,j]=partial^[k]X^j|_(X=p)
                 =binom(j,k)p^(j-k),                 (2.1)
```

for `0<=k,j<r`.  It is upper triangular with determinant one.  Therefore
the clean block on the labels (0.5) has rank `r`.  If its triangular basis
change has determinant `d_clean`, adding the finitely many prime divisors of
`d_clean` to the bad set makes the clean residual determinant a `p`-unit as
well.

The source orbit has the filtration

```text
V_deep=span(P,...,D^(r-1)P),
V_all / V_deep=span(D^rP,...,D^(2r-1)P).
```

The boundary Hasse rows have rank `r` on `V_deep`, while the clean rows have
rank `r` on `V_all/V_deep`.  The block-triangular filtered-rank lemma yields
rank `2r` on `V_all`, with exactly the same row labels `(p,k)` in both
halves.

## 3. Exact finite factors

For an integral polynomial `E` and `a>=k`, the Hasse Leibniz formula gives

```text
partial^[k](X^a E)(p)
 =sum_(j=0)^k binom(a,j)p^(a-j)partial^[k-j]E(p)
 in p^(a-k) Z.                                      (3.1)
```

For the deep high-precision rows, `a=T`, so the exterior finite factor is

```text
p^(sum_(k=0)^(r-1)(T-k))
 =p^(rT-r(r-1)/2).                                  (3.2)
```

For the clean rows the displayed boundary factor is `a=T-r`, giving

```text
p^(r(T-r)-r(r-1)/2).                                (3.3)
```

Because `p>L`, the factorial clearing is a `p`-unit.  With the prime
selection in (1.4), the residual boundary determinant is also a `p`-unit,
so (3.2) is the exact valuation of that minor rather than only a lower
bound.  The same statement holds for the clean block after avoiding
`d_clean`.

## 4. Prime availability

Let `Omega` be the product of the nonzero cleared integers
`W_tilde(0)` and `d_clean`.  The number of distinct primes in `[P,2P]`
which divide `Omega` is at most

```text
log|Omega|/log P.                                   (4.1)
```

The coefficient and factorial estimates already in the high-precision
ledger give

```text
log|Omega|<=N^(39/20+o(1)).                         (4.2)
```

Take `P=N^3`.  By the prime number theorem,

```text
pi(2P)-pi(P)=N^(3+o(1)),                            (4.3)
```

which dominates (4.1).  Also `P>L=N^(27/20+o(1))`.
Therefore an admissible `p` satisfying all preceding conditions exists for
all sufficiently large `N`.  This selection is allowed to depend on the
already-selected exact-order seed, just as the existing adaptive row-minor
selection does.

## 5. Unimodular shared-halo return

The matrix (0.6) is the integral translation operator

```text
f(X) -> (partial^[0]f(p),...,partial^[2r-1]f(p))
```

on `Poly_(<2r,Z)`.  Its diagonal entries are one, so `det U_p=1`.  Hasse
Taylor translation gives

```text
U_p U_(-p)=I.                                       (5.1)
```

Thus the full shared halo can be returned to one-node Hasse coordinates
without a factorial, a Vandermonde determinant, or a saturation index.  In
the terminology of `HaloEnhancedCommonRoy`, this constructs the algebraic
`SharedHaloReturn` after replacing the multi-node value packet by the
single-node confluent packet.

The relative graph still has a free rank-`2r` endpoint, now equipped with a
canonical based coordinate system.  To consume it in the proof one still
needs the actual weighted-T2 image of this Hasse coordinate system and the
projected Gram identity.  Unimodularity does not determine that metric.

## 6. Consequence

The active high-precision transport should be redesigned around one prime
and Hasse levels, rather than multiple prime nodes followed by a fold.  This
deletes three previously open costs:

1. the node-fold naturality problem;
2. the loss of the product of distinct labelled-prime owners under folding;
3. the Vandermonde/factorial cost of returning the shared halo.

The remaining target is narrower:

```text
SinglePrimeWeightedHaloBridge:
  emit the high-precision T4 based map on labels (p,0),...,(p,r-1);
  identify its shared 2r Hasse halo with U_p;
  construct the actual projected weighted-T2 halo map in these bases;
  bound its normalized determinant while paying the rowwise F_L clearing.
```

## 7. Reproduction

Run

```powershell
python computations/check_t4_single_prime_confluent_high_precision_pairing.py
```

The checker verifies (0.1)--(0.3) on exact derivative-orbit packets, finds a
single prime above `L` with a `p`-unit boundary determinant, proves the clean
and full-halo Hasse translation matrices unimodular, checks the exact Hasse
divisibility in (3.1), and verifies paired rank `2r`.

## 8. Post-audit weighted endpoint

`T4-SINGLE-PRIME-REPEATED-T2-LINE-WEIGHTED-HALO-BRIDGE-AUDIT.md`
constructs the metric endpoint anticipated in Section 6 on a restricted but
actual determinant source: take one copy of the genuine `B=5` weighted T2
exterior line for each of the `2r` Hasse grades.  The resulting Gram is
`q_* U_p^t U_p`, and its projected halo determinant is exactly `q_*^r`.

Thus the weighted cross-pairing is no longer open for this repeated-line
grade object.  What remains open is the literal high-precision orbit/T4 map
into that grade object and its rowwise factorial/adelic ownership.  The
stronger full raw-source weighted Gram remains unconstructed.
