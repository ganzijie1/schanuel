# T4 Roy/literal conditional Schur structure audit

Date: 2026-11-28

## 0. Verdict

The literal clean/boundary pair has one exact structure strong enough to
state the missing theorem sharply, but the currently emitted matrices do
not satisfy any of the standard ready-made hypotheses that would prove the
required subcritical bound.

For a selected `2r`-frame with Gram `H`, write

```text
A=R_I X,       B=L_I X,
Sigma_R=A H^(-1) A^T,
Sigma_L=B H^(-1) B^T,
W=A H^(-1) B^T.                                      (0.1)
```

The conditional clean Gram and its normalized correlation defect are

```text
C_H=Sigma_L-W^T Sigma_R^(-1)W,
det C_H
 =det(Sigma_L)
  det(I-Sigma_L^(-1)W^T Sigma_R^(-1)W).              (0.2)
```

Equation (0.2) is the exact matrix-Christoffel/canonical-correlation form of
the missing same-object angle.  It distinguishes the two branches of the
same-marginals countermodel: their marginal Grams agree, while the final
determinant in (0.2) differs by a factor `H_0^(-2r)`.

The actual literal same-level multinode matrices do not presently supply a
classical theorem for this factor.  In the first `r=3` packet
`(A,B,T,nodes)=(3,3,7,(11,13,17))`:

- the maximal minors of each of `L`, `R`, and `[R;L]` cannot be made one
  sign by **any** diagonal source reorientation;
- the Euclidean conditional Gram is neither Toeplitz nor Hankel;
- both it and its inverse have full standard Toeplitz displacement rank
  three;
- no natural source column is supported in only one of `R` or `L`.

Thus ordinary total positivity, scalar Toeplitz/Hankel theory, and a direct
Christoffel--Darboux formula do not apply in the actual based coordinates.
The clean Vandermonde factor remains useful for local finite primitivity, but
it is only one marginal and cannot exclude the countermodel.

There is a sharp structural sufficient condition.  If a controlled integral
source change puts the selected square pair in the graph-triangular form

```text
[A;B]U=[A_0 A_1; 0 B_1],                             (0.3)
```

then

```text
|det[A;B]|/Delta_r(A)
 =|det A_0 det B_1|/(Delta_r(A)|det U|),             (0.4)
```

with the `det U` factor omitted for `U` unimodular.  The potentially huge
graph shear `A_1` disappears exactly.  This is the selected-plane analogue
of the B5 block-shear covariance and it rules out the large branch of the
same-marginals model.  Rational paired rank always gives some version of
(0.3), so the useful new hypothesis is not existence: it is integral label
ownership and subcritical height/Smith cost of `U,A_0,B_1` on the actual
Roy-short frame.

At fixed `B=5`, the absorbed extension direction now gives an actual
label-preserving diagram and actual transported weighted Gram.  The same
construction has not been extended to a growing labelled weighted T2 Gram.
A fixed bounded one-shear alphabet cannot do so: the exact `B=14` scan has
no primitive joint target among all 364 elementary one-shear planes.

```text
CANONICAL_CORRELATION_SCHUR_FACTOR:                  PROVED
GRAPH_TRIANGULAR_MIXED_DETERMINANT_CANCELLATION:     PROVED
CLEAN_MULTINODE_VANDERMONDE_STRUCTURE:               ACTUAL
VANDERMONDE_ALONE_CONTROLS_CONDITIONAL_SCHUR:        FALSE
DIAGONALLY_REORIENTED_TOTAL_POSITIVITY_AT_R_EQ_3:    FALSE_ACTUAL
CONDITIONAL_GRAM_TOEPLITZ_OR_HANKEL_AT_R_EQ_3:       FALSE_ACTUAL
SCALAR_CHRISTOFFEL_DARBOUX_APPLIES_DIRECTLY:         FALSE
CONTROLLED_INTEGRAL_GRAPH_NORMAL_FORM_ON_ROY_FRAME:  OPEN
B5_REWRITTEN_LABELLED_WEIGHTED_BRIDGE:               CONSTRUCTED_FIXED_PACKET
BOUNDED_ONE_SHEAR_ALL_B_EXTENSION:                   REFUTED_AT_B_EQ_14
GROWING_LABELLED_WEIGHTED_T2_GRAM_BRIDGE:            OPEN
SAME_OBJECT_CONDITIONAL_SCHUR_SUBCRITICAL_BOUND:     OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact correlation factorization

The block row covariance is

```text
[ Sigma_R  W   ]
[ W^T      Sigma_L ].                                (1.1)
```

Schur complementation gives (0.2).  If square roots are chosen, put

```text
K=Sigma_R^(-1/2) W Sigma_L^(-1/2).                  (1.2)
```

Then

```text
det C_H=det(Sigma_L) det(I-K^T K).                  (1.3)
```

The singular values of `K` are the canonical correlations of the clean and
boundary row spaces in the dual `H^(-1)` metric.  Paired rank says only that
they are strictly below one.  It gives no quantitative bound on their
distance from one.

Combining (1.3) with the primitive-boundary identity gives

```text
log(|det[A;B]|/Delta_r(A))
 =log P_H(A)
  +1/2 log det(Sigma_L)
  +1/2 log det(I-K^T K).                             (1.4)
