# REMBT adjacent derivative success-chain audit

## 0. Scope and outcome

This audit extends the active-balance search for natural adjacent maps

```text
D : R(q+1,B,T+1) -> R(q,B,T).
```

The declared finite search band is

```text
11 <= q <= 16,
round(q^(4/5))-2 <= B <= round(q^(4/5))+2,
p <= B prime,
T=floor(qB/2)-delta,  0 <= delta < 16.             (0.1)
```

The DVR residual scan is sequential: only the four current characteristic
profiles are retained.  Extending the exact HNF/Smith-map stage directly to
`q=40` is not a reasonable low-memory computation with the present dense
implementation, so (0.1), rather than an unevidenced `q<=40` claim, is the
declared range.

There are five double-positive adjacent residual edges in (0.1).  Exact
actual-group maps leave exactly one complete strict-mark/Tor/Fitting success:

```text
(14,7,46,2) -> (15,7,47,2).                         (0.2)
```

It is isolated.  No length-two chain of complete successful edges occurs in
the declared search.

## 1. All double-positive candidates

Here `H_t,H_s` list positive-primary Smith exponents, `C` is the cokernel,
and `k` is the primary length of the kernel.

| target `(q,B,T,p)` | `eta_t -> eta_s` | `H_t` | `H_s` | `C`; `k` | character unit | complete result |
|---|---:|---:|---:|---:|---:|---:|
| `(14,7,46,2)` | `1 -> 2` | `(4)` | `(4)` | `()`; `0` | `1 mod 2` | pass |
| `(15,8,60,3)` | `1 -> 1` | `(1,3)` | `(2)` | `(1,1)`; `0` | none | fail |
| `(15,8,58,3)` | `1 -> 1` | `(2)` | `(1)` | `(1)`; `0` | none | fail |
| `(16,7,54,2)` | `2 -> 1` | `(4)` | `(3)` | `(1)`; `0` | none | fail |
| `(16,8,61,3)` | `1 -> 3` | `(2)` | `(1,3)` | `()`; `2` | `2 mod 3` | fail Tor/Fitting |

The last row is an important boundary case.  Its actual group map is
surjective and its common mod-three character is pulled back by a unit, but
the marked cyclic source direction has length three while the target has
length two.  The degree-one lift therefore has an extra factor of three, so
the marked `Tor_1(-,F_3)` map is zero.  The noncyclic source and length-two
kernel also prevent this row from being confused with the isomorphism (0.2).

## 2. Chain check

The successful edge (0.2) lies on the fixed diagonal

```text
B=7, p=2, T-q=32.
```

The residual values at the nearby vertices are

```text
(q,T):       (13,45) (14,46) (15,47) (16,48) (17,49)
eta:             -1       1       2       0       0. (2.1)
```

Thus neither adjacent edge can concatenate with (0.2).  The two residual
edges `(15,8,60,3)->(16,8,61,3)` and
`(16,8,61,3)->(17,8,62,3)` do concatenate before actual-map filtering, but
the first has nonzero cokernel and zero character pullback.  Hence this is a
length-two residual chain, not a successful strict chain.

## 3. Necessary filters and sufficient finite criterion

For an adjacent edge, the ordinary top-degree multiplier is `T+1`.
Consequently

```text
p does not divide T+1                                      (3.1)
```

is necessary for the unnormalised free top line to be primitive.  It is not
sufficient for the actual saturated terminal map: all three cokernel
failures in the table have unit top multipliers `61`, `59`, and `55`.

For cyclic actual primary groups `H_s=Z/p^h_s` and `H_t=Z/p^h_t`, a complete
finite success is certified by

```text
eta_s,eta_t > 0;
the actual map has unit scalar on the marked line;
h_s=h_t;
the terminal character pulls back by a unit.              (3.2)
```

Then the group map and marked Tor map are isomorphisms and the cyclic marked
higher-Fitting staircase is transported.  Conversely, unit marked transport
plus nonzero strict marked Tor forces equal cyclic lengths.  In particular,
`h_s<h_t` forces a nonzero cokernel, while `h_s>h_t` makes the degree-one Tor
scalar divisible by `p` even when the degree-zero map is a unit surjection.

For noncyclic groups, abstract total length is insufficient.  One must
compute the actual map, the marked cyclic summand, the induced Tor map, and
the full higher-Fitting identities.  The fifth row demonstrates exactly why
surjectivity plus a unit character is not itself the complete criterion.

## 4. Status

```text
DECLARED_ADJACENT_SEARCH_RANGE: q=11..16 ACTIVE-BALANCE BAND
DOUBLE_POSITIVE_RESIDUAL_EDGES: 5
COMPLETE_STRICT_TOR_FITTING_SUCCESSES: 1
UNIQUE_SUCCESS_IN_DECLARED_RANGE: (14,7,46,2)->(15,7,47,2)
LENGTH_AT_LEAST_TWO_COMPLETE_SUCCESS_CHAIN: FALSE
P_NOT_DIVIDE_T_PLUS_ONE_IS_SUFFICIENT: FALSE
EQUAL_CYCLIC_SMITH_LENGTH_PLUS_UNIT_ACTUAL_MAP: FINITE_SUFFICIENT
INFINITE_SUCCESS_FAMILY: NOT CLAIMED
SCHANUEL_PROVED: FALSE
```

## 5. Reproduction

Fast contract and chain check:

```powershell
python computations/check_rembt_adjacent_derivative_success_chain.py
```

Recompute the sequential residual scan:

```powershell
python computations/check_rembt_adjacent_derivative_success_chain.py --scan
```

Recompute all five dense exact HNF/Smith maps sequentially:

```powershell
python computations/check_rembt_adjacent_derivative_success_chain.py --full-maps
```

