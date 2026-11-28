# A=2, z=1: fixed-type min-cost-flow form of the completion gap

Date: 2026-11-26

## 0. Outcome

The complete-source gap now has an exact fixed-interface formulation.  For
any source/target pair, the twelve-row coefficient assignment splits as

```text
B_r(L) = r M(L) + beta_(r mod 4)(L),
M(L)   = sum_((m,k) in L) m.
```

Here `beta` is a minimum-cost perfect matching on twelve fixed row types and
twelve coefficient columns, with edge cost `s*m`, `0<=s<4`.  Its linear dual
has only 24 potentials.  Therefore

```text
Gamma_r(tau,sigma)
 = A_r(sigma) + 6r(r-1)
   + r M(L) + beta_(r mod 4)(L)
   - A_(r+4)(tau).
```

This is an all-order identity.  It isolates the remaining obstacle exactly:
the parametric difference of the two large core assignment values `A_r`.

The conjectured dangerous-family bounds

```text
max ell <= 1,
|E| <= 2
```

remain true on the complete audited low-gap graph `r=7,...,10`, but are not
proved all-order.  A repeated-prefix source with `max ell=2` has exact gap
nine at four checked orders, so it is excluded from degree three while also
showing the next analytic margin that a uniform proof must recover.

## 1. Fixed twelve-row flow

Write the new rows as `(r+s,a)`, with `0<=s<4`.  On a supported edge to
column `(m,k)`, the assignment cost is

```text
(r+s)m = rm + sm.
```

Every perfect matching uses each coefficient column once, so the sum of the
`rm` terms is the matching-independent quantity `r M(L)`.  What remains is
the integer transportation problem

```text
min sum_(s,a,m,k) sm x_(s,a;m,k)
```

subject to one unit entering every row, one unit leaving every column, and

```text
x_(s,a;m,k)=0
```

unless

```text
bit(m,a) bit(r+s,k)=1.
```

The support depends only on `r mod 4`, `m mod 4`, `a`, and `k`.  Thus this is
a fixed twelve-row min-cost flow for each residue class.

Its dual is

```text
maximize sum u_(s,a) + sum v_(m,k),
u_(s,a)+v_(m,k) <= sm
```

on supported edges.  There are twelve row potentials and twelve column
potentials.  The checker emits and verifies such a dual through the exact
Hungarian algorithm for every certificate instance.

## 2. Completion-gap formula

Let `A_r(sigma)` be the assignment minimum of the generalized source core,
and let `L(tau,sigma)` be the symbolic twelve-column complement proved in the
support-translation audit.  Combining the source matching, the four-step row
shift, and the fixed flow gives

```text
Gamma_r(tau,sigma)
 = A_r(sigma)
   + 6r(r-1)
   + r sum_(L) m
   + beta_(r mod4)(L)
   - A_(r+4)(tau).
```

Every term is now exact.  The first, third, and fifth terms are the only ones
that grow with the corner positions; `beta` has a fixed-size dual
certificate.

A uniform proof of `Gamma>=4` can therefore be organized as parametric core
potentials plus one of finitely many 24-variable boundary-flow duals.  It no
longer requires a growing coefficient matrix.

## 3. Dangerous-family audit

Closing the 84 standard states under every assignment transition of degree
at most three on `r=7,8,9,10` gives the already certified 119-state family.
Reading the source corners on every directed edge gives

```text
r     edges       |E|=0,1,2       max prefix length
7      2411       1602,809,0              1
8      1451        857,594,0              1
9       932        780,152,0              1
10      466        303,162,1              1
```

Thus `ell<=1` and `|E|<=2` are exact finite facts on the full audited graph,
not observations from a subset of targets.  They remain conjectural for all
orders.

## 4. First repeated-prefix margin

The explicit source/target pair

```text
tau:
  E={}, H={(3,1),(3,2),(4,2)};

sigma:
  E={}, H={(3,2),(4,2),(7,2)}
```

has prefix length two on the `(m mod4,k)=(3,2)` chain.  Direct factor
assignments and the fixed-flow formula give

```text
Gamma=9
```

at `r=6,10,14,18`.

This is not an all-order proof of constant gap nine.  It is a strict finite
certificate showing that the first repeated-prefix example lies six units
above the degree-three cutoff.  It also shows why support Hall constraints
alone cannot prove `ell<=1`: the repeated-prefix block is support-feasible;
its exclusion is metric.

## 5. Remaining analytic task

The fixed boundary flow removes one source of growth, but a uniform theorem
still needs a parametric representation of

```text
A_r(sigma)-A_(r+4)(tau).
```

The natural next certificate consists of:

1. period-four core row and column potentials outside a fixed corner band;
2. a fixed boundary correction depending on `(E,H)`;
3. the 24-variable dual for `beta`;
4. a symbolic comparison proving at least four units for every external
   Hall-feasible corner.

No fixed-order scan can replace item 4.  In particular, the four equal
values for the repeated-prefix example are not extrapolated here.

## 6. Status

```text
fixed 12-row min-cost flow decomposition             PROVED ALL r;
exact Gamma formula                                  PROVED ALL r;
flow dual variables                                            24;
ell<=1 and |E|<=2 on r=7..10                      VERIFIED FINITE;
ell<=1 and |E|<=2 all-order                              OPEN;
first support-feasible repeated prefix                   EXPLICIT;
repeated-prefix exact gap                                     NINE;
repeated-prefix orders checked                         6,10,14,18;
parametric core dual                                       OPEN;
uniform Gamma>=4                                          OPEN;
PBH                                                   NOT CLAIMED;
Schanuel                                              NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_fixed_type_completion_flow.py
```

to verify the flow decomposition, its 24-potential dual certificates, the
complete finite dangerous-family table, and the repeated-prefix gap values.
