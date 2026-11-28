# Adjacent Gamma quotient and arithmetic-layer audit

Date: 2026-11-27

## 1. Verdict

For the homotopy-corrected production-preserving transfer `S_q`, both
degree maps are primitive injections and the adjacent quotient is a free
two-term complex of ranks `(6,6)`.  In explicit saturated quotient bases its
differential is independent of `q`:

```text
D_Q=
[1 0 1 0 0 0]
[1 1 2 2 2 0]
[0 0 1 0 0 0]
[0 0 2 2 2 1]
[0 0 0 1 0 0]
[0 0 0 0 1 0].                                      (1.1)
```

It has determinant one, six unit Smith factors, and zero integral homology.
More strongly, the short exact sequence of adjacent complexes splits by
integral chain maps:

```text
C_Gamma(q+1) congruent
S_q C_Gamma(q) direct-sum (Z^6 --D_Q--> Z^6).         (1.2)
```

Thus the standard growing-layer filtration contains no hidden integral or
mod-`p` torsion.  Hasse/jet prolongation gives diagonal copies of (1.1), and
integral lower-triangular connection blocks remain unimodular.  Local
Bocksteins vanish at every prime.

A deliberately non-saturated arithmetic filtration can insert factors of
`p`, and a newly supplied Witt/Nygaard object could have nontrivial slopes.
Neither produces a current post-saturation gain: the first pays exactly its
own lattice index, while the second has not been typed on this same Gamma
quotient.  No positive arithmetic layer is presently constructed.

