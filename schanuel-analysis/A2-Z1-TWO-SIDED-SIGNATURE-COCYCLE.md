# A=2, z=1: complete low-degree two-sided signature graph

Date: 2026-11-26

## 0. Outcome

The direct 84-coordinate Laplace sector is replaced here by a canonical
two-sided signature.  The complete assignment-reachable graph through
normalized degree three was enumerated for the first two stable periods
`r=7,...,14`, with the row and column residues retained in every state.

Three of the four transitions close literally.  The fourth does not:

```text
r=7 -> 11     closed;
r=8 -> 12     closed;
r=9 -> 13     four strict new entrants;
r=10 -> 14    closed.
```

The exceptional source coordinate is structurally singular at `r=9` and
becomes nonzero at `r=13`.  The four entrants are therefore not merely a
change of Hungarian potentials.  Direct `F_2[[q]]` elimination shows that
their sum has coefficient one at normalized degree two.  This is a genuine
coefficient entrant, not only an assignment-valuation obstruction.

Consequently the proposed period-four finite graph on the present
two-sided signatures is false as stated.  Further state enlargement or an
all-order structural-singularity analysis is required.

## 1. Canonical signature

For a fixed outer state `T`, split the columns of `Core_(r+4,T)` as

```text
P_T = (W\T) union ({6}x{0,1,2}),
Q_T = C_(r+4,T) \ P_T.
```

Here `P_T` consists of the nine unshifted insertion columns.  If the old
`3r` rows consume `I subset P_T`, then the twelve new rows consume a set
`D subset Q_T`, and column counting forces

```text
|D| = |I| + 3.
```

The audited state records

```text
(r mod 4, T, I, D,
 residues of the twelve new rows,
 residues of I,
 residues of D,
 minimum normalized assignment degree).
```

This definition does not choose a good-sector target `T'`; hence it also
records the terms omitted by the 84-coordinate construction.  The earlier
forced edge `(6,2)->(6,2)` is represented by a state with `(6,2) in I`.

## 2. Exhaustive low-memory enumeration

Take a valid Hungarian dual for the full core.  Every edge has nonnegative
reduced cost.  Therefore a perfect matching of total reduced cost at most
three can use only an edge of reduced cost at most three.

For the twelve new rows, the union of those incident columns has size at
most eighteen throughout `r=7,...,14`.  A subset dynamic program enumerates
all bottom-row column sets and their minimum costs using at most `2^18`
mask slots.  For every surviving set, an exact rectangular assignment on
the complementary old-row block determines whether it extends to a full
matching.  Since `(I,D)` depends only on the bottom column set, retaining the
minimum bottom cost for each set loses no reachable signature.

Thus the enumeration is exhaustive through degree three; it is not a
sample of matchings.  The complete graph sizes and degree histograms are

```text
r     states       degrees 0,1,2,3
7       1767       238,261,196,1072
8       1011        87,124,177,623
9        664        95, 18, 93,458
10       342        90, 38,105,109
11      1767       238,261,196,1072
12      1011        87,124,177,623
13       668        96, 18, 94,460
14       342        90, 38,105,109
```

Canonical SHA-256 hashes in the checker bind every `T,I,D`, every residue
field, and every degree.  The hashes agree on `7/11`, `8/12`, and `10/14`.
The `9/13` hashes differ by exactly four states.

The audit also fixes a subtle implementation hazard.  The older pure-Python
Hungarian routine uses a finite sentinel and can return a sentinel-sized
number on a structurally singular matrix.  This checker first performs an
explicit support-feasibility assignment and invokes the dual routine only
after feasibility has been established.

## 3. Earliest strict entrant in the audited stable cycle

The unique exceptional outer state is

```text
T = {(3,0),(4,0),(5,0)}.
```

At `r=9`, the full `39 by 39` support matrix has no perfect matching, so its
determinant is identically zero.  At `r=13`, the assignment base of the full
`51 by 51` core is `3676`, and the four new signatures are

```text
degree 0: I={},
          D={(7,0),(7,1),(8,0)};

degree 2: I={},
          D={(7,0),(8,0),(8,1)};

degree 3: I={},
          D={(7,0),(7,2),(8,0)};

degree 3: I={(6,2)},
          D={(7,0),(7,1),(7,2),(8,0)}.
```

This is the earliest failed transition when the already audited stable cycle
is read in order `r=7,8,9,10`.  It is separate from the previously known
preperiod failure `r=6 -> 10`.

## 4. Coefficient check over `F_2[[q]]`

All series below are normalized by the full assignment base and truncated
at eight relative degrees.  For the `r=13` entrant coordinate, direct series
elimination gives

```text
full Core_(17,T)                   0b00010100;
sum of the four entrant terms      0b11110100.
```

Their difference starts only at degree five.  Coefficient by coefficient
through degree three, both sides are

```text
(q^0,q^1,q^2,q^3) = (0,0,1,0).
```

In particular, the first new coefficient occurs at degree two.  Although a
degree-zero assignment signature is present, its determinant contribution
cancels at degrees zero and one.  The distinction between tropical
reachability and actual series coefficients is therefore essential.

As a second check, at `r=7` and the same `T`, the old 84-sector has the
documented remainder of valuation three.  Summing the complete two-sided
signature graph instead agrees with the full core in every coefficient
through degree three.  Thus the enlarged signature type repairs that local
coefficient omission, even though the type itself fails to close at the next
period for residue one.

## 5. Consequence for the A2 chain

The computation proves a finite graph at each audited order, but disproves
literal period-four closure of the current state type.  Any valid next
induction must explain the support transition

```text
structurally singular at r=9  ->  four live signatures at r=13
```

and must preserve coefficient data, not only minimum assignment costs.
Plausible next interfaces are an age/defect flag for formerly missing
support components, or a wider two-ended window whose support graph is
already stable before coefficient truncation.  Neither is proved here.

## 6. Status

```text
canonical two-sided signature                                 DEFINED;
complete reachable graph r=7..14 through degree three       PROVED;
transitions r=7,8,10 -> r+4                           EXACTLY CLOSED;
transition r=9 -> 13                             FOUR NEW ENTRANTS;
first entrant assignment degree                                 ZERO;
first entrant coefficient at normalized degree two             ONE;
84-sector degree-three mismatch                    REPAIRED LOCALLY;
period-four closure of the present signature type               FALSE;
finite all-order two-sided cocycle                              OPEN;
uniform all-r Hungarian potentials                              OPEN;
all-order ExpandedBoundaryClosure(3)                            OPEN;
BinaryDoubleHasseStrictness                                     OPEN;
TwoPrimaryPrimitiveContent                                      OPEN;
PBH                                                        NOT CLAIMED;
Schanuel                                                   NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_two_sided_signature_cocycle.py
```

to regenerate the eight complete graphs, verify their canonical hashes,
check the exact four-state difference, and reproduce both coefficient-level
certificates over `F_2[[q]]`.
