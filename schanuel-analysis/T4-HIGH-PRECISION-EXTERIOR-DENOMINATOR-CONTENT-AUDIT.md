# T4 high-precision exterior denominator/content audit

Date: 2026-11-28

## 0. Verdict

The hoped-for automatic cancellation

```text
Delta_m(C) divisible by F_L^(m-1),    F_L=(L-1)!,
```

is false, where `C` is the integer matrix whose rows are

```text
F_L y_L(p_j) R_(p_j+1) D^d
```

and `Delta_m(C)` is the gcd of all `m x m` minors.  It can fail at every
large prime `q` in `(L/2,L)` for which the node residues are separated by
an explicit truncated-log coordinate.  In exact small packets the failure
is much stronger: after rowwise primitive reduction the maximal-minor gcd
is frequently `1` or a small power of `2`.

The correct unconditional ledger remains rowwise:

```text
exterior clearing cost <= m log((L-1)!).             (0.1)
```

No same-line or Vandermonde argument reduces (0.1) to one factorial.  A
weaker leading-scale observation is nevertheless favorable: if

```text
L~T~U/log U,  U=N^u,  p_j=N^(kappa+o(1)),
```

then one row has

```text
log((L-1)!)/((T-d)log p_j) -> u/kappa.               (0.2)
```

At the active values `u=27/20`, `kappa=3`, this ratio is `9/20`.  Thus the
rowwise denominator alone uses less than half of the declared finite
factor.  This does not close the height inequality: evaluation growth,
the derivative-orbit column saturation, and the T4/T2 metric remain on the
same critical line.

```text
F_L^(m-1) EXTERIOR CONTENT:                         FALSE
LARGE-q VANDERMONDE UNIT-MINOR OBSTRUCTION:         PROVED
EXACT SMALL-PACKET SMITH SCANS:                     FAIL ONCE-PAID CLAIM
ROW-PRIMITIVE EXTERIOR CONTENT IS LARGE:            FALSE IN SAMPLES
ROWWISE FACTORIAL COST BELOW FINITE GAIN ALONE:      TRUE AT ACTIVE CONSTANTS
TOTAL HIGH-PRECISION T4 HEIGHT:                      OPEN
```

## 1. The relevant determinantal divisor

Let

```text
lambda_j=y_L(p_j)R_(p_j+1)D^d in V_Z^* tensor Q,
C_j=F_L lambda_j in V_Z^*,
C=(C_j)_(1<=j<=m).
```

For a full-row-rank integer matrix, the primitive generator of its exterior
row line is

```text
(C_1 wedge ... wedge C_m)/Delta_m(C),                (1.1)
```

where `Delta_m(C)` is the product of the nonzero Smith invariants, or
equivalently the gcd of all maximal minors.  Replacing the raw factor
`F_L^m` by one `F_L` requires

```text
F_L^(m-1) | Delta_m(C).                              (1.2)
```

Rowwise primitive normalization only removes `product_j gcd(C_j)`.  Any
additional saving must occur in the determinantal divisor of the resulting
primitive row matrix.  It is not implied by the common formula for the
rows.

## 2. A large-prime unit-minor theorem

Fix a prime `q` with

```text
L/2<q<L.
```

Then `v_q(F_L)=1`, and `q` is the only multiple of `q` below `L`.  In the
local ring `Z_(q)` write

```text
ell_L(X)=b_q(X)+epsilon X^q/q,
epsilon=(-1)^(q-1),                                  (2.1)
```

where `b_q` has `q`-integral coefficients.  Since `2q>=L`, every term with
two copies of `X^q` disappears after truncation modulo `X^L`.  Therefore,
for `i>=1`,

```text
F_L u_i^(L)(X)
 == kappa_q i X^q b_q(X)^(i-1) mod (q,X^L),          (2.2)
kappa_q=epsilon F_L/q in F_q^x.
```

Consider the `m` source columns

```text
Z^(d+i)W^0,   1<=i<=m.
```

The entry of the row `C_j` on this column is

```text
(d+i)_d F_L u_i^(L)(p_j).
```

Using `p_j^q=p_j` in `F_q`, the determinant of this submatrix is, up to
sign,

```text
kappa_q^m
product_(i=1)^m [i(d+i)_d]
product_(j=1)^m p_j
product_(a<b)(b_q(p_b)-b_q(p_a))        mod q.       (2.3)
```

This proves:

