# Note 1786. The boundary residue closes the two-atom induction

## 1. Statement

Use the notation of Note 1782:

\[
 \phi_j(t)=(t-j\alpha)(t-j\alpha-1),\quad
 T_h=\prod_{j=1}^h(j\alpha+1),\quad
 M_h=\prod_{j=1}^h(j\alpha-1).
\]

Away from the explicit collision set `j alpha=1`, the exceptional
first-projective-variation identity of Note 1785 closes on the two signed
Cauchy residues.  Consequently the canonically normalized odd residual
at stage `2h-1` is

\[
 (\phi_h,L_h)^t,
 \qquad
 L_h=bT_{h-1}^2p_h(t-h\alpha)
       -M_{h-1}^2m_h(t-h\alpha-1),                 \tag{1.1}
\]

where `p_h=h alpha+1` and `m_h=h alpha-1`.  Its next collocation
determinant is

\[
 -h\alpha\{bT_h^2-M_h^2\}.                         \tag{1.2}
\]

Thus the actual normalized Thiele coefficient is

\[
 \boxed{J_h=bT_h^2-M_h^2>0\quad(\alpha>0,b>1).}    \tag{1.3}
\]

The proof below supplies the boundary-residue step that was left open in
Notes 1782 and 1785.

## 2. The canonical even matrix

Put `x=h alpha` and, after the nonexceptional odd-to-even half-step, put

\[
 A=bT_h^2,\qquad B=M_h^2,
\]

\[
 W(t)=A(t-x)-B(t-x-1),\qquad
 \widetilde W(t)=A(t-x-1)-B(t-x).                  \tag{2.1}
\]

Note 1782, (3.8c)--(3.8d), proves directly from the Darboux update that
the two weights have changed diagonally to `(A,B)`.  Define the forced
nodal products

\[
 C_R(t)=\prod_{j=h+1}^{2h}\phi_j(t),\qquad
 C_L(t)=\prod_{j=0}^{h-1}\phi_j(t).                \tag{2.2}
\]

We first justify both the word "forced" and the degree bounds used below.
Let `S_s` denote the physical matrix after `s` Darboux steps, before any
normalization.  At step `r` its left Darboux factor is

\[
 Q_r(t)=P_r\operatorname {diag}(t-r\alpha,t-r\alpha-1)
             \operatorname {adj}(P_r).             \tag{2.2a}
\]

The coefficient of `t` in `Q_r` is
`P_r adj(P_r)=det(P_r)I`, while its off-diagonal entries are constant in
`t` (Note 1777, (2.2)).  Starting from

\[
 \deg S_0=\begin{pmatrix}1&0\\0&1\end{pmatrix},
\]

induction gives the entrywise upper bounds

\[
 \deg S_s\leq\begin{pmatrix}s+1&s\\s&s+1\end{pmatrix}, \tag{2.2b}
\]

with equality in the two diagonal positions.  For a diagonal entry the
term `det(P_r)t(S_(r-1))_(ii)` has degree one above the possible
off-diagonal contribution, so it cannot cancel.  In an off-diagonal
entry the two contributions can have the same degree, hence only an
upper bound is asserted there.

This argument is made on the open noncollision cell.  At each induction
step the preceding case supplies the nonzero pivot determinant, so
`det(P_r)neq0`; Section 5 takes the confluent collision limit.

There is also an exact, gauge-free source for the nodal factors.  Once
row `j` has been pivoted, its physical kernel equations

\[
 S_s(j\alpha)(1,\Theta^j)^t=0,\qquad
 S_s(j\alpha+1)(1,b\Theta^j)^t=0                  \tag{2.2c}
\]

hold for every later `s`, since every later operation is a left
multiplication.  At `s=2h`, compare (2.2c) with

\[
 E_{2h}=\begin{pmatrix}h^2&h^2-h\\h^2+h&h^2\end{pmatrix}. \tag{2.2d}
\]

For `j>=h+1`, the shifted second-column term occurs later than the
leading first-column term in both rows; hence that leading first column
vanishes at both endpoints of row `j`.  For `j<=h-1`, the shifted
second-column term occurs earlier and its own leading coefficient must
vanish at both endpoints.  Thus the leading first column is divisible by
`C_R` and the leading second column by `C_L`.  The diagonal residuals are
affine by the exact diagonal degrees.  The lower-left residual is the
nonzero constant supplied explicitly by the odd-to-even formula in Note
1782, (3.8c).  The upper-right residual is nonzero because the equal-order
central kernel equation at `j=h` pairs it with `C_R(x)W(x)`, whose two
factors are nonzero off the collision set.  Thus (2.2b) is also sharp in
the two off-diagonal positions at `s=2h`, giving

\[
 (\deg S_{00},\deg S_{10},\deg S_{01},\deg S_{11})
 =(2h+1,2h,2h,2h+1).                               \tag{2.2e}
\]

