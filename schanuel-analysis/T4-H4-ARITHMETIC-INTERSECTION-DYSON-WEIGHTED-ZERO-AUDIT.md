# Arithmetic-intersection, Chow/Fitting, Dyson-index, and weighted-zero audit

Date: 2026-11-28

## 0. Question and verdict

This note asks whether a strict existing theorem can charge the contact of a
cross-object scalar Wronskian by transverse codimension or rank defect rather
than by its full Hilbert volume.

The answer has one limited positive part and one decisive negative part.

* Arithmetic intersection theory charges the intersection with an *algebraic*
  test cycle by mixed intersection degrees.  On `P1 x P1`, a divisor of
  bidegree `(A,B)` and a curve of bidegree `(u,v)` have intersection number
  `A v+B u`.  This can be much smaller than `AB` when the test curve is fixed.
* The exponential trajectory is not such an algebraic test curve.  Replacing
  it by a curve that follows its `M`-jet transfers the missing complexity into
  `(u,v)`.  Every defining polynomial of that curve satisfies
  `(u+1)(v+1)>=M+1`.  In the declared `t`-window, even the optimistic balanced
  mixed-intersection cost is order `t^5`, not `o(t^4)`.
* Chow heights and Chow weights retain cycle degree and multiplicity.  Their
  Bezout formulae do not replace degree by the codimension of the support.
* Fitting support detects where a map loses rank, but its Krull codimension is
  not a bound for determinant height.  Moreover, the Taylor map in the
  declared window is surjective and has a large kernel; it does not undergo a
  rank drop at all.
* Dyson--Roth index estimates use a full multi-index ideal (all partial
  derivatives in a weighted simplex).  Our hypothesis supplies only the
  derivatives in the single direction `delta=d/dX+Y d/dY`.  Directional
  contact `t^4` is possible although full two-variable multiplicity is at most
  `2t^3`.
* Weighted zero estimates put transverse codimension in the binomial
  multiplicity factor, but the other side remains a mixed Hilbert--Samuel
  form.  The zero-dimensional obstruction is allowed and restores the full
  section volume.

Thus none of the audited theorems supplies a strict `D_eff=o(M)` estimate for
the scalarized Wronskian.  This is a theorem-applicability result, not a claim
that every future exterior or arithmetic method is impossible.

```text
ALGEBRAIC_TEST_CYCLE_MIXED_CHARGE:          YES
EXPONENTIAL_TRAJECTORY_IS_SUCH_A_CYCLE:     NO
CHOW_WEIGHT_REPLACES_DEGREE_BY_DEFECT:      NO
FITTING_CODIMENSION_CONTROLS_HEIGHT:        NO
DYSON_INDEX_FOLLOWS_FROM_DELTA_CONTACT:     NO
WEIGHTED_ZERO_ESTIMATE_GIVES_o_M:           NO
```

## 1. Literal object and parameter window

Let

\[
 G={\bf G}_a\times {\bf G}_m,\qquad
 \Phi(z)=(z,e^z),\qquad
 \delta=\partial_X+Y\partial_Y.
\]

For the scalarized Wronskian write

\[
 W(z)=R(z,e^z),\qquad \deg_XR\le A,\quad\deg_YR\le B,
 \qquad M=\operatorname {ord}_0W.
\]

The exact confluent-Vandermonde bound from the preceding audit is

\[
             (A_{\rm eff}+1)(B_{\rm eff}+1)\ge M+1.       \tag{1.1}
\]

The explicit declared window is

\[
 L=t,\quad A_j=B_j=t^2,\quad N_j=t^3,
\]

and hence

\[
 A=B=t^3,qquad
 M\ge t^4-\frac{t(t-1)}2=t^{4+o(1)},qquad
 h^0(O(A,B))=(t^3+1)^2=t^{6+o(1)}.              \tag{1.2}
\]

## 2. Arithmetic intersection heights: a real transverse saving, but on the
## wrong object

The arithmetic Bezout theorem of Bost--Gillet--Soule and its canonical mixed
multiprojective form bound the height of a proper intersection by degree times
height plus height times degree.  In the multiprojective formulation,
Corollary 2.61 of D'Andrea--Krick--Sombra states schematically

