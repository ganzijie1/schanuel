# Note 1782. The Jacobi candidate is a two-state positive norm

## 1. Closed form and positive recurrence

Put

\[
 p_j=j\alpha+1,\qquad m_j=j\alpha-1,
 \qquad T_h=\prod_{j=1}^h p_j,\qquad M_h=\prod_{j=1}^h m_j,
 \tag{1.1}
\]

with `T_0=M_0=1`.  The factors `J_1,J_2` isolated in Notes 1770 and
1777, and the next exact specialization described below, are values of

\[
 \boxed{\mathcal J_h=bT_h^2-M_h^2.}                 \tag{1.2}
\]

In particular `mathcal J_0=b-1`.  Formula (1.2) obeys the closed
two-state recurrence

\[
 \begin{pmatrix}\mathcal J_{h+1}\\M_{h+1}^2\end{pmatrix}
 =
 \begin{pmatrix}
 p_{h+1}^2&4\alpha(h+1)\\0&m_{h+1}^2
 \end{pmatrix}
 \begin{pmatrix}\mathcal J_h\\M_h^2\end{pmatrix}.  \tag{1.3}
\]

Indeed, `p_(h+1)^2-m_(h+1)^2=4 alpha(h+1)`.  Equivalently,

\[
 \mathcal J_{h+1}+M_{h+1}^2
 =p_{h+1}^2(\mathcal J_h+M_h^2).                    \tag{1.4}
\]

Thus (1.2) follows from (1.4) and the initial value
`mathcal J_0+M_0^2=b`.  This is the economical Jacobi state: one positive
norm and one explicit collision square, rather than a growing collection
of allocation coefficients.

For `alpha>0,b>1`, one has `|m_j|<p_j`, hence

\[
 0\leq M_h^2<T_h^2<bT_h^2,
\]

and consequently `mathcal J_h>0` for every `h`.

## 2. The square norm and its telescope

Iterating (1.3) gives

\[
 \begin{split}
 \mathcal J_h={}&(b-1)T_h^2\\
 &+4\alpha\sum_{k=0}^{h-1}(k+1)
 \left\{
 \prod_{j=k+2}^{h}(j\alpha+1)
 \prod_{j=1}^{k}(j\alpha-1)
 \right\}^{2}.                                     \tag{2.1}
 \end{split}
\]

All empty products are one.  This is a positive discrete Gram norm.  If

\[
 X_{h,k}=\prod_{j=k+2}^{h}p_j\prod_{j=1}^{k}m_j,
\]

then the corresponding vector is

\[
 v_h=\bigl(\sqrt{b-1}\,T_h,
            \sqrt{4\alpha(k+1)}\,X_{h,k}\bigr)_{0\leq k<h},
 \qquad \mathcal J_h=\lVert v_h\rVert^2.            \tag{2.2}
\]

The passage from `h` to `h+1` multiplies every old coordinate by
`p_(h+1)` and appends
`sqrt(4 alpha(h+1)) M_h`.  Therefore (1.3) follows immediately.
Conversely, (2.1) telescopes because

\[
 T_h^2-M_h^2
 =\sum_{k=0}^{h-1}(p_{k+1}^2-m_{k+1}^2)
   \left(\prod_{j=k+2}^{h}p_j\prod_{j=1}^{k}m_j\right)^2. \tag{2.3}
\]

So the square sum and the product difference are exactly the same
certificate, not two conjectural descriptions.

## 3. Agreement with the exact principal computations

For `h=1`, (1.2) gives

\[
 \mathcal J_1=b(\alpha+1)^2-(\alpha-1)^2
 =(b-1)(\alpha+1)^2+4\alpha=J_1.                   \tag{3.1}
\]

For `h=2`, recurrence (1.3) gives

\[
 \begin{split}
 \mathcal J_2={}&(2\alpha+1)^2J_1+8\alpha(\alpha-1)^2\\
 ={}&(b-1)(\alpha+1)^2(2\alpha+1)^2
       +12\alpha(2\alpha^2+1)=J_2.                 \tag{3.2}
 \end{split}
\]

There is also a genuinely new exact check.  Specialize `alpha=3/2`, keep
`b` symbolic, and carry the original truncated-series Darboux recurrence
through row six.  Its newly occurring factor is

