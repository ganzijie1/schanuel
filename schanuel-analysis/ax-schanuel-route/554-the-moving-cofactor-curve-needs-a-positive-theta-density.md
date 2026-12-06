# The moving cofactor curve needs a positive theta density

## Status

`EXACT ONE-VARIABLE LEDGER / NECESSARY-AND-SUFFICIENT ENDPOINT INEQUALITY /
CURRENT THETA INPUTS DO NOT CROSS IT`.

Note 550 licenses interpolation on a curve on which the cofactor line moves.
It does not license full-dimensional cofactor interpolation. On that curve,
the complete intrinsic jet determinant is the confluent Vandermonde of Note
316 times a Wronskian factor. The Vandermonde is adelically critical at
Dirichlet exponent two. It must be cancelled from both sides of the
product-formula ledger before a theta gain is counted.

The result below gives the exact residual budget. It also makes explicit
that smallness on the selected analytic sheet is only one weighted
archimedean term, not smallness of the algebraic norm.

## 1. The residual product-formula ledger

Let `C` be the smooth cofactor curve of Notes 433 and 550, and let `t` be a
nonconstant cofactor ratio. After deleting finitely many points, `t` is a
finite etale coordinate and

\[
 h_C(z)\asymp h(t(z))+1.                                \tag{1.1}
\]

Assume that a typed bridge as in Target ICI produces an algebraic
interpolation determinant. Factor it in the common arithmetic model as

\[
 \Delta_N=V_N R_N,                                      \tag{1.2}
\]

where `V_N` is the complete confluent Vandermonde factor and `R_N` is the
residual logarithmic-normal factor whose Schur complement is `u_N M_I`.
All factors and metrics in (1.2) must use the same integral lattice.

For an algebraic specialization, or for a horizontal curve in a polarized
arithmetic model, define the following weighted logarithmic quantities:

* `T_N`: distinguished finite-place theta divisibility remaining after the
  valuation and height of the comparison factor `u_N` have been subtracted;
* `S_N`: negative logarithm supplied at the selected complex sheet by the
  residual factor `R_N`;
* `D_N`: denominator and vertical-divisor cost of `R_N` away from the
  distinguished gain;
* `B_N`: all positive archimedean contributions, including every
  nonselected conjugate, plus the horizontal divisor/metric cost.

Weights are local degrees in the number-field case and the chosen
polarization degrees in the function-field case. The product formula gives
the exact forcing criterion

\[
 \boxed{\quad T_N+S_N>D_N+B_N.\quad}                    \tag{1.3}
\]

If (1.3) holds, `R_N`, hence `Delta_N`, is zero. Conversely, estimates that
only assert the four bounds displayed above cannot force zero when
`T_N+S_N<=D_N+B_N`: the missing mass can occur at an uncontrolled place
while respecting the product formula. Thus (1.3) is necessary and sufficient
for this budget argument, not a necessary condition for the determinant to
vanish for some other reason.

The word "remaining" in the definition of `T_N` is essential. If Frobenius
contributes `p^(Nd)` to both `Delta_N` and `u_N`, its net contribution to
`T_N` is zero, exactly as in Note 549.

## 2. The Vandermonde contributes zero surplus

Give interpolation centres `r_i=t(z_i)` multiplicities `m_i`. Then

\[
 V_N=\prod_{i<j}(r_j-r_i)^{m_i m_j}                    \tag{2.1}
\]

up to the declared divided-power unit. For Gaussian rational centres of
denominator size `H_i`, arithmetic separation charges

\[
 \sum_i m_i\left(\sum_{j\ne i}m_j\right)\log H_i.      \tag{2.2}
\]

Critical approximation to the selected parameter gives
`|r_i-t(p)|<<H_i^(-2)`. When denominators are comparable, the selected
complex value of (2.1) has exactly the negative logarithm (2.2). When they
are not comparable, it gives less. Hence `V_N` has net surplus at most zero.

Equivalently, the principal divisor and metrics of `V_N` already satisfy
their own product formula. Counting its selected-sheet collision in `S_N`
while omitting its finite denominators from `D_N` double-counts the same
Vandermonde energy. From now on all four terms in (1.3) refer only to `R_N`.

## 3. Degree, height, and selected-sheet budgets

Suppose `R_N` has residual curve degree `q_N`, integral normalization height
`c_N`, and selected-sheet vanishing order `e_N` in the analytic collision
parameter. For `h(t(z))=log H+O(1)`, height functoriality and (1.1) give

\[
 D_N+B_N
 \le \bigl(\beta q_N+\gamma_N\bigr)\log H+c_N
      +B_N^{\rm conj},                                  \tag{3.1}
\]

