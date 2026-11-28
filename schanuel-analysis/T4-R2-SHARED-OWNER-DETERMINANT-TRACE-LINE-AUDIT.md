# T4-R2 shared-owner determinant and trace-line audit

Date: 2026-11-27

## 1. Verdict

A high-rank determinant line is the only audited mechanism that could, in
principle, avoid charging one independent arithmetic owner per Roy row.  It
does not fail merely because its rank grows.  If a rank

\[
 r_N=N^{37/15+o(1)}                                \tag{1.1}
\]

same-object determinant existed, with every selected entry Roy-small by
`exp(-V_N)` and coefficient height `H_N`, then at the active exponents

\[
 r_NV_N=N^{54/15+o(1)},\qquad
 r_NH_N=N^{52/15+o(1)}.                            \tag{1.2}
\]

The formal determinant margin is therefore `2/15`.  This route must not be
discarded by a false claim that determinant homogeneity alone is
supercritical.

No current construction, however, supplies the required same-object line.
The available alternatives reproduce the earlier dichotomy:

1. the descended arithmetic B3 packet has row-rank exponent `16/15`, below
   the exceptional codimension `36/15`, so taking exterior powers cannot
   force a nonzero short determinant;
2. the large analytic Roy packet has enough rows and a halo, but its
   determinant is a generally transcendental complex number, not the local
   realization of a proved nonzero rational/integer determinant line;
3. interpolation identifies it with an integral coefficient exterior only
   through a normalization whose logarithmic size is the full determinant
   gain `r_NV_N`;
4. relative trace/norm over a fixed Noether extension can consolidate a
   fixed number of conjugates, but still lands in `Q(T_1,...,T_d)` and does
   not solve the distinguished-embedding scalarization;
5. a growing trace degree large enough to repair the B3 rank loses the halo
   to the uncontrolled conjugates under the standard height bound.

```text
FULL_TANGENTIAL_PACKET_RANK_EXPONENT                  37/15
SHORT_FIBRE_CODIMENSION_EXPONENT                     36/15
FORMAL_DETERMINANT_HALO_EXPONENT                     54/15
FORMAL_DETERMINANT_COEFFICIENT_HEIGHT_EXPONENT       52/15
FORMAL_SHARED_OWNER_MARGIN_EXPONENT                   2/15
DETERMINANT_HOMOGENEITY_ALONE_IS_A_NOGO              FALSE
DESCENDED_ARITHMETIC_B3_RANK_EXPONENT                16/15
EXTERIOR_POWER_INCREASES_LINEAR_MAP_RANK              FALSE
ANALYTIC_ROY_DETERMINANT_IS_ARITHMETIC_OWNER          FALSE_IN_GENERAL
INTERPOLATION_NORMALIZATION_COST_EXPONENT            AT_LEAST_54/15
FIXED_RELATIVE_NORM_TARGET                            Q(T_1,...,T_d)
GROWING_TRACE_STANDARD_CONJUGATE_BOUND_PRESERVES_HALO FALSE
SHARED_OWNER_DETERMINANT_FRAME_CONSTRUCTED            FALSE
SCHANUEL_PROVED                                       FALSE
```

Thus the shared-owner idea survives only as a precise new theorem, not as an
output of the existing determinant, trace or product-formula machinery.  In
all standard implementations it returns to the same rank/embedding
mismatch.

## 2. Exact homogeneity ledger

Let `Y=(y_ij)` be an `r` by `r` selected analytic matrix.  If every entry
satisfies

\[
 |y_{ij}|\le \exp(-V),                              \tag{2.1}
\]

Hadamard gives

\[
 |\det Y|\le r^{r/2}\exp(-rV).                     \tag{2.2}
\]

Equivalently,

\[
 -\log|\det Y|\ge rV-{r\over2}\log r.             \tag{2.3}
\]

The determinant is homogeneous of degree one in each column and total
degree `r`.  If the corresponding arithmetic columns have logarithmic
height at most `H`, the elementary determinant bound has size

\[
 h(\det X)\le rH+O(r\log r).                        \tag{2.4}
\]

At `(rho,u,d)=(37/15,17/15,15/15)`, the dominant exponents in (2.3) and
(2.4) are respectively

\[
 \rho+u={54\over15},\qquad
 \rho+d={52\over15}.                               \tag{2.5}
\]

The factorial/Hadamard correction `r log r` has exponent `37/15` and is
lower order.  Therefore a literal nonzero integer determinant whose chosen
complex realization is `det Y` would yield a contradiction with room to
spare.  The audit issue is existence of that literal common determinant,
not its final product-formula budget.