```

This is an exact sufficient-condition interface.  A signed, orthogonal-
polynomial, or projected-slope theorem closes the gate if it proves the
right side of (1.4) is `o(N^u)` on the actual selected frame.  Bounds for
the first two terms without the correlation determinant are insufficient.

For the countermodel

```text
A=[I,H_0 I],
B_cancel=[0,I],       B_large=[I,0],                 (1.5)
```

the two marginal matrices `Sigma_R,Sigma_L` coincide.  Direct substitution
gives

```text
det(I-K_cancel^T K_cancel)=(1+H_0^2)^(-r),
det(I-K_large^T  K_large )
  =[H_0^2/(1+H_0^2)]^r.                             (1.6)
```

but the marginal primitive factor pairs with different placements of the
clean block, yielding normalized determinants `1` and `H_0^r`.  Equivalently,
the conditional matrices are respectively
`(1+H_0^2)^(-1)I` and `H_0^2(1+H_0^2)^(-1)I`.
The cross covariance, not the separate row Grams, records this distinction.

## 2. Actual sign-regularity test

Use the literal same-level multinode rows `h=r` in the saturated origin
kernel basis.  For `(A,B,T)=(3,3,7)` and nodes `(11,13,17)`, both `L` and
`R` are `3 by 9`, while `[R;L]` is `6 by 9`.

The exact maximal-minor sign census is

| matrix | positive | negative | zero |
|---|---:|---:|---:|
| `L` | 80 | 4 | 0 |
| `R` | 24 | 31 | 29 |
| `[R;L]` | 40 | 43 | 1 |

A diagonal source reorientation assigns signs `s_j` to the columns.  Making
all nonzero maximal minors one sign would require the affine equations

```text
sum_(j in J) s_j+t=sign(det M_J) mod 2              (2.1)
```

for every nonzero maximal minor.  Exact `F_2` elimination makes (2.1)
inconsistent for all three matrices.  Row reorientations and row
permutations change only the global variable `t`, already included in (2.1).
Therefore no diagonal row/column sign gauge makes even the maximal minors
totally nonnegative.  This rules out classical total positivity and sign
regularity in these actual coordinates.

At `r=2`, the corresponding matrices happen to be reorientable.  That
finite accident cannot support a growing theorem because failure occurs at
the next rank.

## 3. Toeplitz, Hankel, and Christoffel status

For the same `r=3` packet with Euclidean source Gram, form

```text
C=L L^T-L R^T(R R^T)^(-1)R L^T.                    (3.1)
```

Exact entry comparisons show that `C` is neither Toeplitz nor Hankel.  For
the lower shift `Z`,

```text
rank(C-Z C Z^T)=3,
rank(C^(-1)-Z C^(-1) Z^T)=3.                        (3.2)
```

Thus neither the Gram nor its inverse has the rank-two Toeplitz displacement
which would feed a scalar Gohberg--Semencul or Christoffel--Darboux formula.
This is a statement about the actual saturated-kernel basis and selected
prime nodes; a nonintegral change to an orthogonal-polynomial basis may
create structured coordinates, but its Smith and metric transition must
then be paid and has not been bounded.

There is nevertheless an exact matrix Christoffel representation: (3.1) is
the Gram of the clean rows after orthogonal projection away from the
boundary rows.  Formula (0.2) is its determinant kernel.  Calling it a
Christoffel matrix is a typing improvement, not an estimate.  A usable
orthogonal-polynomial theorem must additionally construct a measure or
moment functional whose polynomial basis is the same integral Roy frame and
whose recurrence coefficients have subcritical height.  No such measure is
currently emitted.

The reason the clean Vandermonde theorem does not suffice is now exact.  It
controls `L` relative to the next-jet lattice, while (3.1) depends on the
projection determined by `R` and on the cross block `LR^T`.  The actual `R`
and stacked matrices already fail sign regularity at rank three.

## 4. Graph-triangular sufficient condition

Let `U` be a square source comparison on the selected `2r`-plane.  Suppose

```text
[A;B]U=[A_0 A_1;0 B_1],
det A_0 det B_1 det U !=0.                           (4.1)
```

Taking determinants proves

```text
det[A;B] det U=det A_0 det B_1.                     (4.2)
```

If `U` is unimodular, `Delta_r(AU)=Delta_r(A)`, so (0.4) follows without a
new finite charge.  The graph block `A_1` may have arbitrary height; it has
zero normalized mixed-determinant cost.  If `U` is a controlled isogeny,
its determinant/denominator belongs to the same once-paid Schur--Smith
section and must be retained in (0.4).

This condition exactly separates the two branches of (1.5).  The cancel
branch is already upper graph triangular, so its large `H_0 I` block drops
out.  The large branch places the clean row in the lower-left block and does
not satisfy (4.1) for that fixed flag.

Paired rank over `Q` always permits a rational block diagonalization by
choosing vectors in `ker A` and `ker B`.  The literal full-origin-kernel
checker constructs such splittings.  This does not prove (4.1) in the form
needed here: its source vectors can have uncontrolled denominators and
height, are not proved Roy-small, and do not give a unimodular completion of
the actual selected integral lattice.  The meaningful sufficient theorem is

```text
RoyIntegralGraphNormalForm:
  construct U on the actual simultaneous Roy-short 2r-frame;
  preserve the selected row labels, evaluation and primitive section;
  make (4.1) hold with a fixed declared flag;
  bound the once-paid Smith/denominator cost of U and the diagonal blocks
    A_0,B_1 by exp(o(N^u));
  transport the Roy metric to the same literal Schur quotient.
