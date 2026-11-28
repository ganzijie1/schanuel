# REMBT fixed-diagonal Smith and unit-edge audit

## 0. Outcome and finite scope

Fix

```text
B=7, p=2, d=T-q=32.
```

The exact confluent-Hasse determinantal-divisor formula was evaluated for
every full-row-rank point `6<=q<=25`.  (`q=5` is inadmissible because
`T+1=38>qB=35`.)  The active residual vertices are

```text
q = 6,7,14,15,18,19,23.                              (0.1)
```

Exact actual HNF/Smith maps give two complete unit edges:

```text
q=14 -> 15: Z/16 -> Z/16, isomorphism;
q=18 -> 19:  Z/8 -> Z/8,  isomorphism.               (0.2)
```

Both are isolated.  This finite sample supplies neither a length-two success
chain nor an eventual-period, quasipolynomial, 2-regular, or 2-automatic
theorem.

## 1. Determinantal-divisor sequence

Let `a_q` and `b_q` be the old- and augmented-node Hasse characteristic
exponents at `(q,T=q+32)`.  The exact determinantal-divisor identity gives

```text
g_q=a_q-b_q,
r_q=g_q-v_2(floor(T/7)!/floor(T/8)!).                 (1.1)
```

For the adjacent derivative from `q+1` to `q`, its scalar order in canonical
old-node generators is

```text
s_q=v_2(T+1)+a_q-a_(q+1).                            (1.2)
```

The complete finite table is:

```text
 q   T   a_q b_q  g_q  r_q   s_q
 6  38    28  24    4    4     3
 7  39    25  20    5    5     7
 8  40    21  21    0    0     2
 9  41    19  19    0    0     1
10  42    19  18    1    0     2
11  43    17  16    1    0     2
12  44    17  17    0   -1     1
13  45    16  16    0   -1     1
14  46    16  14    2    1     0
15  47    16  13    3    2     5
16  48    15  15    0    0     0
17  49    15  15    0    0     3
18  50    13  12    1    1     0
19  51    13  12    1    1     4
20  52    11  11    0    0     2
21  53     9   9    0    0     2
22  54     8   8    0    0     0
23  55     8   7    1    1     3
24  56     8   8    0   -3     1
25  57     7   7    0   -3     -
```

Here `s_q` belongs to the edge `q+1 -> q`; it can be relevant only when both
endpoint residuals are positive.  The double-positive edges are therefore
`6->7`, `14->15`, and `18->19`, with scalar orders `3,0,0` respectively.

## 2. Actual Smith verification

The determinantal endpoint gain is a candidate screen, not the actual
Delta-saturated distinguished group.  Exact group calculations give

| edge | target actual Smith | source actual Smith | cokernel | kernel length | character unit | result |
|---|---:|---:|---:|---:|---:|---:|
| `6->7` | `(3,6,8)` | `(3,5,8)` | `(1,3,6)` | `9` | none | fail |
| `14->15` | `(4)` | `(4)` | `()` | `0` | `1 mod 2` | pass |
| `18->19` | `(3)` | `(3)` | `()` | `0` | `1 mod 2` | pass |

At the remaining isolated active vertex `q=23`, the actual group is `Z/2`.
Its neighbors are inactive, so it cannot supply an adjacent success.

The new `q=18` edge transports the group, mod-two Tor, and cyclic marked
higher-Fitting staircase exactly.  Since `r_17=0` and `r_20=0`, it does not
concatenate with another successful edge.

## 3. Finite-state reduction and its boundary

The node-zero Hasse columns give unit pivots for degrees `0,...,q-1`.
After eliminating them, the characteristic calculation on `T=q+32` has a
fixed number, 33, of remaining degree rows.  Its entries are truncated
Pascal/Hasse terms

```text
binom(q+j,i) a^(q+j-i),  0<=j<=32.                   (3.1)
```

Lucas' theorem makes each fixed residue of (3.1) modulo two computable from
binary digits by finite carry state.  This explains why a 2-kernel or
automaton approach is plausible at the first residue layer.

It does not prove that `a_q`, `g_q`, the actual Smith exponent, or `s_q` is
2-regular.  Their values require valuations of all relevant determinantal
divisors, hence arbitrarily high powers of two and minimization across
changing minors.  No bound on required precision, no finite set of Smith
states, and no transition closed under the actual Delta/log relation lattice
has been proved.  Mod-two Pascal automaticity cannot be promoted to a
valuation or actual-homology automaton without those ingredients.

The finite values also rule out the simplest constant or short-period model:
the active pattern and scalar orders vary inside the sample.  They do not
rule out eventual periodicity after `q=25`, so no global negative theorem is
claimed either.

## 4. Status

```text
DECLARED_FIXED_DIAGONAL_RANGE: 6<=q<=25
EXACT_DETERMINANTAL_DIVISOR_SEQUENCE: VERIFIED
DOUBLE_POSITIVE_EDGES: 3
COMPLETE_UNIT_EDGES: q=14->15 AND q=18->19
LENGTH_AT_LEAST_TWO_SUCCESS_CHAIN: FALSE
NEW_Z_OVER_8_UNIT_EDGE: VERIFIED
FINITE_STATE_MOD_2_PASCAL_REDUCTION: AVAILABLE
FINITE_STATE_2_ADIC_SMITH_TRANSITION: OPEN
P_REGULAR_OR_P_AUTOMATIC_SMITH_SEQUENCE: NOT_PROVED
QUASIPOLYNOMIAL_SMITH_SEQUENCE: NOT_PROVED
INFINITE_CONTINUOUS_UNIT_EDGE_FAMILY: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

## 5. Reproduction

```powershell
python computations/check_rembt_fixed_diagonal_pregular_smith.py
python computations/check_rembt_fixed_diagonal_pregular_smith.py --exact-maps
```