where `beta>0` depends only on the fixed curve model, `gamma_N` records the
actual filtered denominator slope after row-content return, and
`B_N^conj` is the contribution of all nonselected embeddings. On the one
selected sheet,

\[
 S_N\ge 2e_N\log H-O_N(1).                              \tag{3.2}
\]

There is no field-degree multiplier in (3.2). If the specialization field
has degree `d`, the selected sheet has its one local weight; the other
`d-1` embeddings belong to `B_N^conj`. In particular (3.2) cannot be
replaced by smallness of the field norm without an independent
conjugate-matching theorem.

Combining (1.3)--(3.2), a sufficient asymptotic inequality is

\[
 T_N+\bigl(2e_N-\beta q_N-\gamma_N\bigr)\log H
 >c_N+B_N^{\rm conj}+O_N(1).                            \tag{3.3}
\]

This is also the exact diagnostic inequality: every proposed curve-theta
construction must state all five quantities in (3.3). Merely proving that
`e_N` grows, or that a theta packet is divisible by a growing power of `p`,
does not determine its sign.

## 4. Exact endpoint threshold

The normalized OpenAI/holonomy ledger of Note 315 has parameters
`0<theta<A<1`. Quadratic collision requires

\[
 A^2<\theta.                                             \tag{4.1}
\]

Let `rho` be the net theta density: the fraction of the baseline arithmetic
cost `1-theta` which remains in `T_N` after the comparison factor,
normalization, and all other-place costs have been subtracted. The product
formula requires

\[
 2(A-\theta)+\rho(1-\theta)>1-\theta.                   \tag{4.2}
\]

For fixed `theta`, such an `A` exists if and only if

\[
 \boxed{\quad
 \rho>\frac{1-\sqrt\theta}{1+\sqrt\theta}.
 \quad}                                                  \tag{4.3}
\]

Indeed, the smallest possible deficit in (4.2), as `A` tends to
`sqrt(theta)` from below, is

\[
 (1-\theta)-2(\sqrt\theta-\theta)
 =(1-\sqrt\theta)^2.                                    \tag{4.4}
\]

Dividing (4.4) by `1-theta` gives (4.3). Consequently there are admissible
fixed parameters for some `theta,A` if and only if

\[
 \rho>0.                                                 \tag{4.5}
\]

Thus a positive-proportion net theta gain is exactly what crosses the
Dirichlet endpoint. A bounded gain, or more generally
`T_N=o((1-theta) H_N)` on the determinant scale `H_N`, has zero theta
density and does not cross it with fixed normalized parameters. The exact
rational checker `check-note554-curve-theta-budget.py` verifies a
constructive form of (4.3)--(4.5).

## 5. Audit of the theta gains presently available

The current inputs have the following status.

1. The external Katz packet has no coefficient morphism to `R_N`, so it has
   no defined theta density in (1.3). Assigning its valuation to `T_N`
   before Gate T is passed is a type error.
2. Standard rank-one Frobenius contributes the same `p^(Nd)` to the
   comparison factor. Its effective `T_N` and hence `rho` are zero.
3. Cartier changes the circuit minor, while Artin--Hasse and Dwork rank-one
   splittings are units or gauge changes. They do not provide a positive
   `rho` for the same `M_I`.
4. The finite `p=59` computation gives only finite external divisibility.
   Against an unbounded interpolation-height scale it has density zero even
   before the missing bridge is considered.
5. A nonsplit positive-slope irregular pushforward with bounded comparison
   cost could in principle give `rho>0`. No construction in the current
   notes supplies its integral lattice, coefficient maps, or same-minor
   Schur complement.

Therefore existing theta data do not cross the one-variable critical
exponent. The combined proposal is numerically viable precisely if Target
ICI produces a positive-density effective slope, not merely unbounded raw
theta valuation.

## 6. Verdict

`PROVED`: on the moving cofactor curve, the universal confluent Vandermonde
has zero product-formula surplus; after removing it, the exact residual
criterion is (1.3), and the endpoint holonomy ledger is feasible exactly at
positive net theta density.

`NOT PROVED`: any positive net theta density for the fixed circuit minor.
Selected-sheet smallness supplies only (3.2), not norm smallness. The
external theta packet is untyped, standard rank-one operations have zero
effective density, and the current finite computation has asymptotic density
zero.

`NEXT NUMERICAL TARGET`: for a candidate irregular bridge, compute
`T_N,D_N,B_N,e_N,q_N` in one integral lattice and prove that the left side of
(3.3) has a positive linear margin. Without that five-term ledger, further
theta levels cannot be interpreted as progress toward the product-formula
contradiction.