\[
 12100b-49
 =4\{b(5/2\cdot4\cdot11/2)^2-(1/2\cdot2\cdot7/2)^2\}
 =4\mathcal J_3.                                    \tag{3.3}
\]

Thus the candidate passes the first coefficient not used to discover
`J_1,J_2`.

### 3.1 An explicit odd-stage affine residual

There is a sharper form of the candidate which exposes its collocation
determinant.  Set `x=h alpha`, and define

\[
 u_h=bT_{h-1}^2p_h-M_{h-1}^2m_h,                   \tag{3.4}
\]

\[
 L_h(t)=u_h(t-2x)+\frac{(x-1)u_h+\mathcal J_h}{2}. \tag{3.5}
\]

At odd stage `2h-1`, the computed normalized first-column residual is

\[
 (\phi_h(t),L_h(t))^t,
 \qquad \phi_h(t)=(t-x)(t-x-1),                    \tag{3.6}
\]

up to the already recorded nonzero monomial gauge and common forced
nodal factors.  Formula (3.6) is an exact identity for `h=1,2`; these are
the full symbolic residuals at stages one and three, not numerical
specializations.

Moreover (3.5) gives at once

\[
 \det\begin{pmatrix}
 \phi_h(2x)&\phi_h(2x+1)\\
 L_h(2x)&L_h(2x+1)
 \end{pmatrix}
 =-x\mathcal J_h.                                  \tag{3.7}
\]

Indeed `phi_h(2x)=x(x-1)`,
`phi_h(2x+1)=x(x+1)`, and `L_h(2x+1)=L_h(2x)+u_h`.
Thus the proposed product difference is exactly the new adjacent
collocation determinant, rather than an unrelated fitted factor.

One Darboux half-step can also be done for symbolic `x,u,J`, with
`F=(t-x)(t-x-1)` and
`G=u(t-2x)+((x-1)u+J)/2`.  Divide the transformed pair by the forced new
factor `(t-2x)(t-2x-1)`.  Direct use of Note 1777, (2.2), gives

\[
 \begin{split}
 F^+(t)&=-Jxt+\frac{Jx(x+1)+ux(x^2-1)}2,\\
 G^+(t)&=\frac{(u(x-1)-J)(u(x+1)-J)}4.             \tag{3.8}
 \end{split}
\]

So the odd-to-even half-step closes exactly on an affine--constant pair.
The still missing part of the induction is the exceptional even-to-odd
half-step: its leading affine interpolation remainder vanishes, so its
first nonzero term must be obtained from the next filtered coefficient
(equivalently, the dual column).  That term must turn (3.8) into
`(phi_(h+1),L_(h+1))`; proving precisely this statement proves the
all-depth identification.

There is an especially economical form of this half-step.  Put
`A_h=bT_(h-1)^2`, `B_h=M_(h-1)^2`, `p=x+1`, and `m=x-1`.  Then

\[
 L_h(t)=A_hp(t-x)-B_hm(t-x-1),                     \tag{3.8a}
\]

so that

\[
 \frac{L_h(t)}{\phi_h(t)}
 =\frac{A_hp}{t-x-1}-\frac{B_hm}{t-x}.             \tag{3.8b}
\]

Thus the odd residual is the reciprocal of a signed two-atom Cauchy
transform.  Substitution of
`J=A_h p^2-B_h m^2`, `u=A_h p-B_h m` in (3.8) gives

\[
 \begin{split}
 F^+(t)&=-x\{A_hp^2(t-x)-B_hm^2(t-x-1)\},\\
 G^+(t)&=A_hB_hpm.                                  \tag{3.8c}
 \end{split}
\]

Hence the nonexceptional half-step acts diagonally on the two residue
weights:

\[
 (A_h,B_h)\longmapsto(A_hp^2,B_hm^2)
 =(bT_h^2,M_h^2).                                  \tag{3.8d}
\]

This is exactly the product update behind `mathcal J_h`.  The remaining
boundary-residue lemma must move the two exposed poles to the next pair
and multiply the residues by `p_(h+1),m_(h+1)`; the next subsection gives
its precise first-variation form.

### 3.2 The exceptional step is one projective variation

At even stage `2h`, remove the common Theta power and write the first
physical column as

\[
 \begin{pmatrix}
  F+\Theta f_1+O(\Theta^2)\\
  \Theta^h(G+\Theta g_1+O(\Theta^2))
 \end{pmatrix},                                    \tag{3.9}
\]