This distinction is essential.  The product formula does not obstruct a
successful determinant method; it turns a genuinely proved small algebraic
determinant with controlled other-place height into the desired
contradiction.  It obstructs declaring a transcendental analytic determinant
to have the height of a different integral coefficient determinant.

## 3. The normalization conservation lemma

Suppose an integral exterior coordinate `I` and an analytic determinant
`Delta` are related by a one-dimensional comparison

\[
 \Delta=cI,
 \qquad I\in\mathbf Z\setminus\{0\}.               \tag{3.1}
\]

If (2.2) holds, then `|I|>=1` gives

\[
 -\log|c|\ge rV-{r\over2}\log r.                   \tag{3.2}
\]

Hence the inverse comparison on the determinant line has logarithmic norm
at least the full determinant gain.  If `c` is algebraic, the product formula
places the compensating amount at its other places and denominators.  If
`c` is transcendental, (3.1) is not an arithmetic line identification and
provides no integer owner.

This is exactly what happens in square interpolation.  For an integral
coefficient matrix `X` and analytic sampling matrix `A`,

\[
 Y=AX,qquad \det Y=(\det A)(\det X).                \tag{3.3}
\]

When `det X` is the proposed integer owner, `det A` is the factor `c` in
(3.1).  Roy-smallness of `Y` forces `det A` to carry the full smallness.  The
map back to the coefficient determinant multiplies by `(det A)^(-1)` and
pays (3.2).

For a rectangular sampling matrix, Cauchy--Binet gives a sum