Only left row gauges are used from now on.  Multiply by a constant
invertible diagonal matrix `D_h` so that the two residual entries of the
first column are `W` and `bT_hM_h`.  This preserves every physical kernel
vector literally: `S(t)v=0` if and only if `D_hS(t)v=0`.  It is also
covariant with the next Darboux step.  If `P` is replaced by `D_hP`, then

\[
 Q[D_hP]=\det(D_h)D_hQ[P]D_h^{-1},\qquad
 Q[D_hP]D_hS=\det(D_h)D_hQ[P]S.                    \tag{2.2f}
\]

Thus canonicalization propagates only as a left row gauge and common
scalar.  No column gauge is made, so `(1,Theta^j)^t` and
`(1,bTheta^j)^t` are never changed.

In this canonical row gauge, the complete leading even matrix is

\[
 S_{2h}^{(0)}(t)=
 \begin{pmatrix}
 C_R(t)W(t)&-C_L(t)T_hM_h\\
 C_R(t)bT_hM_h&C_L(t)\widetilde W(t)
 \end{pmatrix}.                                    \tag{2.3}
\]

Here (2.3) is forced, rather than fitted.  All old pivot kernel relations
remain true after later left Darboux multiplication.  At the central old
row `j=h` they read

\[
 S(x)(1,\Theta^h)^t=0,\qquad
 S(x+1)(1,b\Theta^h)^t=0.                          \tag{2.4}
\]

The valuation matrix at stage `2h` makes the two terms in each equation
have equal order.  The elementary endpoint products are

\[
 \frac{C_R(x)}{C_L(x)}=\frac{T_h}{M_h},\qquad
 \frac{C_R(x+1)}{C_L(x+1)}=\frac{M_h}{T_h}.         \tag{2.5}
\]

Since `W(x)=B`, `W(x+1)=A`, equations (2.4)--(2.5) give the upper-right
constant `-T_hM_h`.  The lower equations give
`widetilde W(x)=-A`, `widetilde W(x+1)=-B`, which uniquely determine the
displayed affine function; the lower-left constant was fixed by the
kernel-preserving row normalization above.  The proved bounds (2.2e)
show that these residual affine/constant factors exhaust the entries.

The residual determinant has the useful rank-two norm identity

\[
 W(t)\widetilde W(t)+b(T_hM_h)^2
 =(A-B)^2(t-x)(t-x-1)=J_h^2\phi_h(t).              \tag{2.6}
\]

## 3. Only the left boundary survives in the first variation

Write the first physical column, with its row valuation gap removed, as

\[
 (F+\Theta f_1+\cdots,\;G+\Theta g_1+\cdots)^t.
\]

For every old row `j`, the exact kernel equations are

\[
 S(j\alpha)(1,\Theta^j)^t=0,\qquad
 S(j\alpha+1)(1,b\Theta^j)^t=0.                    \tag{3.1}
\]

At stage `2h` the entry valuations are

\[
 \begin{pmatrix}h^2&h^2-h\\h^2+h&h^2\end{pmatrix}. \tag{3.2}
\]

For `j>=h+2`, the second-column term in (3.1) starts at least two orders
after the leading first-column term.  Hence both the leading and next
first-column coefficients vanish at the two endpoints of row `j`.  At
`j=h+1`, the gap is exactly one: the leading coefficient vanishes, while
the next coefficient is tied to the leading second column.  Therefore

\[
 \begin{array}{ll}
 F,G&\text{are divisible by }C_R=phi_{h+1}\cdots\phi_{2h},\\
 f_1,g_1&\text{are divisible by }I=phi_{h+2}\cdots\phi_{2h}.
 \end{array}                                       \tag{3.3}
\]

The degree bounds leave cubic/quadratic residuals in the second line.
It follows that

\[
 R_1=\frac{f_1G-Fg_1}{G^2}
\]

has, modulo an affine polynomial, only the two simple poles of
`phi_(h+1)`.  This proves the boundary-pole assertion without an
all-coefficient expansion.

## 4. The two residues give the next affine factor

Let `y=(h+1)alpha` and `q=(2h+1)alpha`.  At the two roots of
`phi_(h+1)`, equations (3.1) and (2.3) give

\[
 \begin{array}{ll}
 f_1(y)= C_L(y)T_hM_h,&g_1(y)=-C_L(y)\widetilde W(y),\\
 f_1(y+1)=bC_L(y+1)T_hM_h,&
 g_1(y+1)=-bC_L(y+1)\widetilde W(y+1).
 \end{array}                                       \tag{4.1}
\]

Using (2.6), the numerator `f_1G-Fg_1` at either boundary is therefore
the corresponding endpoint factor times `J_h^2 phi_h`.  Consequently

\[
 \frac{\operatorname {res}_{y+1}R_1}
      {\operatorname {res}_{y}R_1}
 =-b\frac{C_L(y+1)}{C_L(y)}
     \frac{\phi_h(y+1)}{\phi_h(y)}
     \frac{I(y)}{I(y+1)}.                           \tag{4.2}
\]

