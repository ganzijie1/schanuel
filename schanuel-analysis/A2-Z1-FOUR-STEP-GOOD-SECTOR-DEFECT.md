# A=2, z=1: exact four-step good sector and the first two-sided defect

Date: 2026-11-26

## 0. Outcome

There is an exact coefficient-bearing four-step Laplace sector with 84
coordinates.  It is not, however, the whole four-step cocycle through excess
three.  A term outside that sector already occurs at assignment excess one for
a state retained by the expanded-boundary certificate, and a direct truncated
series comparison gives a literal coefficient mismatch at degree three for
another one of the 84 states.

This gives a strict correction to the proposed direct use of a clean
fixed-band transfer.  The next object must retain two-sided defect signatures;
the boundary subset `T` alone is insufficient.

## 1. The exact 84-coordinate identification

Put

```text
W = {(m,k): m=3,4,5 and k=0,1,2}.
```

The core matrix at core order `r` and state `T` has row set

```text
R_r = {(j,a): 0<=j<r and 0<=a<3}
```

and column set

```text
C_(r,T) = (W\T) union {(m,k): 6<=m<r+4 and 0<=k<3}.
```

Split the nine elements of `W` into the three positions at `m=3` and the six
positions at `m=4,5`.  Every three-subset `T` is uniquely encoded by

```text
A = ({3}x{0,1,2}) \ T,
B = T \ ({3}x{0,1,2}),
|A|=|B|=j.
```

The level counts are therefore

```text
j=0,1,2,3:  1,18,45,20,
```

