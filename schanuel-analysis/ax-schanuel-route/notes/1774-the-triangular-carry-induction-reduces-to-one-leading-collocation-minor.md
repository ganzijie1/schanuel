# Note 1774. The triangular carry induction reduces to one leading collocation minor

## 1. Result

The floor-valuation pattern of Note 1770 has a formal all-depth induction.
After the exact Darboux annihilation identities are used, the only
nonformal input at step `s+1` is one scalar:

\[
 K_s=\det\begin{pmatrix}
 f_s((s+1)\alpha)&f_s((s+1)\alpha+1)\\
 g_s((s+1)\alpha)&g_s((s+1)\alpha+1)
 \end{pmatrix}.                                      \tag{1.1}
\]

Here `f_s,g_s` are the two entrywise leading functions in the first column
of the primitive matrix after `s` rows.  Thus `K_s` is literally an
adjacent two-node collocation minor, or equivalently a leading Pluecker
coordinate.

Assume in addition the principal-symbol compatibility inherited from the
actual Darboux product: in the unique even-step tied entry its lowest terms
cancel and the next term is a fixed nonzero row gauge times `K_s`.  If
`K_s` is nonzero with the canonical orientation at every depth, then

\[
 \nu_\Theta(\delta_s)=\binom{s}{2},\qquad
 \operatorname {sign}[\Theta^{\binom{s}{2}}]\delta_s=(-1)^s, \tag{1.2}
\]

and the entrywise floor matrix (3.6) of Note 1770 follows for all `s`.
This proves the valuation/sign induction **conditional on the
principal-symbol/leading-collocation lemma**.  The compatibility clause is
automatic in every computed literal Darboux product through layer four,
but an all-depth identification of its principal-symbol plane is part of
the remaining lemma.  Note 1766 alone does not already prove that lemma:
taking a diagonal coefficient is a boundary degeneration, and
strict total positivity at the true exponential point need not survive
without a compatible positive chart.

## 2. Formal tropical induction

Write

\[
 E_s=\begin{pmatrix}a_s&u_s\\c_s&a_s\end{pmatrix}
 =\begin{pmatrix}
 \lfloor s^2/4\rfloor&\lfloor(s-1)^2/4\rfloor\\
 \lfloor(s+1)^2/4\rfloor&\lfloor s^2/4\rfloor
 \end{pmatrix}.                                      \tag{2.1}
\]

At row `s+1`, multiplication of the second column by
`Theta^(s+1)` puts it strictly above the displayed first-column orders.
Consequently both pivot vectors are led by

\[
 \Theta^{a_s}f_s(t)e_1+Theta^{c_s}g_s(t)e_2.         \tag{2.2}
\]

Their determinant has prospective order

\[
 a_s+c_s=\lfloor s^2/4\rfloor+
 \lfloor(s+1)^2/4\rfloor=\binom{s+1}{2},             \tag{2.3}
\]

and coefficient `K_s`.  Therefore `K_s!=0` proves the next triangular
order.

Put `d_s=c_s-a_s`.  Before primitive division, the four prospective
orders of the fraction-free Darboux factor are

\[
 \begin{pmatrix}a_s+c_s&2a_s\\2c_s&a_s+c_s\end{pmatrix}. \tag{2.4}
\]

Hence its common monomial is `Theta^(2a_s)`, exactly

\[
 m_{s+1}=2\lfloor s^2/4\rfloor,                       \tag{2.5}
\]

and the primitive factor has tropical matrix

\[
 T_s=\begin{pmatrix}d_s&0\\2d_s&d_s\end{pmatrix}.   \tag{2.6}
\]

