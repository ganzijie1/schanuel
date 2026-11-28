# T4 all-`q` adjacent collar with the second Koszul jet

Date: 2026-11-26

## 1. Verdict and exact scope

Fix the production cutoffs

```text
M = number of orbit modes,
E = number of Euler levels k=0,...,E-1,
R = ordinary-jet cutoff,
B = colour cutoff,
```

and retain the fixed second Roy-jet Koszul complex for

```text
I=(V-U^2,W-UV),
delta=partial_U+V partial_V+W partial_W.
```

For every `q>=0`, the adjacent production windows with multiplier degrees
`0<=s<=q` and `0<=s<=q+1` have an explicit diagonal Spencer forward collar.
Its exact labels and cardinality are proved below.  The common columns outside
that collar cancel literally after tensoring with both maps of the evaluated
second-jet Koszul complex.

For fixed `M,E,R,B`, the actual `Phi_q` column height and the second-jet
endpoint height are independent of `q`.  The only new collar coefficient is
the actual Spencer return `-sk`, whose maximum is exactly
`(q+1)(E-1)`.  Thus the collar height grows linearly in `q`, while its number
of cells becomes constant once `q>=E-2`.

This is an all-`q` theorem only for fixed production cutoffs and this fixed
two-generator Koszul prime.  It is not uniform in growing `E,M,R,B`, not an
arbitrary resolution or arbitrary prime theorem, and does not close Gate G.

## 2. Exact collar labels

Let

```text
L_q={(s,mu,k):0<=s<=q, 0<=mu<M, 0<=k<E}.                    (2.1)
```

The new layer in `L_(q+1)` is

```text
A_q={(q+1,mu,k):0<=mu<M, 0<=k<E}.                           (2.2)
```

The genuine Spencer successor is

```text
(s,mu,k) -> (s-1,mu,k-1),       coefficient -sk,             (2.3)
```

when `s,k>0`.  Since every label has at most one successor, the forward
closure of the new layer is exactly

```text
C_q={(q+1-a,mu,k-a):
       0<=mu<M, 0<=k<E, 0<=a<=min(k,q+1)}.                   (2.4)
```

Indeed, iterating (2.3) gives every displayed label, and no other label can be
reached because both `s` and `k` decrease by one at every step.  Distinct top
orders can meet only at different values of `s-k`; hence (2.4), treated as a
set, already accounts for all overlaps.

The resulting exact counts are

```text
|L_q|                 =M(q+1)E,
|A_q|                 =ME,
|C_q intersect L_q|   =M sum_(k=0)^(E-1) min(k,q+1),
|C_q|                 =M(E+sum_(k=0)^(E-1) min(k,q+1)),
N_bulk(q)             =M((q+1)E-sum_(k=0)^(E-1) min(k,q+1)). (2.5)
```

For `q>=E-2`, this stabilizes to

```text
|C_q intersect L_q| = M E(E-1)/2,
|C_q|               = M E(E+1)/2,
N_bulk(q)           = M((q+1)E-E(E-1)/2).                   (2.6)
```

The `min` in (2.5) is necessary.  For example, with `M=2,E=3`, `q=0` has
ten collar cells and two cancellable common cells, whereas every `q>=1` has
twelve collar cells.  Applying the stable formula at `q=0` would be false.

## 3. Literal actual-`Phi` identity for every `q`

Use the actual coefficient-Toeplitz entry

```text
Phi[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,t-s) m^(t-s) (k)_(r-t+s) j^(k-r+t-s),       (3.1)
```

with its standard support conditions.  Put both adjacent maps in the common
target basis

```text
0<=t<=q+1+R, 0<=j<=B, 0<=r<=R.                              (3.2)
```

For a common source label `(s,m,k) in L_q`, formula (3.1) contains no window
parameter.  It is therefore the same integer column in both windows.  The
extra target rows near `t=q+1+R` vanish for the left column by the support
condition `0<=t-s<=r<=R`.  This proves literal common-column identity for all
`q`, rather than only equality after quotient or rank comparison.