\[
 \det(AX)=\sum_I \det(A_I)\det(X_I).                \tag{3.4}

There is then not even one coefficient Pluecker coordinate serving as the
owner unless an additional based exterior relation kills all other terms.
Adaptive selection of a nonzero analytic minor proves complex nonvanishing,
not such a relation.

## 4. Product formula on the proposed common line

Assume, beyond the current results, that `Delta` is a nonzero algebraic
element and that the chosen place `v_0` realizes the Roy determinant.  The
product formula gives

\[
 -n_{v_0}\log|\Delta|_{v_0}
 \le \sum_{v\ne v_0}n_v\log^+|\Delta|_v
     +\text{denominator cost}.                      \tag{4.1}
\]

Using (2.3), a contradiction follows if the right side is independently
bounded by `rH+o(rV)`.  Conversely, if the only proof of algebraicity uses
the normalization `c` in (3.1), (3.2) contributes `rV-o(rV)` to that same
right side and erases the margin.

Thus the exact budget has three weights:

| term | determinant-line weight |
|---|---:|
| selected Roy halo | `rV` |
| ordinary coefficient/denominator height | `rH+O(r log r)` |
| interpolation or comparison normalization | at least `rV-O(r log r)` |

The first two weights would be favorable.  The third appears because the
known analytic and integral exteriors are different objects.  A valid
shared-owner theorem must remove the third term by constructing the common
line before evaluating, not by identifying two lines after seeing their
values.

Primitive content cancellation and adjacent determinant-line ratios do not
automatically solve this.  A common homogeneous factor of weight `q`
removed from numerator and denominator removes weight `q` at every place.
It reduces the selected halo weight and the other-place algebraic weight by
the same character.  A positive gain requires a genuine relation-conditioned
metric or torsion defect, not formal determinant multiplicativity alone.

## 5. Relative trace and norm lines

Let

\[
 F/E,\qquad E=\mathbf Q(T_1,\ldots,T_d),             \tag{5.1}
\]

be the fixed finite extension supplied by a favorable Noether chart.  For
each `E`-embedding `tau:F->Ebar`, let `Y^(tau)` be the conjugate analytic
matrix.  The relative norm of its determinant is

\[
 \operatorname N_{F/E}(\det Y)
   =\prod_\tau\det Y^{(\tau)}.                      \tag{5.2}
\]

Only one factor is controlled by the distinguished Roy halo.  If the other
`e-1` factors have entry height at most `H`, then

\[
 \log|\operatorname N_{F/E}(\det Y)|
 \le-rV+(e-1)rH+O(er\log r).                        \tag{5.3}
\]

For fixed `e=O_p(1)` and `H=o(V)`, this can preserve most of the halo.  This
is a genuine positive use of a shared norm: fixed algebraic conjugates can
be paid once on one determinant line.  But (5.2) lies in `E`, not `Q`, so
the distinguished `T->tau_0` embedding remains non-arithmetic.

If instead the extension degree grows enough to amplify the descended B3
rank past the `36/15` threshold, its degree exponent must exceed `20/15`.
Under the standard conjugate estimate with `H=N^{15/15+o(1)}`, the adverse
term in (5.3) has exponent at least

\[
 {20\over15}+{15\over15}={35\over15}>{17\over15}.  \tag{5.4}
\]

It overwhelms the single distinguished halo before any final product
formula is applied.  Avoiding (5.4) requires uniform smallness or exact
cancellation at almost all conjugates, another theorem absent from the
current Kummer/height toolchain.

A trace line has the same issue in additive form.  Relative traces mix the
small distinguished value with uncontrolled conjugate values; determinants
of trace pairings are discriminant-weighted norms, not selected-embedding
determinants.  Trace pairing can ensure nondegeneracy over `E`, but cannot
turn one small embedding into a small `Q`-valued determinant.

## 6. Exterior rank does not create scalar rank

Let `E_N:V_N->W_N` be the predeclared row packet and let `S_N` be the span of
Roy-short lattice points with codimension at most `C_N`.  The exact bound is

\[
 \dim E_N(S_N)\ge\operatorname{rank}E_N-C_N.         \tag{6.1}
\]

If the right side is `q>0`, one can select `q` actual short generators with
independent images and obtain a nonzero adaptive exterior.  A determinant
line is therefore compatible with packet escape once the underlying packet
already has rank greater than `C_N`.

It cannot create that inequality.  For the descended B3 arithmetic packet,

\[
 \operatorname{rank}E_N=N^{16/15+o(1)}
   <N^{36/15+o(1)}=C_N.                              \tag{6.2}

Every exterior power still factors through the same image.  Dimension data
allow the entire certified short space to lie in its kernel, so no nonzero
short determinant is forced.

The formal tangential coefficient quotient has rank exponent `37/15` and
would pass (6.1), but its coordinate rows have no Roy halo.  The analytic
high multijet packet has many halo rows, but it does not descend through the
triple ideal and is not `Q`-valued.  Taking determinants after either choice
does not exchange these properties.

This is the precise return to the rank/embedding mismatch:

```text
arithmetic descended packet: correct owner, insufficient rank;
analytic Roy packet:         sufficient rank/halo, wrong arithmetic owner;
formal coefficient packet:   sufficient rank/owner, no halo.
```

## 7. Exact surviving target

The weaker replacement for `ArithmeticTangentialRoyFrame` is:

```text
SharedOwnerDeterminantFrame(N,p):
  provides a predeclared row packet E_N of rank R_N>C_N;
  provides one saturated arithmetic determinant line L_N before evaluation;
  identifies the selected Roy exterior with the v_0-realization of L_N;
  retains a labelled nonzero endpoint after adaptive minor selection;
  bounds every other-place metric, denominator, discriminant and content by
      r_N H_N + o(r_N V_N);
  introduces no interpolation/normalization term of size r_N V_N;
  proves that at least r_N<=R_N-C_N actual short generators have nonzero
      exterior image.
```

At `r_N=N^(37/15+o(1))`, the final numerical budget is favorable in
principle.  None of the standard constructions audited here supplies the
second and third clauses.  The most concrete remaining research target is
a relation-conditioned adjacent determinant-line or mapping-cone class whose
primitive arithmetic coordinate and selected Roy metric are defined
simultaneously.  Calling two separately constructed exteriors the same line
after interpolation does not meet the interface.

## 8. Status

```text
DETERMINANT_AMPLIFICATION_HAS_FORMAL_EXPONENT_MARGIN   TRUE_2/15
SINGLE_OWNER_CAN_IN_PRINCIPLE_REPLACE_PER_ROW_OWNERS   TRUE_CONDITIONALLY
STANDARD_INTERPOLATION_SUPPLIES_THE_OWNER              FALSE
FIXED_RELATIVE_NORM_CAN_SHARE_FIXED_CONJUGATE_COST     TRUE
FIXED_RELATIVE_NORM_REACHES_Q                          FALSE
GROWING_TRACE_DEGREE_REPAIRS_RANK_WITH_HALO            FALSE_BY_STANDARD_BOUND
EXTERIOR_POWER_REPAIRS_LOW_LINEAR_RANK                 FALSE
RANK_EMBEDDING_MISMATCH_REMOVED                        FALSE
SHARED_OWNER_DETERMINANT_FRAME                         OPEN
SCHANUEL_PROVED                                        FALSE
```

## 9. Reproducibility

Run

```text
python computations/check_t4_r2_shared_owner_determinant_trace_line.py
```

The checker verifies determinant homogeneity, normalization conservation,
Cauchy--Binet mixing, the sharp rank/codimension example and all active
exponent weights.