```

This theorem would exclude the same-marginals adversary and directly prove
the normalized mixed-determinant bound.  It is not currently available.

## 5. B5 and the growing weighted bridge

The B5 status is stronger than the original unlabelled comparison.  With

```text
sigma_tilde=sigma_5^q-tau_5^prim,
q_tilde=q_*-p_5^prim,                                (5.1)
```

the actual defect satisfies `D_5 sigma_tilde=q_tilde`.  In the new basis the
old shear is the identity label dictionary, the target pair is primitive,
the literal `beta_5` return is unchanged, and

```text
G_wt_tilde=A^T G_wt A,       A=[1 -1;0 1].          (5.2)
```

Hence block-shear covariance extends to the **actual fixed B5 weighted
Gram**, including label ownership.  The exact source denominator is
`197192`, a factor four over the old sigma direction, and is a finite
controlled-isogeny cost rather than a metric determinant loss.

There are three sharp limits to extrapolation.

1. `sigma_tilde` is not integral in the old cap lattice.
2. Among the 364 primitive coordinate/one-shear planes of coefficient height
   one, the exact `B=14` propagated packet has zero primitive joint targets.
   Thus the B5 elementary shear is not an all-`B` selector mechanism.
3. The all-`B` seven-layer bundle has exact local transported Grams and the
   shared-mode colour step is an isometry, but the changing-mode assembly to
   the actual stabilized source is absent.  The available Pluecker state is
   quadratic in raw vector generators, so it cannot be the required linear
   source assembly.

Consequently the covariance identity itself scales to every emitted
flag-preserving based map, and the local seven-layer colour ray already uses
it.  What does not scale is the construction of a single growing labelled
map and Gram to which the identity could be applied.

## 6. Actual, conditional, and open

Actual:

- the correlation factorization (0.2) and graph cancellation (0.4);
- multinode clean Vandermonde structure;
- the rank-three sign-reorientation, Toeplitz/Hankel, and displacement
  failures on a literal packet;
- the fixed B5 rewritten labelled weighted bridge;
- the exact B14 no-go for the bounded elementary one-shear alphabet;
- exact isometric Gram transport on the local shared-mode seven-layer colour
  bundle.

Conditional:

- subcritical closure from `RoyIntegralGraphNormalForm`;
- use of a matrix orthogonal-polynomial/CD theorem after an integral
  same-object moment realization and transition-height bound;
- zero determinant cost of any future growing block shear, provided its flag,
  lattice, labels and Gram are transported together.

Open:

- the actual paired Roy-short frame;
- controlled integral graph normal form or an equivalent canonical-
  correlation determinant bound;
- changing-mode/cap-to-bottom global weighted assembly;
- the growing labelled Roy--T4--T2 based maps and same-object Gram;
- the final subcritical inequality (1.4).

## 7. Reproduction

Run:

```powershell
python computations/check_t4_roy_literal_conditional_schur_structure.py
```

The checker uses the literal rank-three packet and small exact rational
linear algebra.  It verifies the minor sign census and all diagonal
reorientation no-gos, the correlation determinant identity, the
Toeplitz/Hankel and displacement failures, and the graph-triangular
cancellation.  It also checks the existing fixed-B5 and all-B status markers.