\[
 \widehat h_{\boldsymbol b}(V\cap\operatorname {div}(f))
 \le \sum_i\deg_i(f)\widehat h_{\boldsymbol b+e_i}(V)
       +\log\|f\|_{\rm sup}\deg_{\boldsymbol b}(V).       \tag{2.1}
\]

Thus the theorem genuinely sees mixed intersection numbers, not merely an
ordinary total-degree square.

For divisor classes on `P1 x P1`, put

\[
 [R=0]=A H_X+B H_Y,\qquad [C]=uH_X+vH_Y.
\]

Since `H_X^2=H_Y^2=0` and `H_XH_Y=1`,

\[
                         [R=0]\cdot[C]=Av+Bu.             \tag{2.2}
\]

This is a genuine transverse charge.  If `C` were a fixed algebraic curve,
it could be `O(A+B)` rather than `O(AB)`.

But no algebraic curve `C` is the graph of `e^z`.  If a defining polynomial
`S` of bidegree `(u,v)` follows the exponential graph to order at least `M`,
then

\[
 \operatorname {ord}_0S(z,e^z)\ge M
       \quad\Longrightarrow\quad (u+1)(v+1)\ge M+1.      \tag{2.3}
\]

This is just (1.1) applied to `S`.  Combining (2.2)--(2.3), in the balanced
declared window `A=B=t^3`, gives the optimistic lower bound

\[
 Av+Bu=t^3(u+v)
 \ge 2t^3(\sqrt{M+1}-1)=t^{5+o(1)}.                     \tag{2.4}
\]

This bound is optimistic: it assumes an algebraic approximating curve exists
with optimally balanced bidegrees.  The obvious Taylor graph has bidegree
roughly `(M,1)` and costs order `t^7`.  Therefore arithmetic intersection can
save against `t^6`, but it still does not produce `o(M)=o(t^4)`.

There is a second structural issue.  Arithmetic Bezout is an upper bound for
the global height of an already algebraic intersection cycle.  A lower bound
for one nonzero derivative still needs a product formula or Liouville input.
The theorem does not turn complex directional contact with a transcendental
curve into an algebraic intersection cycle for free.

## 3. Chow height and Chow weight

Chow coordinates encode an algebraic cycle with multiplicities.  Consequently
both degree and height are additive in cycle multiplicity.  The elementary
example

\[
                         R_M(X,Y)=X^M                         \tag{3.1}
\]

has coefficient height zero and support of codimension one, but
`ord_0 R_M(z,e^z)=M`.  Its divisor is `M[X=0]`; the missing quantity is exactly
cycle multiplicity/degree.  Any proposed bound depending only on reduced
support codimension and coefficient height is false on (3.1).

Philippon--Sombra's Theorem 4.1 makes the same point precisely for Chow
weights.  For a projective variety `X`, a divisor `H`, and a one-parameter
weight `tau`, it expresses

\[
 e_\tau(X\cdot H)=e_\tau(X)\deg H+e_\tau(H)\deg X
  -(\sum\tau_i)\deg H\deg X-\text{excess term}.          \tag{3.2}
\]

The excess term is a sum of intersection multiplicities on components of the
initial degeneration.  It vanishes exactly in the proper-initial-intersection
case.  Therefore Chow weights can expose special support faces and common
initial components, but they do not uniformly replace degree by a transverse
codimension.  Any saving from the last term presupposes precisely the special
algebraic incidence that a zero estimate must treat as an exceptional locus.

For the Wronskian rectangle, a generic weight changes which face is initial,
not the fact that the cycle and its multiplicities carry the bidegrees.  If a
weight collapses the initial form to a proper face, the discarded terms still
enter the degeneration/intersection correction; there is no published
inequality making this correction uniformly favorable.

## 4. Fitting support and determinant height are different invariants

For a presentation matrix `T` over a ring, `Fitt_0(coker T)` is generated by
maximal minors.  It is excellent for locating rank-drop support.  It does not
bound the arithmetic size of those minors by the codimension of that support.

The diagonal family

\[
                         T_r=\operatorname {diag}(2,\ldots,2)              \tag{4.1}
\]

has

