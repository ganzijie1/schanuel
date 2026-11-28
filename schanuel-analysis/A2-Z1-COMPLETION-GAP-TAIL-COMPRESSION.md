# A=2, z=1: all-order completion-gap tail compression

Date: 2026-11-26

## 0. Outcome

The infinite family of generalized external sources can be reduced to a
finite family, uniformly in the core order.  The reduction uses a literal
support-preserving alternating swap, not finite-period extrapolation.

If a source hole `h=(m,k)` with `m>=7` is exposed in the target and the
preceding chain position `(m-4,k)` is not a source hole, then every completed
matching using that source can be improved by at least four.  Such a source
therefore cannot have completion gap at most three.

For the 119 target states, all target holes lie at levels at most five, so
every source hole at level at least seven is exposed.  It follows that all
tail holes of a degree-at-most-three source form initial prefixes on twelve
fixed residue/label chains.  Together with the nine possible low insertion
slots and the identity `|H|=|E|+3`, this yields at most

```text
49,250,019
```

corner types per target, independent of `r`.

This proves the requested finite reduction.  It does not yet check `Gamma`
on all 49 million types or prove that only the known 119 states survive.

## 1. Exposed-hole swap

Fix a target `tau`, a source `sigma=(E,H)`, and optimal matchings in the
source core and its twelve-row coefficient block.  Their union is a perfect
matching of the target matrix with total excess `Gamma_r(tau,sigma)`.

Let

```text
h=(m,k) in H,
m>=7,
(m-4,k) not in H.
```

Because `(m-4,k)` is present in the source, its four-step shift `h` is used
by an old row.  If `h+(4,0)` is present in the target, it lies in the
complementary twelve-column block and is used by a new row.  Call those row
indices `j_o` and `j_n`; then

```text
j_o <= r-1 < r <= j_n.
```

The columns `h` and `h+4` have identical Hasse support because every relevant
binomial mask is periodic modulo four.  Hence exchanging the two columns
between these rows preserves both nonzero edges.  The cost decrease is

```text
[j_o m + j_n(m+4)] - [j_o(m+4) + j_n m]
 = 4(j_n-j_o) >= 4.
```

The exchanged old-column set is another valid generalized source: it replaces
the hole `h` by `h-4`.  Thus it gives a target perfect matching at least four
cheaper.  Since the target optimum is no greater than any perfect matching,
a source with `Gamma<=3` cannot contain such an exposed non-prefix hole.

This proves the exposed-hole compression lemma for every order `r`.

## 2. Why every far hole is exposed here

For each of the 119 targets, the hole set is contained in levels three,
four, and five.  Therefore, if a source hole has `m>=7`, the column `m+4`
has level at least eleven and is never a target hole.  It is present in the
target and hence exposed.

Consequently, on each fixed pair

```text
(m mod 4, k),
```

source holes are downward closed under `m -> m-4` once `m>=7`.  There are
twelve chains, starting at levels

```text
3,4,5,6
```

for each of the three labels `k`.  A low-gap hole set is therefore encoded
by twelve nonnegative prefix lengths.

## 3. Uniform finite count

The inclusion

```text
S(G_r(sigma)) subset G_(r+4)(tau)
```

forces every low source column in `E` to be the downshift of one of the
target's nine columns below level seven.  Hence `E` is a subset of nine
slots and `0<=|E|<=9`.

For `e=|E|`, the source has exactly `e+3` holes.  Distributing these as
prefix lengths over twelve chains gives

```text
C(e+14,11)
```

possibilities.  Choosing the low slots and summing over `e` gives

```text
sum_(e=0)^9 C(9,e) C(e+14,11)
 = 49,250,019.
```

This count deliberately overestimates: it ignores target containment,
support feasibility, residue-specific zeros, and coefficient cancellation.
It is nevertheless a rigorous order-independent finite bound.  Since there
are at most twelve holes, a compressed hole can never exceed level fifty.

## 4. Exact boundary

What is now proved all-order is:

1. any degree-at-most-three source has prefix-closed exposed tail holes;
2. for every one of the 119 targets, all far holes are exposed;
3. all relevant external sources belong to an explicit finite corner family
   independent of `r`.

What remains open is a uniform evaluation of

```text
Gamma_r(tau,sigma)
```

on this finite family.  “Finite” does not mean that scanning one or several
orders proves the result.  A completion type still needs a period-four
parametric primal-dual certificate or a second uncrossing argument reducing
the 49-million upper bound substantially.

The earlier reduced-cost-three edge is consistent with this lemma: its
external source has a prefix hole pattern and therefore survives tail
compression, but its full completion gap is sixteen.

## 5. Status

```text
exposed-hole compression                              PROVED ALL r;
degree<=3 tail holes are chain prefixes                PROVED ALL r;
low source slots                                      AT MOST NINE;
tail chains                                                   12;
maximum compressed hole level                                 50;
uniform corner-type upper bound                         49,250,019;
finite reduction                                         PROVED;
uniform Gamma check on all finite types                     OPEN;
119-state all-order closure                                OPEN;
PBH                                                  NOT CLAIMED;
Schanuel                                             NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_completion_gap_tail_compression.py
```

to verify the support-period identity, swap-cost formula, prefix encoding,
finite combinatorial count, and low-hole property of every audited target.