Each quotient telescopes:

\[
 \frac{C_L(y+1)}{C_L(y)}=\prod_{k=2}^{h+1}\frac{p_k}{m_k},\quad
 \frac{\phi_h(y+1)}{\phi_h(y)}=\frac{p_1}{m_1},\quad
 \frac{I(y)}{I(y+1)}=\prod_{k=1}^{h-1}\frac{p_k}{m_k}. \tag{4.3}
\]

Thus (4.2) equals

\[
 -b\frac{T_{h+1}T_{h-1}}{M_{h+1}M_{h-1}}.          \tag{4.4}
\]

On the other hand the rational function

\[
 \frac{(t-q)(t-q-1)L_{h+1}(t)}{\phi_{h+1}(t)}      \tag{4.5}
\]

has residue ratio

\[
 -\frac{m_h}{p_h}\frac{A}{B}\frac{p_{h+1}}{m_{h+1}}
 =-b\frac{T_{h+1}T_{h-1}}{M_{h+1}M_{h-1}},         \tag{4.6}
\]

the same value.  Both residues are nonzero away from the recorded
collisions.  Since `R_1` modulo affine has only these two poles, (4.4)--
(4.6) prove that, for a nonzero gauge `gamma_h`,

\[
 R_1(t)\equiv\gamma_h
 \frac{(t-q)(t-q-1)L_{h+1}(t)}{\phi_{h+1}(t)}
 \pmod {\operatorname {Aff}_1}.                    \tag{4.7}
\]

The adjacent remainder operator kills the affine ambiguity.  Formula
(4.7) is exactly the missing identity (3.13) of Note 1782 and (3.1) of
Note 1785.  It produces the next normalized odd pair
`(phi_(h+1),L_(h+1))`, completing the induction from the exact `h=1`
base case.

For completeness, the upper component needs no first variation.  Put
`H=C_R`, `d=bT_hM_h`, and use the zero-order first column
`(H(t)W(t),H(t)d)^t`.  At the new node `q=(2h+1)alpha`, the exact upper-row
formula (2.2) of Note 1777 gives

\[
 -dJ_h^2H(q)H(q+1)H(t)(t-q)(t-q-1).               \tag{4.8}
\]

Indeed, after the three `H` factors are removed, this is the elementary
affine--constant identity `-d(slope W)^2 phi_(2h+1)`.  Every scalar in
(4.8) is nonzero off the collision set.  Its nodal factor is exactly

\[
 H(t)\phi_{2h+1}(t)
 =\prod_{j=h+1}^{2h+1}\phi_j(t).                   \tag{4.9}
\]

To make the factor bookkeeping unambiguous, set

\[
 I(t)=\prod_{j=h+2}^{2h}\phi_j(t),\qquad
 D(t)=I(t)\phi_{2h+1}(t)
     =\prod_{j=h+2}^{2h+1}\phi_j(t).               \tag{4.10}
\]

Ignoring only nonzero scalar row gauges, the three stages are

\[
\begin{array}{c|c|c}
 &\text{upper component}&\text{lower component}\\ \hline
\text{before the new update}&C_R(t)W(t)&C_R(t)d\\
\text{raw output after the update}
 &C_R(t)\phi_{2h+1}(t)&I(t)\phi_{2h+1}(t)L_{h+1}(t)\\
\text{after division by the common }D(t)
 &\phi_{h+1}(t)&L_{h+1}(t).
\end{array}                                        \tag{4.11}
\]

The middle lower entry follows by multiplying (4.7) by the physical
prefactor `C_R=phi_(h+1)I` in (3.11) of Note 1782: its
`phi_(h+1)` denominator cancels and the adjacent remainder supplies the
new `phi_(2h+1)`.  Equivalently, if one temporarily divides only by the
new node quadratic, the middle row becomes `(C_R,I L_(h+1))`; one then
divides by `I`, not by `D`, to obtain the last row.  The new node is never
divided twice.

The raw upper entry has degree `2h+2`, the sharp top-left bound at odd
stage `2h+1`; the raw lower entry has degree `2h+1`, the corresponding
sharp lower-left bound.  Hence there is neither an extra factor nor an
unaccounted residual polynomial, and both components have the claimed
next odd normal form.

## 5. Collisions and checker

For irrational positive `alpha`, none of the factors `m_j` vanishes, so
the proof applies directly.  At `alpha=1/j`, divide the explicit nodal
collision factor before passing to the limit.  Formula (1.3) remains
strictly positive and is the confluent normalized coefficient.

`tools/check-boundary-residue-two-atom-induction.py` verifies (2.5)--
(2.6), the valuation-gap divisibility ranges, and the telescoping residue
identity (4.2)--(4.6) at arbitrary checked depth.