## 4. Tensor with the second relation jet

At `(U,V,W)=(3,9,27)`, write

```text
J1=J_2(d1)|_I : Z^6 -> Z^3,
J2=J_2(d2)|_I : Z^3 -> Z^6,
J1 J2=0.                                                       (4.1)
```

Every common production cell carries six endpoint columns and three
higher-coherence columns.  Consequently

```text
common endpoint columns      =6M(q+1)E,
common coherence columns     =3M(q+1)E,
cancellable endpoint columns =6N_bulk(q),
cancellable coherence columns=3N_bulk(q).                    (4.2)
```

The cancellation is literal: tensoring two equal production columns with the
same column of `J1` gives equal integer columns.  For the higher map, first
embed the left relation sources into the right global source basis using the
common production label, then the same statement holds for `J2`.  No local
basis of a smaller window is compared directly with a differently sized
basis.

For the checked production values `M=2,E=3,R=B=1`, formula (4.2) gives:

| `q` | bulk cells | cancellable endpoint | cancellable coherence |
|---:|---:|---:|---:|
| 0 | 2 | 12 | 6 |
| 1 | 6 | 36 | 18 |
| 2 | 12 | 72 | 36 |
| 5 | 30 | 180 | 90 |
| 16 | 96 | 576 | 288 |

## 5. Return coefficients and height ledger

On the collar, (2.3) gives

```text
max |sk|=(q+1)(E-1),                                        (5.1)
```

attained at the new top label `(q+1,mu,E-1)` when `E>1`.  Tensoring this
arrow with the identity on the relation-jet basis does not multiply its
column one-norm by the dimension: every tensor column still has norm `|sk|`.

For fixed `M,E,R,B`, translating `s` only translates the supported target
degrees `t=s,...,s+R`; it does not change the coefficients in (3.1).  Hence

```text
H_Phi(M,E,R,B)=max_source ||Phi_col||_1                     (5.2)
```

is independent of `q`.  If `H_J1` and `H_J2` are the maximum column norms of
the fixed evaluated relation maps, then

```text
H_endpoint=H_Phi H_J1,             H_coherence=H_J2,         (5.3)
```

also independently of `q`.  For `M=2,E=3,R=B=1`, the exact values are

```text
H_Phi=8,       H_J1=27,       H_endpoint=216,       H_J2=37. (5.4)
```

Thus the three component costs are

```text
production/conormal endpoint: O(1) in q,
Koszul coherence:             O(1) in q,
Spencer collar return:        exactly (q+1)(E-1).             (5.5)
```

This does not yet prove a subcritical global Roy height when `E,R,B,M` grow
with the main parameter.  Such a claim requires their joint scaling and the
actual T2/Roy exponent budget.

## 6. Gate consequence and boundary

For the fixed prime and fixed production truncations, the earlier finite
`q=1,2` compatibility is now an all-`q` statement.  The result supplies:

```text
exact forward collar labels for every q;
exact small-q and stable-range counts;
literal common-column identity in the actual Phi target basis;
second-jet endpoint and syzygy-coherence cancellation;
linear-q return height with q-independent endpoint height.                  (6.1)
```

Gate G remains partial.  Still missing are joint bounds when all production
cutoffs vary, arbitrary Schreyer resolutions and relation primes, localization
denominators, Roy smallness, and the same-object T2 metric.  In particular,
constant collar cardinality for fixed `E` must not be rewritten as a uniform
constant when `E` itself grows.

## 7. Low-memory checker

Run

```text
python computations/t4_all_q_second_jet_collar.py
```

The checker proves the closed label formulas for every `0<=q<=16`, verifies
actual `Phi` and second-jet tensor columns at `q=0,1,2,5,16`, checks the exact
return maximum and stable-range formulas, and avoids constructing a growing
totalized matrix.  It emits `ALL_Q_SECOND_JET_COLLAR=PASS` together with
`all_q_fixed_cutoffs_only=True`, `arbitrary_prime_claimed=False`,
`arbitrary_resolution_claimed=False`, and `gate_g_closed=False`.
