# A=2, z=1: second all-order Hall reduction of prefix corners

Date: 2026-11-26

## 0. Outcome

The first all-order uncrossing reduced every degree-at-most-three external
source to twelve prefix lengths.  A second, independent all-order reduction
comes from the support of the twelve-row coefficient block.

Four consecutive new row levels contain exactly one row of each type

```text
(j mod 4, a),  0<=j mod 4<4, 0<=a<3.
```

Likewise every coefficient column has one of twelve types `(m mod 4,k)`.
The Hasse support between these types is independent of `r`.  Applying Hall's
theorem to this fixed type graph gives 49 sharp capacity inequalities.

The result reduces the possible twelve-chain multiplicity profiles from

```text
C(23,11)=1,352,078
```

to exactly

```text
356,703.
```

After restoring the choices of low source columns `E`, the exact maximum over
the 119 targets falls from the previous uniform bound `49,250,019` to
`21,474,922` corner types.  This is still too large for a naive symbolic
Gamma table, but it is a strict 56 percent reduction and supplies strong
aggregate prefix-length inequalities.

## 1. Fixed support graph

For a column type `t=(rho,k)`, let `N(t)` be the set of row types `(s,a)` for
which

```text
bit(rho,a) bit(s,k)=1.
```

In the order

```text
(rho,k)=(0,0),(0,1),(0,2),...,(3,2),
```

the neighbour-set sizes are

```text
4,2,2, 8,4,4, 8,4,4, 12,6,6.
```

If `c_t` is the number of coefficient columns of type `t`, Hall's theorem is
equivalent to

```text
sum_(N(t) subset R) c_t <= |R|
```

for every subset `R` of the twelve row types.  It is sufficient to include
all copies of a type: adding another copy changes the left cardinality but
not its neighbour union, so a worst Hall subset contains either all or none
of the copies of each type.

The `2^12` row subsets collapse to 49 distinct sharp type-mask capacities.
These conditions are necessary and sufficient for a perfect matching in the
coefficient-block support graph; this is an exact Hall reduction, not a
relaxation.

## 2. Aggregate prefix constraints

Three transparent members of the 49-inequality system are

```text
sum_rho c_(rho,1) <= 6,
sum_rho c_(rho,2) <= 6,
sum_k   c_(0,k)   <= 4.
```

The first two say that the columns restricted respectively to odd new rows
and to new rows of residues two or three cannot exceed the six compatible
row types.  The third says that residue-zero columns, which only see the
`a=0` rows, cannot exceed four.

For a target let `a_t` count its nine insertion columns by type, let `e_t`
count those consumed by old rows, and let `ell_t` be the twelve prefix
lengths of the source holes.  The coefficient multiplicities are exactly

```text
c_t = a_t - e_t + ell_t.
```

Thus every Hall capacity immediately becomes a necessary linear inequality
between the prefix lengths and the low-column choices.  These constraints
are uniform in `r`.

## 3. Exact finite counts

The checker enumerates integer vectors `c>=0` with `sum c=12`, pruning a
partial vector as soon as one of the 49 capacities is exceeded.  It retains
only 356,703 profiles and uses roughly four megabytes for them.

For a fixed target and fixed `c`, a choice of actual insertion slots `E` is
valid precisely when

```text
ell = c-a+e >= 0.
```

The prefix hole set is then uniquely determined by `ell`.  Counting these
slot subsets gives exact Hall-surviving corner counts across the 119 targets:

```text
minimum: 12,673,240;
maximum: 21,474,922.
```

The maximum occurs at

```text
E_t={(2,0)},
H_t={(3,1),(3,2),(4,1),(4,2)}.
```

These counts include sources with large completion gap.  They are support
candidates, not degree-three survivors.

## 4. Boundary of the result

Both reductions are now genuinely all-order:

1. exposed-hole uncrossing forces prefix-closed tails;
2. exact Hall capacities restrict the twelve prefix multiplicities.

No fixed-order matching scan is used in either proof.  What remains is
metric rather than support-theoretic: prove `Gamma>=4` uniformly for every
external Hall-feasible corner, or derive another alternating-path inequality
that cuts the 21-million family further.

The observed low-degree graph has only prefix lengths zero or one and
`|E|<=2`, but those stronger statements currently have only finite evidence.
They are not asserted as all-order lemmas here.

## 5. Status

```text
bottom support Hall system                         PROVED ALL r;
irredundant capacity inequalities                            49;
Hall-feasible multiplicity profiles                       356,703;
aggregate k=1 capacity                                          6;
aggregate k=2 capacity                                          6;
aggregate residue-0 capacity                                    4;
minimum corner types per 119 target                     12,673,240;
maximum corner types per 119 target                    21,474,922;
second finite reduction                                  PROVED;
uniform Gamma certificate                                  OPEN;
119-state all-order closure                                OPEN;
PBH                                                   NOT CLAIMED;
Schanuel                                              NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_second_hall_prefix_reduction.py
```

to reconstruct the fixed support graph, derive the 49 capacities, enumerate
the exact Hall profiles, and reproduce the targetwise corner counts.