\[
 \operatorname {Fitt}_0(\operatorname {coker}T_r)=(2^r).
\]

Its support is the single vertical prime `(2)`, of codimension one in
`Spec Z`, while the logarithmic determinant height is `r log 2`.  Hence no
strict theorem of the form

\[
            h(\operatorname {Fitt})=O(\operatorname {codim\ support})      \tag{4.2}
\]

can hold.  Fitting ideals remember multiplicity through powers even when the
reduced support does not.

There is also an applicability failure in the declared window.  Let

\[
 E_M:H^0(O(A,B))\longrightarrow J^{M-1}_0(\Phi)
\]

be the Taylor evaluation map.  Its matrix has `M` rows and
`Q=(A+1)(B+1)` columns.  The confluent-Vandermonde calculation gives full row
rank whenever `M<=Q`.  In (1.2), `Q\asymp t^6` and `M\asymp t^4`, so `E_M` is
surjective with a kernel of dimension `t^6-t^4+o(t^4)`.  Auxiliary sections
exist because the kernel is large, not because the map drops rank.  A Fitting
ideal of the cokernel is therefore the unit ideal on the generic coefficient
space and supplies no defect divisor to exploit.

After cancellations reduce to a square or near-square faithful system,
maximal minors have size at least order `M` by (1.1).  Hadamard or determinant
line bounds then sum at least `M` entry contributions; codimension does not
remove that rank factor.

## 5. Dyson--Roth weighted index is not directional contact

For local parameters `(x,y)` and positive bidegrees `(A,B)`, the Roth index is

\[
 \operatorname {ind}_{A,B}(R;P)
   =\min_{c_{ij}\ne0}\left(\frac{i}{A}+\frac{j}{B}\right),
 \quad R=\sum c_{ij}x^iy^j.                            \tag{5.1}
\]

Index at least `tau` means that *every* coefficient in the weighted simplex
`i/A+j/B<tau` vanishes.  The number of conditions is asymptotic to

\[
                         AB\,\operatorname {Vol}(\Delta_2(\tau)).          \tag{5.2}
\]

Nakamaye's Theorem 0.4 and Corollary 0.5, extending Esnault--Viehweg and
Vojta, bound the sum of these normalized volumes, with perturbation factors
depending on ratios of the directional degrees.  The normalization does not
erase (5.2); it divides the full count by the total section volume.

Our contact condition is only

\[
                         \delta^hR(0,1)=0\quad(0\le h<M).                  \tag{5.3}
\]

It gives one linear equation per `h`.  It does not imply the vanishing of all
`partial_X^i partial_Y^j R(0,1)` in a simplex.  Indeed a bidegree `(A,B)`
polynomial has ordinary two-variable multiplicity at most `A+B`, unless it is
zero, whereas cancellation along `Phi` can have order as large as
`(A+1)(B+1)-1`.  In the window (1.2),

\[
                  A+B=2t^3=o(t^4)\asymp M.                             \tag{5.4}
\]

Thus the required Dyson hypothesis is not merely unproved; for the target
orders it is numerically impossible.  Applying a coordinate change that
makes `delta` one coordinate direction does not help: it converts (5.3) into
vanishing on a one-dimensional jet, not a full maximal-ideal power.

The monomial example `X^M`, viewed as a section of `O(M,1)`, also shows the
accounting.  It has normalized index one, and the weighted simplex already
contains order `M` conditions.  The codimension-one support does not make
those conditions constant-cost.

## 6. Weighted zero estimates

Philippon's multihomogeneous multiplicity estimate already has the strongest
relevant transverse feature.  For analytic subgroup `mathcal A` and
obstruction subgroup `H`, its multiplicity factor is

\[
 \binom{T+s}{s},\qquad
 s=\operatorname {codim}_{\mathcal A}(\mathcal A\cap H).                 \tag{6.1}
\]

But this factor is multiplied by the coset count and the Hilbert--Samuel form
of `H`, and is bounded by the ambient multihomogeneous Hilbert form.  In
`G_a x G_m`, the point subgroup is a permitted obstruction.  For it, `s=1`,
`H(H)=1`, and the theorem gives only

\[
                         T+1\ll \max(1,A)\max(1,B).                       \tag{6.2}
\]

