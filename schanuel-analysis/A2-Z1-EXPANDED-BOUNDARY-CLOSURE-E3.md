# A=2, z=1: expanded boundary closure through excess three

Date: 2026-11-26

## 0. Outcome

The forced window expansion from `m=3,4` to `m=3,4,5` has now been
audited exactly through excess three.  Write `r` for the number of core
row blocks and `N=r+4` for the total order.  A boundary state is a
three-element subset

```text
T subset {(m,k): m=3,4,5 and k=0,1,2}.
```

The boundary determinant uses the nine columns at `m=0,1,2` together
with `T`; the core determinant uses the six complementary window columns
and every column at `6<=m<N`.  All 84 states were tested by exact
`F_2[[q]]` elimination after an integral assignment normalization.

For the four consecutive core orders `r=7,8,9,10`, the states of total
excess at most three repeat exactly at `r+4`.  Their excesses and their
initial coefficients in `F_2` are unchanged.  This is the first complete
finite residue-cycle certificate for the expanded window.

It is not an all-order theorem.  The preceding transitions are not yet
stationary: at `r=6 -> 10`, for example, the state

```text
{(3,1),(3,2),(4,0)}
```

enters at excess three.  Thus the calculation identifies a preperiod and
a stable-looking first cycle, but a proof that no later state enters is
still required.

## 1. Exact low-memory method

Every nonzero matrix entry is a monomial `q^(jm)`.  For each determinant,
the checker first computes an exact minimum-cost perfect matching and
integer Hungarian dual potentials

```text
u_i+v_j <= j*m.
```

Factoring the resulting row and column powers reduces every exponent to a
nonnegative integer and makes the minimum assignment cost zero.  The
remaining determinant is evaluated over the truncated discrete valuation
ring `F_2[[q]]/(q^64)` by pivoting on a globally minimum valuation and
using exact unit-series division.  Hence every reported order below the
cutoff and its initial coefficient are exact.  If cancellation persists
through the cutoff, the assignment lower bounds certify that the state
cannot lie within total excess three.

This avoids both a symbolic determinant expansion and storage of a large
state graph.  At any time the checker holds only one matrix of at most
`42 by 42` entries, each entry represented by a 64-bit polynomial mask.

## 2. The four exact packets

For `r=7,8,9,10`, the counts by excess `0,1,2,3` are respectively

```text
r=7:   (3,3,0,15),
r=8:   (1,1,0,3),
r=9:   (1,0,0,4),
r=10:  (1,1,0,3).
```

Each individual state has initial coefficient one over `F_2`.  Therefore
the packet parity by excess is obtained by reducing these counts modulo
two.  In particular, the excess-three packet at `r=9` is even, while the
other three excess-three packets are odd.

The checker stores the complete typed lists.  It verifies literal equality
of `(excess,T)` between `r` and `r+4`, not merely equality of counts.  It
also checks the exact boundary shift

```text
ord B_T(r+4)-ord B_T(r)
  =4*sum_{(m,k) in ({0,1,2}x{0,1,2}) union T} m,
```

which follows entrywise from replacing each boundary row label `j` by
`j+4`.  The corresponding core increment is checked against the exact
change in the candidate order `mu_N`.

## 3. Preperiod obstruction

The window `m=3,4,5` is sufficient for every state found through excess
three in the audited cycle, so this computation does not force an
`m=6` enlargement.  However, equality of the retained state set is false
before the cycle.  The transition `r=6 -> 10` gains

```text
excess 3, T={(3,1),(3,2),(4,0)}.
```

This is the smallest new entrant immediately preceding the audited stable
cycle.  It rules out treating a single early residue sample as the
transition theorem.  The next mathematical target is an all-order
recurrence or cancellation quotient proving that the four typed lists in
Section 2 are invariant for every later period-four step.

## 4. Scope

The calculation establishes an exact finite closure certificate and a
precise candidate recurrent state set.  It does not prove that later
cycles cannot acquire new states, does not establish determinant parity in
all orders, and does not imply any Smith-content or PBH conclusion.

## 5. Status

```text
m=3,4,5 state enumeration through excess 3          EXACT FOR r=7..14;
initial parity of every retained state               EXACT;
first full residue cycle r=7,8,9,10 -> r+4     EXACT FINITE CLOSURE;
preperiod transition r=6 -> 10                  NOT CLOSED;
need for an m=6 window in audited cycle              NOT FOUND;
all-order ExpandedBoundaryClosure(3)            OPEN;
BinaryDoubleHasseStrictness                      OPEN;
TwoPrimaryPrimitiveContent                      OPEN;
PBH                                              NOT CLAIMED;
Schanuel                                         NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_expanded_boundary_closure_e3.py
```

for the exact certificates.