```text
ADJACENT_QUOTIENT_CHAIN_RANKS: (6,6)
ADJACENT_QUOTIENT_DIFFERENTIAL_DETERMINANT: 1
ADJACENT_QUOTIENT_SMITH: (1,1,1,1,1,1)
ADJACENT_QUOTIENT_HOMOLOGY: ZERO
ADJACENT_LAYER_CHAIN_SPLITTING: INTEGRAL
STANDARD_LAYER_FILTERED_TORSION: NONE
HASSE_JET_PROLONGATION_SMITH: ALL_UNITS
COORDINATE_TWO_STEP_FILTERED_NONUNIT_SMITH: NONE
LOCAL_BOCKSTEIN_AT_EVERY_PRIME: ZERO
GRADE_FROBENIUS_ON_ADJACENT_LAYER: NOT_AN_ENDOMORPHISM
WITT_OR_NYGAARD_POST_SATURATION_GAIN: ZERO_OR_NOT_TYPED
MINIMUM_POSITIVE_ARITHMETIC_LAYER_CANDIDATE: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 2. Saturated quotient bases

In degree one, the image of the old production sources has literal unit
pivots.  Use `(q+1,0,1)` as the unit pivot for the old collar column.  A
saturated quotient basis is then

```text
(q+1,0,0), (q+1,0,2),
(q+1,1,0), (q+1,1,1), (q+1,1,2), a_(q+1).             (2.1)
```

In degree zero, continue every old non-top row literally and pivot the two
old top columns on the two new top rows.  The complementary quotient rows
are

```text
(q+1,0,0), (q+1,1,0),
(q+2,0,1), (q+2,1,1),
Gamma(q,0,0), Gamma(q+1,1,2).                         (2.2)
```

Reducing the new boundary modulo the two images gives exactly (1.1).  This
calculation includes the collar relation and the homotopy correction; it is
not the raw six-column production tail.

The production formula depends only on `t-s`, and the two new Gamma rows
are the same coordinate rows after shifting `q`.  Therefore the matrix is
literally independent of `q`.  The checker reconstructs it through `q=12`;
the label formula proves the all-`q` assertion.

## 3. Integral chain splitting

Let `Q_i` be the quotient projections and let `sigma_1` be the coordinate
section of (2.1).  Since `D_Q` is unimodular, define

```text
sigma_0=d_(q+1) sigma_1 D_Q^(-1).                     (3.1)
```

Then

```text
Q_i sigma_i=I,
d_(q+1)sigma_1=sigma_0D_Q.                            (3.2)
```

Both sections are integral.  The based matrices

```text
[S_(q,1) sigma_1],       [S_(q,0) sigma_0]             (3.3)
```

are unimodular, and in these bases the new differential is

```text
diag(d_q,D_Q).                                        (3.4)
```

This distinguishes two statements that must not be conflated:

1. the ambient chain carrier genuinely grows by six generators per degree;
2. the newly added underlying complex is integrally contractible and adds
   no ordinary homology or torsion.

Adjoining the common-source cell does not change the quotient: `g` maps by
the identity and cancels between adjacent windows.

## 4. Production-Hasse and jet filtrations

Normalize every adjacent layer by (2.1)--(2.2).  Since `D_Q` is constant,
its coefficient derivatives vanish.  The order-`h` Hasse prolongation is

```text
J_h(D_Q)=diag(D_Q,...,D_Q),                            (4.1)
```

with `h+1` blocks.  It is unimodular, and its inverse is the corresponding
diagonal of the integral matrix

```text
D_Q^(-1)=
[ 1 0 -1 0  0  0]
[-1 1 -1 0 -2 -2]
[ 0 0  1 0  0  0]
[ 0 0  0 0  1  0]
[ 0 0  0 0  0  1]
[ 0 0 -2 1 -2 -2].                                   (4.2)
```

Consequently each jet-associated-graded layer is already contractible.
Adding integral lower-triangular Hasse connection blocks amounts to
unimodular source and target changes around (4.1); the total differential
and its contraction remain integral.  No factorial or prime valuation is
created by the divided Hasse functor itself.

As a finite diagnostic, the checker exhausts all 384 two-step coordinate
filtrations for which (1.1) is filtered.  Some associated-graded pieces can
have free transient kernel or cokernel, but every nonzero Smith factor on
both graded pieces is one.  Thus even before total contraction, none of the
literal label-coordinate filtrations exposes a hidden factor two from the
visible entries `2` in (1.1).

For a general non-coordinate filtration, total contractibility alone would
not imply filtered contractibility.  A positive claim would need a
saturated arithmetic filtration, a filtered Frobenius or theta operator,
and a primitive filtered return.  None is emitted by the current adjacent
quotient.  Choosing a non-saturated sublattice such as `pZ` manufactures
graded `p`-torsion, but saturation or return divides by the same `p` and
leaves zero net valuation.

## 5. Frobenius and Bockstein

For every prime `p`, (1.1) remains invertible over `F_p`.  Hence

```text
H_*(Q tensor F_p)=0                                   (5.1)
```

and the Bockstein for
`0->Z/p->Z/p^2->Z/p->0` has zero source and target.  It is identically zero,
not merely nilpotent.

Coefficient Frobenius acts on the constant entries modulo `p` and preserves
the same acyclic complex.  It has no nonunit relative Smith factor.  Grade
Frobenius sends a multiplier degree `s` to `ps`; for `p>=2` it leaves the
single adjacent layer and is not an endomorphism of (2.1).  A Dwork trace
back would be additional structure whose lattice index and norm must be
charged.

The structural Witt identity `FV=p` can force a nonunit scalar only after
attaching Witt levels, Frobenius, Verschiebung and restriction maps.  These
data are absent here.  In the minimal artificial model `F` is a unit and
`V=pI_6`; the six factors of `p` in `FV` are exactly the six Smith costs of
`V`, and return through `V^(-1)` pays the same denominator.  The corrected
post-saturation gain is zero.

## 6. Earliest possible positive replacement

The present quotient gives an exact no-go for valuation arising from:

```text
the underlying adjacent Gamma layer;
its standard growing-layer filtration;
integral Hasse/jet prolongation;
coefficient Frobenius or ordinary Bockstein;
an artificially inserted p diagonal after Smith accounting.
```

A minimum positive candidate would have to add a same-object saturated
arithmetic filtration `N`, a semilinear map

```text
phi_i:N^i Q -> p^i Q                                  (6.1)
```

whose divided map remains nonunit on a nonzero filtered homology class, and
a primitive return to the Gamma/Kummer or Roy endpoint that does not invert
the same `p`.  Because `Q` itself has zero homology at every prime, such a
class must come from a genuinely enlarged prismatic/Witt/relation object,
not from relabelling (1.1).  No such same-object class and return have been
constructed, so this is a specification rather than a positive candidate.

## 7. Reproduction

Run:

```text
python computations/check_t4_gamma_adjacent_quotient_arithmetic.py
```

The checker keeps only one adjacent pair and the fixed `6 x 6` quotient at
a time.  It verifies quotient bases and chain splittings through `q=12`,
Hasse/jet blocks through order six, all coordinate two-step filtrations,
and the prime/saturation ledger.  It does not use the excluded Masullo
manuscript.
