# Applicability of FFR-1--FFR-7 to the actual T4 construction

Date: 2026-11-25

## 1. Verdict

The actual T4 documents close the signed four-face support and the primitive
finite-place endpoint.  The evaluated-descent theorem closes formal
evaluation on the saturated target, relation boundaries, and transferred
projector.  The known quantitative terms are subcritical; the undisplayed
endpoint change of basis remains open.
The metrized CommonRoyCertificate remains open.

The strict FFR-1 hypothesis of an integral ambient `h_infty` is not proved
and is not used by the master finite-place theorem.  Instead, the actual
construction satisfies FFR-1alt: localized homological perturbation proves
that no unlisted support survives, while forward closure in the original
integral bases produces two endpoint complexes with the same based quotient
`N`.  This is sufficient for integral Smith cancellation without importing
localized denominators.

```text
signed four-face identity/support          proved after one localization;
integral forward-closed endpoint           proved in original bases;
common bulk and one finite Smith charge    proved;
constant excluded from face error          proved internally to T4;
formal evaluation descent on saturated target       proved;
quantitative final-column Roy bound                  open;
T2--T4 same-lattice Gram identification    open.
```

The finite four-face prototype remains only an interface test and is not a
supplier for any row marked proved below.

## 2. Applicability matrix

| FFR item | Actual supplier | Evidence | Status | Exact boundary |
|---|---|---|---|---|
| FFR-1 integral ambient contraction | `T4-LOWER-ORDER-SPENCER-LIFT.md` (7)--(11) | `h_infty` exists only over `O'` after inverting `g_a b! D_p D_fixed` | not satisfied literally | no integral contraction in the original based lattice is proved |
| FFR-1alt support-to-integral replacement | lower-order lift (11), (15)--(17); master audit (2a)--(2c) | localized contraction locates support; original-basis forward closure gives common quotient `N` and determinant-line cancellation | proved | supplies finite support/cancellation, not an archimedean metric comparison |
| FFR-2 primitive rectangle | lower-order lift (12)--(16) | cells `B^(n,k)`, coordinate rectangle, `Q_T=I_TP_T`, `P_TI_T=1`; constant and relation homology lie in `pi_infty` | proved for the based cell window | identification of its constant coordinate with T2 remains outside this supplier |
| FFR-3 signed four-face locality | lower-order lift (15)--(18) | exact commutator factors through four named faces; Spencer telescoping cancels internal edges twice with opposite sign | proved after localization; integral support recovered by FFR-1alt | the documents do not prove unit Smith factors for the face complex, nor do FFR require them |
| FFR-4 constant compatibility | lower-order lift after (17); master audit (2a) | constant grade lies in `pi_infty`, is not a new face error, and the constant row is included in the integral endpoint | proved internally to T4 | primitive-coordinate comparison with T2 is open |
| FFR-4 evaluation augmentation | `T4-EVALUATED-ENDPOINT-DESCENT.md` | evaluation factors through `S_Q/p_Q`, kills relation boundaries, descends through `ker Phi_T`, and satisfies `epsilon pi_T=epsilon`; raw-column cost `B_raw=o(N^u)` is proved | partial | the endpoint change `U_N` is not constructed, so `H_change=o(N^u)` and final `B_eval=o(N^u)` remain open |
| FFR-5 relation-resolution totalization | lower-order lift (9)--(11), (12)--(18); Rees defect (6)--(15); master audit (2a)--(2b); evaluated descent (2.3), (3.3) | recursive lift gives `d^2=0`; forward closure includes all differential supports; the quotient is the same integral `N`; relation augmentation kills boundaries and preserves the transferred projector | proved for finite-place support and formal relation evaluation | the subcritical endpoint basis change `U_N` remains open |
| FFR-6 one endpoint and one Smith charge | master theorem (2), proof ledger, and (2a)--(2c) | one `A=[B;c]`, one endpoint exponent `g_a b! D_fixed D_p^L_p`, and common `Cone(id_N)` cancellation | proved for the fixed-relation finite-place theorem | exponent bound is not an order bound and not an archimedean estimate |
| FFR-7 intrinsic quotient formula | master audit, rank-one Schur reduction | `covol(Q)=Delta(A)/Delta(B)*sqrt(e^T(AA^T)^(-1)e)` for the T4 endpoint matrix | proved as an identity | does not show that T2 uses this `A`, lattice, constant coordinate, or metric |
| FFR-7 actual same-object metric | master audit final paragraph | explicitly says chain maps, constant coordinate, saturated lattice comparison, relation cells, and pullback Gram bounds remain open | open | requires the metrized endpoint lemma in Section 4.2 |

## 3. Items closed directly from existing formulas

### 3.1 Signs and four faces

Equations (15)--(16) of the lower-order lift are exactly