where `F/G` is affine.  The second physical column enters both pivot
components only at relative order `h+1`, so it cannot affect the order-one
term, including when `h=1`.  Define the first projective variation

\[
 R_1=\frac{f_1G-Fg_1}{G^2}.                         \tag{3.10}
\]

Linearizing the lower-row identity of Note 1777 at the affine ratio gives
exactly

\[
 G(q)G(q+1)G(t)
 \{R_1(t)-R_1(q)-(t-q)(R_1(q+1)-R_1(q))\},          \tag{3.11}
\]

where `q=(2h+1)alpha`.  Thus no unspecified matrix coefficient occurs:
the exceptional output is the adjacent interpolation remainder of one
rational function `R_1`.

The full symbolic stage-two calculation gives a nontrivial check of this
linearization.  With `q=3 alpha` it yields

\[
 \frac{R_1(t)-\operatorname {lin}_{q,q+1}R_1(t)}
      {(t-q)(t-q-1)}
 =\frac{2\alpha J_1^2L_2(t)}
 {b^2(\alpha-1)^3(\alpha+1)^3\phi_2(t)}.           \tag{3.12}
\]

The old common factor `phi_2(t)` in (3.11) cancels the denominator, and
the remaining affine factor is precisely the independently computed
`L_2`.  This verifies the exceptional mechanism itself, rather than only
its final determinant.

The evident all-depth normal form suggested by (3.12) is

\[
 R_{1,h}^{\rm even}(t)\equiv
 \gamma_h\frac{(t-q)(t-q-1)L_{h+1}(t)}
                    {\phi_{h+1}(t)}pmod{\operatorname {Aff}_1}, \tag{3.13}
\]

for a nonzero explicit gauge `gamma_h`.  Equation (3.13) is exactly what
is needed for the exceptional step, because adjacent interpolation kills
the affine ambiguity.  Its propagation from one even stage to the next
is not yet proved.

## 4. What is proved, and the remaining Thiele interface

**Status update.**  Note 1786 proves the boundary-residue identity (4.1)
below from the old pivot kernel relations, the valuation gaps, and the
two-atom form (3.8b).  Thus the interface described in this section is no
longer open; it is retained to identify exactly what Note 1786 closes.

Equations (1.2)--(2.3), their positivity, and checks (3.1)--(3.3) are
proved.  They do **not** by themselves prove that the all-depth
coefficient `J_h` defined by the normalized principal Darboux/Thiele
chain in Note 1777 always equals `mathcal J_h`.

The remaining identity is now very specific.  After removing all forced
nodal quadratics, positive endpoint gauges, and the old collision
squares, the two-step transfer of Note 1777 must send the normalized
state by

\[
 (J_h,M_h^2)\longmapsto
 (p_{h+1}^2J_h+(p_{h+1}^2-m_{h+1}^2)M_h^2,
  m_{h+1}^2M_h^2).                                  \tag{4.1}
\]

The second coordinate is the forced new node-collision product.  The
unproved part is the coefficient `p_(h+1)^2-m_(h+1)^2` in the first
coordinate, with exactly this normalization.  Formula (2.3) proves the
desired conclusion immediately once (4.1) is derived from the adjacent
remainder identity (2.3) of Note 1777.  This is a bounded two-affine-form
calculation; no infinite determinant expansion is needed.

At a collision `alpha=1/d`, `M_h` vanishes for `h>=d`, while
`mathcal J_h=bT_h^2>0`.  The unnormalized principal determinant may still
vanish because it contains separate explicit collision-square factors.
For irrational positive `alpha` those factors never vanish.  At rational
collisions the appropriate confluent statement is obtained by dividing
the explicit collision square before taking the limit; the normalized
candidate has the positive limit (1.2).

## 5. Checker

`tools/check-jacobi-two-state-positive-norm.py` verifies the recurrence,
the square-sum telescope, `J_1,J_2`, and the independent specialized
`J_3` factor.  The expensive row-six computation that produced (3.3) is
kept separately in `tools/explore-j3-factor-at-alpha-three-halves.py`.
`tools/check-even-first-projective-variation.py` reconstructs stage two
from the original truncated-series Darboux update and verifies (3.12).
The all-depth boundary-residue closure is checked separately by
`tools/check-boundary-residue-two-atom-induction.py`.
