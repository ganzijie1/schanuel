# Exact A3 shift holes in the terminal staircase

## 1. Cover-exponent coordinates for selected rows

Put

```text
B=2L+1,
d_q=floor((3 floor(q/B)+1)/2).                  (1.1)
```

For a coefficient row `(q,n)`, define

```text
I=L+q+n,       J=L+q-n.                        (1.2)
```

Then

```text
I+J=2(L+q),       n=(I-J)/2.                   (1.3)
```

### THEOREM 1.1 -- STAIRCASE AS A COVER-ORTHANT CUT

At every preterminal order `q<Q_L`, the selected central interval is
exactly

```text
I>=d_q,       J>=d_q.                          (1.4)
```

### Proof

The selected interval is

```text
-L-q+d_q <= n <= L+q-d_q.                     (1.5)
```

Substitution in (1.2) turns its left and right inequalities into `I>=d_q`
and `J>=d_q`, respectively.  QED.

Thus the two deleted angular tails are literally the two coordinate-edge
strips in the A3 cover exponents.

## 2. Multiplication by the common power-residue shift

Multiplication by `eta=ab` raises both cover exponents by one.  On row
labels it acts as

```text
tau(I,J)=(I+1,J+1),       q -> q+1,       n -> n. (2.1)
```

Write `d(c)=floor((3c+1)/2)` for the common depth in relation block `c`.
Explicitly,

```text
d(2r)=3r,
d(2r+1)=3r+2.                                 (2.2)
```

Hence the block-boundary increments alternate:

```text
d(2r+1)-d(2r)=2,
d(2r+2)-d(2r+1)=1.                            (2.3)
```

### THEOREM 2.1 -- SINGLE-LAYER SHIFT-HOLE THEOREM

Suppose `(I,J)` is selected at order `q` and `q+1<Q_L`.

1. If `q` is not the last order of an even relation block, then
   `tau(I,J)` is selected at order `q+1`.
2. If

   ```text
   q=(2r+1)B-1,                                (2.4)
   ```

   then `tau(I,J)` fails to be selected if and only if

   ```text
   min(I,J)=3r.                                (2.5)
   ```

3. Every failed point in item 2 returns after one further class shift:

   ```text
   tau^2(I,J) is selected at q+2.              (2.6)
   ```

### Proof

Inside a relation block the depth is constant, so increasing both cover
coordinates preserves (1.4).  At an odd-to-even block transition the
depth rises by one, exactly matching the rise of `min(I,J)`.

At an even-to-odd transition it rises by two.  A selected point with
`min(I,J)>3r` therefore remains selected, while a point with minimum `3r`
is sent to minimum `3r+1<3r+2` and is omitted.  Since `B>=3`, the next
order remains in the same new block; a second shift gives minimum
`3r+2`, equal to its depth.  QED.

The holes are therefore isolated one-layer strips on the two coordinate
edges.  There is no interior or multi-order gap in a common power-residue
string.  This is a statement about the free `O[[U,V]]` basis
`1,eta,eta^2,eta^3`, not yet about the divisor-class modules; see note 173.

## 3. Compatibility with the four-state resolution

Four class shifts satisfy

```text
eta^4=UV.                                       (3.1)
```

Theorem 2.1 shows that along any four consecutive shifts, a failure of row
selection can occur only at one of the two cover-coordinate edges and lasts
for exactly one intermediate order.  This has three consequences:

1. strict-interior A3 strings remain entirely inside the selected row
   module;
2. every nonterminal failure factors through a single coordinate-edge
   conormal generator;
3. the next A3 differential has an available selected row on which to pair
   that generator.

Items 1--2 are the row-index version of the localization and boundary-
commutator theorems in notes 146 and 167.  Item 3 identifies why the local
two-periodic resolution cannot leave a long unpaired boundary string.

### REDUCTION 3.1 -- HOLE PAIRING IDENTITY

To prove the complete preterminal A3 incidence comparison it is now enough
to check, at the holes (2.4)--(2.5), that the two consecutive coefficient
maps have the same unit and opposite Koszul signs as the local matrix
factorization.  Unit nonvanishing is supplied by note 168.  Only the sign
and residue labeling at this explicit arithmetic progression remain.

No check is needed in the interior or at odd-to-even block boundaries.

## 4. The terminal quota as an endpoint segment

At `q=Q_L`, the full central slice would again begin at

```text
I=d_(Q_L).                                      (4.1)
```

Increasing the angular character `n` by two increases `I` by two and
decreases `J` by two.  The quota rule chooses the first consecutive rows of
each parity beginning at the left angular endpoint.  In cover coordinates,
it therefore chooses the initial endpoint segment

```text
I=d_(Q_L), d_(Q_L)+2, d_(Q_L)+4,...            (4.2)
```

with the trace correction deciding which of the two residue parities starts
first.

This proves combinatorially that the terminal comb is an endpoint flag,
not an arbitrary subset.  Once the one-edge homology is identified with a
scalar Jacobi string, (4.2) is exactly the consecutive endpoint-coordinate
hypothesis of note 156.

## 5. Boundary

This note proves the complete support pattern of the common-residue defect
and the endpoint nature of the terminal quota.  It does not yet verify the
coefficient signs at the isolated holes or construct the global homology
identification.  Those are now finite residue calculations on the sequence
`q=(2r+1)(2L+1)-1`, rather than an unrestricted two-dimensional staircase
problem.

### Later resolution of the local hole calculation

Note 196 proves that every hole lies in character `0` or `2`, gives its
left- and right-edge internal residue explicitly, and fixes the Koszul sign
in the simultaneous algebraic model.  For the actual filtered coefficient
map the sign comparison is reduced to one explicit four-unit cocycle
identity.  Global missing-edge saturation and spectral-band identification
also remain open.

Note 197 proves this unit cocycle from the global nature of the coordinate,
output-unit, and source-basis gauges.  Hence the local hole pairing is now
closed; the stated global targets are unchanged.