The min-plus product `T_s E_s` equals `E_(s+1)` in every entry except the
lower-left entry when `s` is even, where its naive order is one too low.
In the literal recurrence that exceptional lowest term cancels because
the principal-symbol ratio `f_s/g_s` has the affine interpolation law
inherited from `Q_(s+1)` annihilating its leading pivot column.  The
required all-depth compatibility statement is that expansion one order
further equals a fixed nonzero row gauge times `K_s`.  Under this statement
no second variable nonvanishing hypothesis is introduced: the parity
correction and the new pivot determinant use the same exterior coordinate.

This last statement is an associated-graded form of

\[
 P\operatorname {diag}(z,z-1)\operatorname {adj}P
 =z(\det P)I-(Pe_2)(e_2^t\operatorname {adj}P).       \tag{2.7}
\]

The rank-one term explains the even-step cancellation; proving that its
next exterior coefficient has no extra zero is exactly the
principal-symbol compatibility clause above.  Its variable exterior
factor is `det P`, whose principal symbol is (1.1).

## 3. The collocation interpretation

Let `L_s` be the two-dimensional principal-symbol space spanned by the
two leading first-column functions.  Evaluation at the next adjacent
nodes gives

\[
 \operatorname {ev}_{q,q+1}:L_s\longrightarrow\mathbb R^2,
 \qquad q=(s+1)\alpha.                                \tag{3.1}
\]

Then `K_s` is its determinant in the orientation inherited from the
fraction-free exterior cofactors.  Hence the missing assertion is exactly

> **Leading collocation lemma.**  The principal-symbol plane `L_s`, with
> its inherited orientation, is an ECT kernel plane at the two new nodes;
> equivalently `(-1)^(s+1)K_s>0` after the fixed row gauge.

If `L_s` is obtained as the oriented kernel of `2k` old evaluations in an
ordered exponential ECT space, formula (2.1) of Note 1766 gives

\[
 K_s={\det E(x_0,\ldots,x_{2k-1},q,q+1)
       \over\Delta_{\rm old}},                        \tag{3.2}
\]

up to the explicit fixed row gauge.  Both numerator and denominator then
have known strict signs.  This would finish the Primitive triangular carry
lemma.

## 4. Why Note 1766 is not yet the proof

Note 1766 orients the full pivot at the true specialization
`Theta=b^alpha`.  The coefficient `K_s` is obtained instead by sending
`Theta` to zero after unequal entrywise rescaling.  Along that deformation
the grid ordinate is `b^i Theta^j`, while its abscissa remains
`i+alpha*j`; except at the true value, these are not samples of one
function `b^x`.  Therefore positivity at the true point does not imply
positivity of the leading coefficient.  Note 1767 already showed why
coefficient extraction cannot generally be moved through total
positivity term by term.

What remains is now precise: construct a positive diagonal/confluent chart
whose limit is `L_s`, or directly identify `f_s,g_s` with two consecutive
discrete orthogonal-polynomial kernel functions.  Closed calculations at
the generic chamber point `alpha=3/2,b=3` show the expected structure:
the leading functions factor into products of adjacent nodal quadratics

\[
 \phi_j(t)=(t-j\alpha)(t-j\alpha-1)                  \tag{4.1}
\]

times one affine residual factor.  At even depth `2h`, the common nodal
block is `prod_(j=h+1)^(2h) phi_j`; at odd depth the two entries differ by
one endpoint nodal factor.  This is exactly the Christoffel pattern one
expects from consecutive discrete orthogonal polynomials, but an
all-parameter recurrence for the residual affine factor is still needed
before strict total positivity can be invoked.

Thus the global carry problem has been reduced from all same-weight
allocations to one adjacent principal-symbol collocation minor per row.

## 5. Checkers

`tools/check-triangular-carry-tropical-reduction.py` verifies (2.3)--(2.6)
and the unique even-step one-order cancellation slot through depth 100.
`tools/check-depth-four-grouped-carry.py` verifies that the scalar
collocation factors have the required nonzero orientation through four
symbolic layers.  `tools/explore-leading-first-column.py` displays the
nodal-factor pattern through five updates at an exact generic rational
specialization.
