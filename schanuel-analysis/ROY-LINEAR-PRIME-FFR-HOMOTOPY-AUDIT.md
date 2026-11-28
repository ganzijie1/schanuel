# Linear-prime FFR homotopy audit

Date: 2026-11-26

## 1. Verdict

For every primitive linear prime

```text
p=(Q),     Q=beta V-alpha U,     gcd(alpha,beta)=1,          (1.1)
```

the saturated relation resolution has an explicit integral ambient
contraction of norm one.  The rectangular cellular complex emitted in
`ROY-LINEAR-PRIME-SATURATED-ENDPOINT.md` also has an explicit integral
contraction, and the two contractions totalize exactly.

However, the natural lower-left-anchored rectangular truncation is preserved
by both its differential and its contraction.  Its exact truncation
commutator is therefore

```text
epsilon_T=0.                                                (1.2)
```

The four nonzero returned-face projectors from the translation-channel
prototype do not equal (1.2).  They arise from a different ambient complex:
its differential shifts an active index by `+1` and its contraction shifts
it by `-1`.  Already for the `2 x 2` window, that complex has different
chain ranks from the cellular rectangle.  Thus the previously emitted
four-face incidence labels cannot be relabelled as the literal FFR
truncation commutator.

There is a second strict obstruction.  The tangent multiplier lowering on
production zero-cells does not extend to a chain endomorphism of the
ordinary cellular rectangle: on the first horizontal edge its image has
nonzero augmentation, while every cellular boundary has augmentation zero.

Consequently the linear-prime family now has an actual relation/cellular
ambient contraction, but it does not close the production FFR homotopy
field.  A production Spencer/translation complex and its based comparison
to the coefficient endpoint are still required.  No boundary-only estimate
for `a_ND_N`, FREA, or Schanuel follows.

## 2. Relation contraction in unimodular coordinates

Choose `u,v` with `u beta+v alpha=1` and put

```text
X=uU+vV,        Q=beta V-alpha U.                           (2.1)
```

In the based lattice `Z[X,Q]`, multiplication by `Q` is

```text
d_rel(X^i Q^j)=X^i Q^(j+1).                                (2.2)
```

Let `pi_rel` retain the `Q^0` monomials and define

```text
h_rel(X^i Q^j)=X^i Q^(j-1),   j>=1,
h_rel(X^i)=0.                                                (2.3)
```

Then, in every finite total-degree window,

```text
d_rel h_rel+pi_rel=1,       h_rel d_rel=1.                  (2.4)
```

All matrices in (2.2)--(2.4) have entries in `{0,1}`.  The tangent
derivation is `theta=partial_X`; hence

```text
theta d_rel=d_rel theta,       theta h_rel=h_rel theta.     (2.5)
```

This closes the relation-direction contraction without localization and
with no hidden height fee.

## 3. Cellular rectangle contraction

Let `K(H,K)` be the cellular chain complex of the rectangle with vertices
`v_(n,k)`, horizontal edges `e^m_(n,k)`, vertical edges `e^j_(n,k)`, and
squares `z_(n,k)`, using the incidence signs from the preceding report.
Project homology to `v_(0,0)`.  Define

```text
h_0(v_(n,k))
 =sum_(i=0)^(n-1) e^m_(i,0)+sum_(j=0)^(k-1)e^j_(n,j),       (3.1)

h_1(e^m_(n,k))=-sum_(j=0)^(k-1)z_(n,j),
h_1(e^j_(n,k))=0.                                          (3.2)
```

Empty sums are zero.  Direct telescoping gives

```text
d_1 h_0+pi_K=1,
h_0 d_1+d_2 h_1=1,
h_1 d_2=1.                                                 (3.3)
```

Thus this is a based integral contraction.  Its largest column one-norm is
at most `H+K`; this is a boundary-path cost, not a determinant power.

## 4. Exact truncation commutator

Embed `K(H,K)` in `K(H+1,K+1)` by the lower-left subrectangle and let
`I_T,P_T,Q_T=I_TP_T` be the based inclusion, projection, and ambient
projector in each degree.  The cellular boundary never leaves the
subrectangle, and (3.1)--(3.2) use only cells in the same subrectangle.
Therefore

```text
(1-Q_T)d I_T=0,          (1-Q_T)h I_T=0.                    (4.1)
```

The literal FFR returned error is consequently

```text
epsilon_T
 =P_T[d(1-Q_T)h+h(1-Q_T)d]I_T=0                            (4.2)
```

in every chain degree.  Relation totalization does not change this result:
`d_rel,h_rel` preserve all multiplier/jet labels and commute with their
projectors.  Hence the same calculation gives zero after tensoring with
(2.2).

The boundary incidence cells in `K(H,K)` are nonzero.  For `H,K>=1`, their
four edge sets have respective cardinalities

```text
K, K, H, H.                                                 (4.3)
```