whose sum is `84=C(9,3)`.  This is precisely the exchanged-subset
parametrization behind the `(m1,m2)=(3,6)` row-column signature count in
Alekseyev--Khomovsky, *Constructive recurrences for determinants and
permanents of banded Toeplitz matrices*, Theorem 4.1
([arXiv:2609.13674](https://arxiv.org/abs/2609.13674)).  The equality of counts
is thus supported here by an explicit bijection, not by numerology.

It does not by itself identify our matrices with their clean-band family.  Our
raw Hasse matrices are dense; band localization appears only after tropical
normalization, and the left window is a persistent corner defect.

## 2. Exact four-step good-sector identity

Let `S(m,k)=(m+4,k)`.  Hasse periodicity and the monomial cost give, for every
old row,

```text
bit(m+4,a)=bit(m,a),
j(m+4)=jm+4j.
```

Inside `C_(r+4,T)`, the shifted old columns `S(C_(r,T))` have the twelve-column
complement

```text
L_T = (W\T) union ({6}x{0,1,2}) union S(T).
```

More generally, for every three-subset `T'`, the set `S(C_(r,T'))` is a
`3r`-column subset of `C_(r+4,T)`, with complement

```text
D_(T,T') = (W\T) union ({6}x{0,1,2}) union S(T').
```

Laplace expansion along the old `3r` rows therefore contains the exact good
sector

```text
q^(6r(r-1)) sum_(|T'|=3)
    sign(T,T') det Core_(r,T') det H_(r;T,T'),
```

where `H_(r;T,T')` is the `12 by 12` Hasse submatrix on the four new row
blocks and columns `D_(T,T')`.  The exponent follows from

```text
4 sum_(j=0)^(r-1) sum_(a=0)^2 j = 6r(r-1).
```

This identity is all-order and coefficient-bearing.  Its coefficient blocks
have fixed size, their masks depend only on `r mod 4`, and their exponents are
affine in `r`.  Thus it is a genuine four-step cocycle sector, substantially
stronger than the previous repetition of assignment minima.

The full Laplace expansion also contains subsets not of the form
`S(C_(r,T'))`.  Call their sum `E_(r,T)`.  Closing the proof with only 84
states would require proving

```text
ord E_(r,T) >= ord Core_(r+4,T)+4
```

for every relevant state and order.  The next section disproves this required
deletion bound.

## 3. Strict retained-state obstruction

Take the first audited stable order and the retained excess-one state

```text
r=7,
T={(3,1),(3,2),(4,0)}.
```

The naive principal embedding, which keeps the old matching and matches the
twelve new rows only to `L_T`, has exact assignment cost

```text
old optimum       360
four-step shift   252
local optimum     547
total            1159.
```

The actual `r+4` optimum is `1158`.  Hence even the minimum layer requires a
non-principal exchanged state.  Minimizing over all 84 good-sector targets
`T'` does recover `1158`, exactly as the exchanged-subset interpretation
predicts.

But the 84-sector still fails at the coefficient level needed here.  In the
same new core matrix, force the old row `(6,2)` to use the newly inserted
column `(6,2)`.  This column is neither a shifted old core column nor a shifted
`T'` slot.  The exact forced assignment is

```text
forced edge cost       36
residual optimum     1123
forced total         1159 = 1158+1.
```

Thus an omitted two-sided-defect Laplace term lies only one valuation unit
above the global assignment minimum.  The low-excess deletion lemma cannot
remove it modulo `q^4`.  In this particular retained state, direct
`F_2[[q]]` calculation shows that defect terms cancel through degree four (the
remainder first appears at degree five).  Therefore the forced edge is a
strict obstruction to an estimates-only proof, but is not by itself a
coefficient counterexample.

There is nevertheless a literal coefficient counterexample among the 84
states.  At

```text
r=7,
T={(3,0),(4,0),(5,0)},
assignment base=1141,
```

exact series elimination through relative degree seven gives

```text
full Core_(11,T)                  0b1010000,
sum of all 84 good-sector terms  0b0011000,
remainder                        0b1001000.
```

The remainder has valuation three.  Hence the 84 good sector and the full
core determinant genuinely differ in `F_2[[q]]/(q^4)`; this is not merely a
failure to prove cancellation.  This `T` is not in the retained low-total-
excess packet at `r=7`, so the counterexample refutes uniform closure of all
84 principal coordinates, not the already observed finite retained-packet
repetition.

This is a strict type obstruction to importing the clean-band 84-state graph
unchanged.  It does not prove that no abstract 84-dimensional recurrence can
exist after nonlocal elimination; it proves that the direct normalized
row-column/Laplace cocycle on the current `T` coordinates is not closed.

## 4. Corrected next interface

The appropriate target is a finite two-sided signature cocycle.  A state must
record at least

```text
the three-subset T;
the exchanged shifted-window subset T';
which of the nine insertion columns (W\T) union ({6}xK)
    are consumed by old rows;
the matching number of shifted old columns consumed by new rows;
the row/column Hasse residues modulo four;
the normalized degree, truncated at three.
```

Only signatures reachable at normalized degree at most three are needed.  The
first mandatory extra signature is witnessed by `(6,2)->(6,2)` above.  This
matches the two-ended architecture suggested for fixed corner defects in
Section 6.2 of the cited paper, but that section does not supply the missing
closure theorem for our specialization.  It must be constructed and checked
here.

The all-`r` Hungarian-potential problem is correspondingly revised: seek
period-four potentials on this enlarged finite signature graph.  A separate
potential for each principal `T` state is no longer an adequate induction
invariant.

## 5. Status

```text
explicit T <-> (3,6) exchanged-subset bijection        PROVED;
84-state good-sector Laplace identity                 PROVED ALL r>=3;
fixed-size coefficient blocks, periodic masks          PROVED;
naive principal four-step embedding                    FALSE;
84-only coefficient cocycle through excess three     FALSE AS STATED;
first retained two-sided defect gap                  EXACTLY ONE;
first literal 84-sector coefficient mismatch       DEGREE THREE;
finite two-sided signature enumeration                  OPEN;
uniform all-r Hungarian potentials                    OPEN;
all-order ExpandedBoundaryClosure(3)                    OPEN;
BinaryDoubleHasseStrictness                             OPEN;
TwoPrimaryPrimitiveContent                             OPEN;
PBH                                                   NOT CLAIMED;
Schanuel                                              NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_four_step_good_sector_defect.py
```

for the exact index identities, signature bijection, assignment costs, and
the retained-state excess-one defect certificate.
