# `A=2` Z1: two-chart common-root propagation audit

Date: 2026-11-26

## 0. Result

This note does not prove `gcd(P_n,Q_n)=1` for every `n`, and it finds no
counterexample.  It gives an exact common-root dichotomy and converts the
two-chart problem into absence of pole-zero cancellation for one scalar
boundary transfer function.  This is strictly smaller than enumerating all
maximal minors, but the required all-`n` minimality theorem remains open.

The distinction from the genuine Fitting invariant is essential:

```text
gcd(P_n,Q_n)=1  =>  Delta_n=1,
```

where `Delta_n` is the gcd of all maximal minors of the full block
Casoratian.  The converse need not hold.

## 1. Shared-row kernel and exact dichotomy

Use the notation of `A2-Z1-BLOCK-CASORATIAN-BOUNDARY-WEYL.md`.  Thus
`V_n(lambda)` has block rows `m=0,...,n`, the square matrix `W_n` uses
`m=0,...,n-1`, and

```text
P_n=det W_n.
```

Let `w_n` be the final scalar row `(m=n-1,k=2)` of `W_n`, let `S_n` be
`W_n` with this row deleted, and let `r_n` be row `(m=n,k=0)` of `V_n`.
Then

```text
W_n=[S_n;w_n],
Q_n=det[S_n;r_n].                                      (1.1)
```

Define the signed maximal-minor vector `h_n` of the `(3n-1) x 3n` matrix
`S_n`.  Laplace expansion gives, up to one common harmless sign,

```text
S_n h_n=0,
P_n=w_n h_n,
Q_n=r_n h_n.                                           (1.2)
```

Therefore a common root `lambda_0` has exactly two possible causes:

1. `rank S_n(lambda_0)<=3n-2`, so every component of `h_n(lambda_0)`
   vanishes.  This is a genuine Fitting obstruction of the shared rows.
2. `rank S_n(lambda_0)=3n-1`, so `h_n(lambda_0)` spans its unique kernel,
   and both boundary pairings vanish:

```text
w_n(lambda_0)h_n(lambda_0)=0,
r_n(lambda_0)h_n(lambda_0)=0.                           (1.3)
```

This is the precise form of “common-root propagation”.  A proof must rule
out both branches.  Merely showing that the generic kernel is one
dimensional does not rule out the first branch at exceptional `lambda`.

At `lambda=0`, `W_n` is the Vandermonde on `1,2,...,2^(n-1)` tensored with
`I_3`.  Hence

```text
P_n(0)=product_(0<=i<j<n)(2^j-2^i)^3 != 0,              (1.4)
```

and zero cannot be a common root.

## 2. Boundary transfer function

Over `Q(lambda)`, the row-replacement determinant lemma applied to (1.1)
gives the exact identity

```text
Q_n/P_n = r_n W_n^(-1) e_(3n),                          (2.1)
```

where `e_(3n)` selects the replaced final row.  Thus

```text
gcd(P_n,Q_n)=1
```

is equivalent to saying that the scalar rational boundary transfer (2.1)
has no finite pole-zero cancellation after primitive normalization.

This suggests a viable all-`n` theorem: construct a minimal strong
linearization of the row-reduced polynomial matrix `W_n` and prove that its
boundary input and output are controllable and observable.  The determinant
degree is `3n` in every checked case `n>=3`, equal to the sum of the row
degrees `0+1+2` over the `n` spectral slots.  Consequently a trimmed
linearization should have state size `3n`, rather than the naive quadratic
size `6n`.  What is missing is an all-`n` explicit trimmed pencil whose two
boundary PBH tests reduce to ordinary Vandermonde determinants.

## 3. What the rank-one Weyl defect does and does not give

Recall

```text
[U,L]=I_3-3e_3e_3^t,
U_j=exp(jL)U exp(-jL)
   =[-j   1      0]
     [ 0  -j     1]
     [ j^3 -3j^2 2j].                                  (3.1)
```

The first two rows of `U_j` have a common shift form, while all non-Weyl
dependence is in the last row.  This explains why deleting the last output
row and appending the next first output row is the smallest observed
boundary chart: among all nine one-row replacements, it has the smallest
resultant bit length for `n=2,...,5`.

However, (3.1) alone does not propagate (1.3) to the two missing jets.  The
last row contains `j^3` and `-3j^2`, so conjugation creates a new boundary
moment rather than a scalar multiple of an existing row.  Closing the
argument requires either:

- a primitive recurrence for `h_n` whose two endpoint pairings form a
  coprime pair; or
- a trimmed-pencil PBH proof for the transfer (2.1).

The `3 x 3` Schur complement in the bordering identity

```text
P_(n+1)=P_n det(B_n^n-r_n W_n^(-1)c_n)                  (3.2)
```

is exact, but it is not an autonomous three-dimensional recurrence: its
entries still require the full resolvent action `W_n^(-1)c_n`.  Treating
(3.2) as a closed scalar recurrence would be circular.

## 4. Exact finite diagnostics

Exact calculations give, for `B=1,...,10`:

```text
gcd(P_n,Q_n)=1,
gcd(P_n,P_n')=1.
```

Thus in these cases `P_n` is square-free, the shared matrix never enters
the first branch at a common chart root, and every root of `P_n` is seen by
the boundary output `r_n`.

The tempting identity `Q_n mod P_n = c_n P_n'` is false already at `B=1`.
After matching leading coefficients, the difference contains

```text
-(8817 lambda^2-6676 lambda+204)/2 != 0.
```

Fixed-small-prime reduction also does not give an all-`n` proof.  Powers
`2^j` become periodic modulo a fixed prime, producing artificial common
factors once `n` reaches the multiplicative order of `2`.  A prime chosen
separately for every `n` remains a finite certificate, not an induction.

## 5. Strict boundary

```text
shared-row cofactor dichotomy (1.2)-(1.3)       PROVED for every n;
boundary transfer identity (2.1)                PROVED for every n;
lambda=0 exclusion                              PROVED for every n;
P_n,Q_n coprime for B=1,...,10                  EXACT FINITE EVIDENCE;
P_n square-free for B=1,...,10                  EXACT FINITE EVIDENCE;
all-n shared-row primitivity                    OPEN;
all-n boundary controllability/observability    OPEN;
gcd(P_n,Q_n)=1 for every n                      OPEN;
true Fitting gcd Delta_n=1 for every n          OPEN;
exact counterexample                            NONE FOUND;
Schanuel                                         NOT CLAIMED.
```

Right minimal indices are not used here and are not identified with the
degree of a polynomial right inverse.