```text
LargePrimeExteriorNoCancellation:
  if q>d+m, every p_j is nonzero modulo q, and the b_q(p_j) are pairwise
  distinct, then v_q(Delta_m(C))=0.                   (2.4)
```

But `v_q(F_L^(m-1))=m-1`.  Hence (2.4) is a literal contradiction to
(1.2).  The same obstruction applies if `F_L` is replaced by the minimal
common denominator, because the coefficient of `X^q` in `u_1` has exact
denominator divisible by `q`.

This is a Stirling/Vandermonde explanation of the failed cancellation, not
an artifact of random matrices.  Varying derivative depths only changes
the falling-factorial multiplier in (2.3); it does not create the missing
`q`-content when that multiplier is a unit.

## 3. Exact Smith scans

The checker forms the complete coefficient rows, not only the witness
submatrix, and computes their Smith normal forms over `Z`.

For example,

```text
(A,B,L,nodes,d,m)=(4,2,7,(11,13),2,2).
```

With `F_L=720`, the full cleared matrix has

```text
Smith invariants       (4,24),
Delta_2(C)             96,
required F_L^(m-1)     720.
```

After primitive normalization of the two rows, its Smith invariants are
`(1,1)`, so the primitive exterior content is exactly `1`.

Further packets give:

```text
(A,B,L,nodes,d)              raw Delta_m       primitive Delta_m
(5,2,8,(11,13,17),2)           18432                  16
(5,3,9,(11,13,17),3)          1179648                  16
(6,3,10,(11,13,17,19),3)    55037657088               288
```

In each case the raw value is far below `F_L^(m-1)`.  Its apparent size is
partly ordinary row content; after primitive reduction only small
derivative/node factors remain.  No packet shows a precision-factorial
bulk in the primitive exterior line.

## 4. Minimal denominator versus the factorial upper bound

`F_L` is a convenient common denominator, not always minimal.  If

```text
D_(A,L)=lcm denominators of [X^n]u_i^(L),
                         0<=i<=A, 0<=n<L,
```

then `D_(A,L)|F_L`.  Repeating the scans with `D_(A,L)` removes the
artificial scalar `(F_L/D_(A,L))` from every row, but does not repair
once-paid cancellation.  For the first packet above,

```text
D_(4,7)=360,
Delta_2(D_(4,7)lambda)=24,
primitive Delta_2=1.
```

For `A` large relative to the truncation precision, exact scans through
`L=25` give

```text
D_(A,L)=product_(prime q<L) q^floor((L-1)/q).         (4.1)
```

Formula (4.1) is recorded here as a checked denominator pattern, not used
as an unproved theorem.  Its logarithm still has leading size
`L log L+O(L)`, the same as `log((L-1)!)`; replacing the factorial by the
minimal denominator can improve lower-order constants but not the active
power or leading logarithmic order.

## 5. What weaker amortization remains available

Without a new Smith theorem the rigorous upper bound is (0.1).  At the
first Cauchy collar,

```text
L=(1+o(1))U/log U,
T=(1+o(1))L,
log p_j=(kappa+o(1))log N,
log L=(u+o(1))log N.
```

Stirling's formula gives

```text
log F_L=(1+o(1))L log L,
(T-d)log p_j=(1+o(1))L kappa log N.
```

This proves (0.2).  For `u=27/20` and `kappa=3`, the residual fraction of
the declared finite gain after paying the rowwise factorial is

```text
1-u/kappa=11/20.                                     (5.1)
```

Thus an exterior once-paid theorem is not necessary merely to pay the
truncated-log denominators.  It would be necessary only if other owners
consume the remaining `11/20`, and those owners cannot be merged into the
denominator content without an actual determinant-line identity.

There is a more immediate unresolved cost: evaluating a degree roughly
`L+B` row at `p=N^kappa` has raw height of order `L log p`, already on the
same scale as the entire finite factor.  Consequently (5.1) is a local
denominator result, not a proof of positive total height margin.

## 6. Consequence for T4

The high-precision rank theorem survives, as does the selected-prime
modulus.  The exterior ledger must now use one of two honest routes:

1. pay the high-precision denominator row by row and find a separate
   cancellation/balanced metric for node-evaluation height; or
2. construct a new integral high-precision coefficient fibre whose based
   determinant line already contains the Stirling denominators, and prove
   its comparison with the old T4 line.

Primitive normalization of the presently emitted scalar rows does not
provide route 2.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_high_precision_exterior_denominator_content.py
```

The checker computes full Smith invariants, primitive determinantal
divisors, exact large-prime unit minors, and the active constant ratio.