```text
d_T h_T+h_T d_T
 =1-P_T pi_infty I_T
  -P_T[d(1-Q_T)h_infty+h_infty(1-Q_T)d]I_T.          (3.1)
```

Equation (17) lists the four faces.  Equation (18), summed cellwise, states
that every internal edge occurs twice with opposite sign.  This proves the
signed support identity; no finite prototype is needed for the inference.

The statement is over the localized ring used to construct `h_infty`.
Integrality comes from a different supplier: the master audit defines
`E_A,E_B` in the original bases by forward closure of the four faces and all
their differentials.  The induced quotient is the same based complex `N`.
Thus signs/support and integral cancellation compose without claiming that
`h_infty` itself is integral.

### 3.2 Constant class

The lower-order lift explicitly places the constant certificate grade in
`pi_infty` and excludes it from the returned error.  The master endpoint
then includes the constant row before taking forward closure.  This proves
that truncation does not create a second constant class or charge the
constant as a face.

What it does not prove is that this based constant coordinate is carried to
the T2 target coordinate by a controlled chain map.  That is FFR-7, not an
internal constant-class defect.

### 3.3 Relation totalization and Smith once

The recursive lift in (9) gives a genuine differential `d^2=0` through the
fixed free resolution.  The Rees-defect theorem bounds the endpoint width by
`ell(a-1)+beta_p+1`; the master audit retains its forward differential halo
and proves (2b)--(2c).  Hence the common bulk is charged zero times and the
surviving endpoint is charged once through

```text
D_T4=g_a b! D_fixed D_p^L_p.                         (3.2)
```

The four faces have no separately proved unit Smith theorem in the actual
complex.  None is needed: their content is already included in the single
endpoint comparison (3.2).  Multiplying a separate face determinant would
double charge them.

## 4. Minimal remaining lemmas

### 4.1 Evaluated endpoint descent lemma (formal part closed)

For the actual original-basis endpoint `E_A,E_B`, construct a map

```text
epsilon_z:R_T^sat -> C                              (4.1)
```

such that:

1. `epsilon_z(1)=1`;
2. `epsilon_z` kills the relation differential and every forward-closed
   returned-face boundary;
3. `epsilon_z Phi_T` annihilates `ker(Phi_T)` and descends to `Q_T`;
4. each nonconstant column value is exactly a multiplier-weighted Roy jet in
   the allowed node/jet box, or has one separately charged endpoint bound.

`T4-EVALUATED-ENDPOINT-DESCENT.md` proves factorization through the saturated
target, annihilation of relation boundaries, descent through `ker Phi_T`,
the raw-column formula, and Roy-box support.  The key correction is that
boundaries and retained face columns are different objects.

The same note does **not** claim the quantitative final-column statement.
The transferred-projector identity follows from the chain-map augmentation
and the forward-closed support.  The quantitative ledger proves every
explicit term subcritical and reduces the residual obligation to one map:
construct the augmented endpoint change `U_N` and prove
`log ||U_N^(+-1)||=o(N^u)`.  The finite exponent `D_p^L_p` cannot substitute
for this archimedean estimate.

### 4.2 Metrized endpoint identification lemma

Construct based chain maps between the actual T4 endpoint pair and the T2
structured pair which:

1. identify the primitive constant row;
2. identify the saturated rank-one quotient `Q_T`;
3. carry all relation and four-face cells, not only the relation-free pure
   fold;
4. preserve every finite Smith factor already present in (3.2);
5. have pullback Gram distortion `exp(o(N^u))` in the metric used by T2.

This single lemma is the missing FFR-7 supplier.  Integral unimodularity alone
does not imply item 5.

Section 4.1 supplies the formal evaluation map but leaves its quantitative
column ledger open.  Section 4.2 is still needed to make it the same
metrized `CommonRoyCertificate` used by T2.  Gate I therefore remains open.

## 5. Strict evidence boundary

This audit makes no inference from
`computations/crc_four_face_finite_window_prototype.py` to the actual Roy
complex.  The prototype checks that the FFR data type is coherent.  The
proved rows in Section 2 are supported only by equations in the three actual
T4 documents.  In particular:

1. localized `h_infty` is not relabeled integral;
2. face support is not relabeled unit Smith content;
3. the internal T4 constant row is not relabeled the T2 constant coordinate;
4. the abstract Schur identity is not relabeled a same-metric theorem;
5. evaluated descent is supplied by the quotient and chain-augmentation
   argument, not inferred from the prototype's augmentation.

## 6. Machine-readable status check

`computations/ffr_t4_applicability_check.py` verifies that the cited formula
anchors remain present, that the evaluated-descent anchors are recorded, and
that the metrized endpoint lemma remains open.  It checks documentation
provenance only; it does not prove the formulas or upgrade any status.
