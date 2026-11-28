# A=2, z=1: support-age and generalized-corner extension

Date: 2026-11-26

## 0. Outcome

The apparent `r=9 -> 13` coefficient-two birth in the same-`T` signature
audit is not a new recurrence source.  Three of its four signatures are
ordinary 84-sector sources with a different `T'`; they carry the entire
`q^2` coefficient.  The fourth signature is a genuine corner defect, but
its series is zero through relative degree seven.

The correct transition object is the generalized corner

```text
G_r(E,H) = E union (({3,...,r+3}xK) \ H),
|H|=|E|+3,
```

together with a capped support-age label distinguishing the structurally
singular residue-one prestate at `r=9` from its live state at `r>=13`.
Closing the ordinary 84 states under all degree-at-most-three transitions
for `r=7,8,9,10` gives 119 states after exactly two nonempty generations:

```text
84 standard states -> 32 defects -> 3 further defects -> closed.
```

This is a finite audited closure candidate, not an all-order theorem.  An
exact symbolic support translation lemma is proved below.  The remaining
all-order issue is a uniform reduced-cost exclusion of sources outside the
119 states.

## 1. Exact all-order state and translation

For every core order `r`, let `E` be a finite set of columns with first
coordinate below three, and let `H` be a subset of
`{3,...,r+3}xK`, with `|H|=|E|+3`.  The displayed formula defines a square
`3r`-column generalized core for every `r`; no empirical period is used in
the definition.

Write `S(m,k)=(m+4,k)`.  A source `sigma=(E_s,H_s)` can enter a target
`tau=(E_t,H_t)` exactly when

```text
S(G_r(sigma)) subset G_(r+4)(tau).
```

When the holes in the audited family lie in levels three through five, the
twelve complementary columns are exactly

```text
L(tau,sigma)
 = [E_t union (({3,4,5,6}xK)\H_t) \ S(E_s)] union S(H_s).
```

This formula is independent of `r`.  It has cardinality twelve because
`|H_s|=|E_s|+3` and the target low corner has nine columns.  Hasse
periodicity gives

```text
bit(m+4,a)=bit(m,a),
j(m+4)=jm+4j.
```

Consequently Laplace expansion along the old rows gives the exact all-order
identity

```text
det G_(r+4)(tau)
 = q^(6r(r-1)) sum_sigma
     det G_r(sigma) det H_r(tau,sigma),
```

where the sum is over every source satisfying the inclusion condition and
`H_r` is the `12 by 12` Hasse block on `L(tau,sigma)`.  Over `F_2` there is
no sign.  Its mask depends only on `r mod 4`, while its exponents are affine
in `r`.

This is the requested symbolic support translation rule.  It is exact for
all `r`; finiteness after a degree cutoff is a separate valuation question.

## 2. Routing the supposed `q^2` birth

For

```text
T={(3,0),(4,0),(5,0)},
```

the live `r=13` transition has four low-assignment signatures.  After
shifting the old columns down by four, the three `I=empty` signatures are

```text
T'={(3,0),(3,1),(4,0)},
T'={(3,0),(4,0),(4,1)},
T'={(3,0),(3,2),(4,0)}.
```

They are standard 84-sector coordinates.  Their aggregate series has

```text
(q^0,q^1,q^2,q^3)=(0,0,1,0).
```

The only genuine defect source is

```text
E={(2,2)},
H={(3,0),(3,1),(3,2),(4,0)},
```

and its transition series vanishes through degree seven.  Thus the `q^2`
term was missed only by comparing the same outer `T`; the actual directed
cocycle already routes it across `T`.

## 3. Minimal audited finite extension

Starting from all 84 states `(empty,T)`, exhaustive degree-three closure on
the four audited residues gives

```text
generation 0: 84 states;
generation 1: 32 new states with |E|=1;
generation 2: 2 new states with |E|=1 and 1 with |E|=2;
generation 3: no new state.
```

The resulting distribution is

```text
|E|=0: 84,
|E|=1: 34,
|E|=2:  1.
```

The unique second-level state is

```text
E={(1,1),(2,1)},
H={(3,0),(3,1),(3,2),(4,0),(4,2)}.
```

It enters at assignment degree three, but its actual series begins only at
degree six.  The first coefficient-active genuine defect remains the old
`r=7` repair

```text
E={(2,2)},
H={(3,0),(3,1),(4,0),(4,2)},
```

whose relative `q^3` coefficient is one and cancels the spurious 84-sector
coefficient.

A scalar age, defect cardinality, or `E` alone cannot define the transition:
two states at the same order with the same `E={(2,1)}` but different hole
sets have different successors, and only one produces the level-two state.
The smallest newly forced hidden variable is therefore the full hole pattern
`H`, followed by a second low insertion coordinate when that pattern demands
it.

The support-age label is exact but small: it records whether the target
support is structurally live, with a capped activation bit distinguishing
the singular `r=9` exceptional target from the live `r=13` target.  It does
not replace `(E,H)`.

## 4. Exact boundary of the result

The 119 states are not closed under untruncated support.  At `r=7`, the
external Laurent-corner source

```text
E={(-1,1)},
H={(3,0),(3,1),(3,2),(4,0)}
```

has both source and coefficient-block perfect matchings and satisfies the
exact inclusion rule.  Its source, bottom, and target assignment bases are

```text
343, 563, 1141,
```

so after the four-step row shift its normalized gap is exactly `17`.  It is
excluded by the degree-three filtration, not by support.

Therefore an all-order 119-state theorem requires a uniform proof that every
external source has normalized degree at least four (or cancels through
degree three).  The current computation proves this only for the complete
audited range `r=7..10`.  No extrapolation from hashes is used as an
all-order proof.

## 5. Status

```text
generalized state G_r(E,H)                         DEFINED ALL r;
exact symbolic support translation                  PROVED ALL r;
q^2 entrant routed by three standard sources                 PROVED;
genuine fourth q^2 defect contribution                         ZERO;
scalar support-age or E-only extension                        FALSE;
full hole pattern H                                     NECESSARY;
minimal audited closed family                         119 STATES;
audited closure range                                      r=7..10;
untruncated 119-state support closure                         FALSE;
explicit external support gap                           EXACTLY 17;
all-order closure of the 119-state family                       OPEN;
uniform external-source degree bound                            OPEN;
PBH                                                    NOT CLAIMED;
Schanuel                                               NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_support_age_defect_extension.py
```

to regenerate the finite closure, verify its transition hashes, check the
symbolic complement formula on every audited edge, reproduce the coefficient
routing, and verify the external gap-17 support witness.
