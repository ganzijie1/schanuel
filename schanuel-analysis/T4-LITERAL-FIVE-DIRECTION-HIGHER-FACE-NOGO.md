# Five-direction higher-face and corner-incidence audit

Date: 2026-11-26

## Verdict

The five extra literal `K0` coordinates in the R top collar have a sharper
type than the earlier rational rank difference.  After removing the halo,
the five labels are

```text
(q+2,0,1), (q+2,0,2), (q+2,1,0),
(q+2,1,1), (q+2,1,2).                              (0.1)
```

The top-collar projection of the complete repaired literal differential has
Smith form

```text
diag(1,2,0,0,0),                                   (0.2)
```

and therefore exact degree-zero cokernel

```text
Z^3 direct-sum Z/2.                                 (0.3)
```

This is an all-window statement for the emitted translated template, not a
guess from dimensions.  The three free generators are the structural-zero
rows `(q+2,0,1)`, `(q+2,1,0)`, `(q+2,1,1)`.  The row `(q+2,0,2)` is a
primitive boundary, while `(q+2,1,2)` leaves the factor `2` after that
primitive pivot is removed.

The existing four-face completion cannot remove (0.3).  Its incidence is a
split product complex `K_four-face` with a deformation retraction to its
constant coordinate.  For every complex `D`, including this top collar,

```text
Tot(K_four-face tensor D)  retracts integrally to  D. (0.4)
```

Thus ordinary product totalization preserves (0.3).  A successful supplier
must use genuinely non-product window/B/R corner incidence.

There is one partial construction already forced by the reduced window map.
The three structural-zero classes map to zero under `q->q+1`, so the
`I-T` incidence in a window mapping telescope has a unit pivot on each of
them and kills their free rank three.  The two jet-two rows instead move by
identity into the next window.  Their residual mod-two class remains nonzero.
Thus the open supplier has now been narrowed from all five directions to a
transition-persistent mod-two jet class.

## 1. Exact top-collar matrix

All source labels have degree at most `q`, so a row with target degree `q+2`
and ordinary jet below two is structurally zero.  This gives three zero rows
in (0.1).  On the two jet-two rows the translated template has exactly

```text
(q+2,0,2):  (q,1,0) |-> 1,

(q+2,1,2):  (q,1,k) |-> 2       for k=0,...,4,
              (q,2,k) |-> 16      for k=1,2,
              (q,3,k) |-> 72      for k=1,2.          (1.1)
```

The first row is a unit pivot.  Subtracting twice that row from the second
leaves entries with gcd `2`.  This proves (0.2) directly.  Translation changes
only `q` in the displayed labels, so the calculation is uniform for every
`q>=1`.  The checker also reconstructs and compares the literal matrices for
`q=1,...,4`.

The factor `2` is the same prime visible in the literal B/R assembly, but this
audit does not identify its owner with the common-row saturation factor merely
from equality of primes.  The present owner is the R top-collar cokernel.

## 2. How the core coupling changes the K-only picture

In the canonical splitting `L_R=P_R direct-sum K_R` as graded groups, the
five coordinates (0.1) are literal coordinate vectors of `K0_R`.  Exact
regression for `q=1,2,3` gives

```text
Smith(d_K projected to the five rows)       = (8),
Smith(C projected to the five rows)         = (1,2),
Smith([C d_K] projected to the five rows)   = (1,2). (2.1)
```

Hence the isolated K-internal projection has cokernel

```text
Z^4 direct-sum Z/8,                                  (2.2)
```

whereas restoring the core-to-kernel extension coupling `C` changes it to
(0.3).  This explains why the old rank comparison saw only `(3,-2)` and why
the five target directions cannot be treated as five independent free cells.
Equation (2.1) is a finite `q=1,2,3` regression only; no all-`q` claim is made
for the split `K` basis or its factor `8`.

## 3. Product four-face no-go

Write the existing face contraction as

```text
d_K h_K + h_K d_K = I - i pi.                       (3.1)
```

On a homogeneous tensor `x tensor y`, define `H(x tensor y)=h_K(x) tensor y`.
The two cross terms involving `d_D` cancel because increasing the K degree
reverses the Koszul sign.  Therefore

```text
d_Tot H + H d_Tot = I - (i pi) tensor I_D.           (3.2)
```

This is an integral based deformation retraction, with no division and no
Smith-basis choice.  The checker instantiates (3.2) on the complete `q=1`
top-collar matrix.  The proof of (3.2) is formal for every `D`, so increasing
the window cannot turn product incidence into a killer of (0.3).

This also separates two claims which must not be conflated:

```text
four-face directions themselves are contractible       PROVED;
four-face product totalization kills literal K defects  FALSE;
typed twisted B/R corner incidence exists               OPEN.  (3.3)
```

## 4. The partial window-face construction

Let `E_q` be the rank-three span of the structural-zero labels in (0.1).
The established reduced target transition satisfies

```text
T_q restricted to E_q = 0.                            (4.1)
```

Consequently the standard telescope incidence

```text
I-T_q : E_q -> E_q direct-sum E_(q+1)                 (4.2)
```

has identity on the `E_q` coordinate.  This is a canonical unit contraction,
not an appended arbitrary column.  Exact regression verifies (4.1) for
`q=1->2,2->3,3->4`; the label rule defining the reduced transition gives the
same formula at every window.

For the two active jet-two labels, `T_q` is the label identity into the next
R tail.  Modulo two the row indexed by `(q+2,1,2)` is zero in every later
literal differential: for displacement zero its falling-factor is even, for
displacement one the binomial factor is two, and for displacement two the
top-slice coefficients in (1.1) are even.  Its target coordinate is therefore
a nonzero mod-two cokernel class, and the identity transition makes it
persistent rather than ephemeral.  The telescope identifies these copies; it
does not kill their common class.

## 5. Minimal next supplier

A candidate completing higher-face construction must provide actual matrices.
The window telescope has already supplied the three required unit pivots on
the ephemeral free part.  What remains must satisfy:

1. its image in the quotient of the two active jet-two rows is odd, so that
   it hits the nonzero class in `Z/2`;
2. the new map anticommutes with the literal production differential and the
   B/R face incidence, making the total differential square to zero;
3. it is compatible with the identity transition on the active jet-two rows;
4. it preserves the retained evaluation consumer and identifies the owner of
   every factor `2` exactly once.

These conditions are necessary, not sufficient.  The current abstract four-face labels
`(multiplier/jet,cell)` supply no typed map to (0.1), so they cannot certify
these conditions.

## Status

```text
all-q literal top-collar Smith type (1,2)       PROVED;
all-q literal top-collar cokernel Z^3+Z/2       PROVED;
q=1,2,3 K-only projected Smith type (8)         PROVED;
product four-face preservation of the defect    PROVED;
existing product incidence kills the defect     DISPROVED;
window telescope kills the three free classes   PROVED;
mod-two jet class survives that telescope        PROVED;
non-product typed corner supplier               OPEN;
actual four-face relative embedding             OPEN;
Schanuel conjecture                              OPEN.
```

## Verification

Run

```text
python computations/t4_literal_five_direction_higher_face_nogo.py
```

The checker uses exact integer matrices, verifies the translated top-row
formulas and Smith type for `q=1,...,4`, verifies the split K/coupling types
for `q=1,2,3`, verifies the reduced transitions through `q=4`, and checks the
full integral product contraction identities on the `q=1` top-collar
complex.  It emits
`T4_LITERAL_FIVE_DIRECTION_HIGHER_FACE_NOGO=PASS`.