Weights can improve anisotropic bookkeeping or favor a positive-dimensional
obstruction.  They cannot force that obstruction in place of the point.
The identity point has arithmetic height zero, so arithmetic heights do not
exclude it.

Newton-polytope refinements have the same structural limitation.  They may
replace a bounding rectangle by mixed volumes or widths of the actual support,
but a collapsed support retains its intrinsic lattice length and cycle
multiplicity.  Example (3.1) has zero two-dimensional area but intrinsic
length `M`; any correct sparse theorem must charge that length.  Equation
(1.1) likewise forces every faithful rectangular or mixed-degree majorant to
carry at least order `M` complexity.

## 7. Exponent ledger

For the declared window, the audited charges are:

| Mechanism | Required object/hypothesis | Charge in the `t` window |
|---|---|---:|
| scalar Hilbert space | `R` of bidegree `(t^3,t^3)` | `t^6` |
| actual scalar space after cancellation | nonzero order `M` | at least `t^4` |
| algebraic test curve, fixed degree | unavailable for `e^z` | would be `t^3` |
| optimal algebraic `M`-jet surrogate | `(u+1)(v+1)>=t^4` | at least `t^5` |
| Taylor-graph surrogate `(M,1)` | explicit but anisotropic | `t^7` |
| full Dyson index | all partial jets | volume times `t^6` |
| directional `delta` contact | only `M` equations | `t^4` |
| Fitting determinant near faithful square | rank at least `M` | at least `t^4` entries |
| Philippon point obstruction | point allowed | up to `t^6`, at best `t^4` after cancellation |

The only transverse-looking `t^3` row requires a fixed algebraic curve and is
therefore inapplicable.  Once the curve is made accurate to order `M`, its own
degree removes the saving.

## 8. What a genuinely new theorem would need

A useful theorem cannot merely be a weighted version of ordinary
intersection or a height estimate for the reduced support.  It would need all
of the following:

1. accept a one-dimensional differential jet rather than a full maximal-ideal
   power;
2. retain the separate exterior provenance of the `L` input objects instead
   of first scalarizing to `R`;
3. attach arithmetic cost to a determinant line or quotient that is not the
   rank of the faithful Taylor matrix;
4. prove that point obstructions and common initial components cannot absorb
   the estimate;
5. remain compatible with `X^M` and diagonal-matrix examples, so multiplicity
   must be paid somewhere explicitly.

No theorem in the audited arithmetic-intersection, Chow-weight, Fitting,
Dyson--Roth, or weighted-zero literature has this combination.

## 9. Primary sources

1. J.-B. Bost, H. Gillet, C. Soule, *Heights of projective varieties and
   positive Green forms*, JAMS 7 (1994), 903--1027:
   <https://geodesic.mathdoc.fr/articles/10.1090/S0894-0347-1994-1260106-X/>.
2. C. D'Andrea, T. Krick, M. Sombra, *Heights of varieties in
   multiprojective spaces and arithmetic Nullstellensatze*, especially
   Corollary 2.61:
   <https://arxiv.org/abs/1103.4561>.
3. P. Philippon, M. Sombra, *Geometrie diophantienne et varietes toriques*,
   especially Theorem 4.1 on Chow weights:
   <https://www.numdam.org/item/10.1016/j.crma.2005.02.018.pdf>.
4. M. Nakamaye, *Dyson's Lemma and a Theorem of Esnault and Viehweg*,
   Invent. Math. 121 (1995), 355--377, especially Theorem 0.4 and
   Corollary 0.5:
   <https://math.unm.edu/~nakamaye/dys.pdf>.
5. P. Philippon, *Lemmes de zeros dans les groupes algebriques commutatifs*,
   especially Theorem 2.1:
   <https://www.numdam.org/item/10.24033/bsmf.2060.pdf>.

## 10. Reproduction

Run

```powershell
python computations/check_t4_h4_arithmetic_dyson_weighted_audit.py
```

The checker uses exact integer arithmetic.  It verifies the intersection
class formula, the optimized algebraic-surrogate ledger, the directional
versus full-multiplicity gap, the Fitting diagonal example, and the declared
and effective dimension exponents.