Thus the nonzero boundary incidence projector is not (4.2).  Zero of course
admits a vacuous map through any module, but that does not identify these
cells as the returned errors required by FFR-3 and does not attach them to
the production endpoint.

## 5. Comparison with the genuine four-return shift complex

There is a genuine ambient contraction producing four nonzero returned
faces.  Use two channel copies.  In the multiplier channel set

```text
d e^m_(n,k)=f^m_(n+1,k),       h f^m_(n,k)=e^m_(n-1,k),     (5.1)
```

and use the analogous shift in `k` for the jet channel.  Add one primitive
constant class.  Truncating both channel labels to the rectangle gives

```text
epsilon_0 = projector onto lower multiplier and lower jet cells,
epsilon_1 = projector onto upper multiplier and upper jet cells.           (5.2)
```

Every nonzero Smith factor of (5.2) is one.  This is the ambient mechanism
used by `crc_four_face_finite_window_prototype.py`.

It is not the cellular complex from Section 3.  At `H=K=1`, the ranks are

```text
cellular rectangle:        K_2 -> K_1 -> K_0 = 1 -> 4 -> 4,
shift window:                       C_1 -> C_0 = 8 -> 9,
completed shift complex:    4 -> 12 -> 9.                    (5.3)
```

No based relabelling can identify complexes with these ranks.  An explicit
comparison map, rather than a name match between their four faces, is
required.

## 6. Tangent-lowering obstruction on cellular edges

Ignore the derivative collar term momentarily and write the multiplier part
of tangent lowering on vertices as

```text
L_0 v_(n,k)=n v_(n-1,k).                                  (6.1)
```

For the first horizontal edge,

```text
L_0 d_1(e^m_(0,k))=L_0(v_(1,k)-v_(0,k))=v_(0,k).           (6.2)
```

The right side has augmentation one.  Every vector in `im d_1` has
augmentation zero.  Hence no integer or rational edge map `L_1` can satisfy

```text
d_1 L_1=L_0 d_1.                                           (6.3)
```

The derivative-collar term `(m beta+alpha)a->a+1` sends an edge boundary to
another edge boundary and therefore has augmentation zero in its new
`a`-layer; it cannot cancel (6.2).  This is a strict obstruction, not a
missing choice of signs.

The correct production complex must include the Spencer correction which
accounts for the commutator of differentiation with multiplier
multiplication.  The tangent lowering matrix on production columns alone
does not determine that correction on face cells.

## 7. Total contraction and FFR ledger

The contractions (2.3) and (3.1)--(3.2) totalize with the standard Koszul
sign.  The checker constructs the full length-three tensor complex and
verifies all consecutive products and all four contraction identities.
Therefore the following narrow statements are proved:

```text
FFR-1 for relation x cellular auxiliary complex          PROVED
FFR-2 for lower-left cellular subrectangles               PROVED
literal truncation commutator of that complex             ZERO
nonzero four-return shift contraction                     PROVED separately
identification of shift complex with production complex   FALSE by ranks
tangent lowering as cellular chain map                    FALSE
```

FFR-3--FFR-7 for the actual production endpoint remain open.  In
particular, the zero commutator cannot justify deleting the growing-rank
Smith/Gram bulk of `Phi_(alpha,beta,P)`: that endpoint has not been shown to
be a based retract of the auxiliary cellular totalization.  Therefore no
claim that `a_ND_N` has only boundary-scale cost is available.

Adjoining the split shift completion as an external tensor factor does not
repair this.  Its unit contraction gives an integral deformation retraction
back to the original production complex.  Elementary cancellation removes
only unit Smith pairs and preserves the original homology and torsion
invariants.  Thus a product four-face stabilization preserves any growing
return/localization defect already present in `Phi`; it cannot turn that
defect into a boundary-size term.  A successful repair must be a typed
non-product Spencer incidence tied to the actual multiplication/jet arrows.

## 8. Status

```text
PRIMITIVE-LINEAR RELATION CONTRACTION             EMITTED
CELLULAR RECTANGLE CONTRACTION                    EMITTED
RELATION x CELLULAR TOTAL CONTRACTION             VERIFIED
CELLULAR TRUNCATION COMMUTATOR                    COMPUTED: ZERO
GENUINE FOUR-RETURN SHIFT COMMUTATOR              VERIFIED
VERBATIM CELLULAR/SHIFT IDENTIFICATION            REFUTED
TANGENT LOWERING CELLULAR CHAIN EXTENSION         REFUTED
ACTUAL PRODUCTION FFR HOMOTOPY                    OPEN
BOUNDARY-ONLY a_N D_N COST                        NOT PROVED
FREA                                             OPEN
SCHANUEL                                         NOT CLAIMED
```

## 9. Checker

Run

```text
python computations/check_roy_linear_prime_ffr_homotopy.py
```

The checker verifies (2.4)--(2.5), (3.3), the total contraction, the zero
commutator in (4.2), the four nonzero shift faces, the rank mismatch (5.3),
and the augmentation obstruction (6.2)--(6.3), all over exact integers.
