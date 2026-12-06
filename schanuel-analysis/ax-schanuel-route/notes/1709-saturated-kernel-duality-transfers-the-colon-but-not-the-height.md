# Note 1709. Saturated-kernel duality transfers the colon, but not the height

## 1. Exact module theorem

Let \(R=K[\Theta]\), let

\[
 A:R^M\longrightarrow R^N,
 \qquad \operatorname{rank}_{K(\Theta)}A=N,
 \qquad m=M-N,                                                \tag{1.1}
\]

and let \(C\in R^{M\times m}\) be a basis of the saturated kernel
\(\ker A\).  Put

\[
 \Delta_N(A)=\gcd\{\det A_B:|B|=N\}.                        \tag{1.2}
\]

For an appended row \(v\in R^{1\times M}\), put

\[
 \Delta_{N+1}(A;v)
 =\gcd\left\{
 \det\begin{pmatrix}A\\v\end{pmatrix}_J:|J|=N+1
 \right\}.                                                   \tag{1.3}
\]

Then exterior duality gives the exact ideal identity

\[
 \boxed{
 (\,(vC)_1,\ldots,(vC)_m\,)
 =\left(\frac{\Delta_{N+1}(A;v)}{\Delta_N(A)}\right).}       \tag{1.4}
\]

For a fixed chart \(B\), with complement \(E\), write
\(D_B=\det A_B\) and \(U=C_E\).  Then

\[
 \boxed{(\det U)=\left(\frac{D_B}{\Delta_N(A)}\right).}     \tag{1.5}
\]

Both formulas are invariant under replacing \(C\) by another saturated
kernel basis.  In particular, \(U\) is unimodular if and only if the chosen
chart minor itself generates the maximal-minor ideal.  A general fixed chart
does not have this property, and no Popov or basis change inside the kernel
can manufacture a polynomial right inverse for \(U\).

Formula (1.4) is the correct bridge from Note 1707's exterior argument to a
saturated short kernel family.  It also shows exactly what remains: construct
the saturated basis with controlled arithmetic height, then prove a short
Bezout certificate for its residual row.

## 2. Proof by Smith reduction

Over the PID \(R\), unimodular row and column operations put

\[
 PAQ=(S\;0),
 \qquad S=\operatorname{diag}(s_1,\ldots,s_N),
 \qquad s_1\mid\cdots\mid s_N.                              \tag{2.1}
\]

Thus

\[
 \Delta_N(A)=s_1\cdots s_N.                                 \tag{2.2}
\]

In these coordinates a saturated kernel basis is

\[
 C_0=\begin{pmatrix}0\\I_m\end{pmatrix},                   \tag{2.3}
\]

up to a unimodular basis change.  If \(vQ=(v_1\;v_2)\), the only nonzero
\((N+1)\)-minors of

\[
 \begin{pmatrix}S&0\\v_1&v_2\end{pmatrix}                 \tag{2.4}
\]

use all first \(N\) columns and one of the last \(m\) columns.  They are

\[
 \pm(s_1\cdots s_N)(v_2)_j.                                 \tag{2.5}
\]

This proves (1.4).  Complementary-minor duality between \((S\;0)\) and
\(C_0\), transported back by \(Q\), gives

\[
 \det C_E=\epsilon(B,E)\frac{\det A_B}{s_1\cdots s_N},      \tag{2.6}
\]

up to the determinant of the chosen kernel-basis change, which is a unit.
This proves (1.5).

The same proof works over \({\cal O}_K[\Theta]\) after localizing at every
height-one prime where the coefficient ring is a DVR.  Global integral
statements then require the usual class/denominator bookkeeping, but the
valuation identities remain exact.

## 3. Relation to the fixed-chart border family

For every outside column \(e\in E\), define the oriented fundamental border

\[
 G_e=D_Bv_e-v_B\operatorname{adj}(A_B)A_e.                   \tag{3.1}
\]

This is the bordered determinant with the base order fixed and \(e\) appended
last.  Since \(AC=0\), its free-coordinate block \(U=C_E\) satisfies

\[
 \boxed{G\,U=D_B(vC).}                                      \tag{3.2}
\]

Indeed, for any kernel column \(c\),
\(c_B=-A_B^{-1}A_Ec_E\), and multiplication by \(D_B\) gives (3.2).

This identity clarifies why a Bezout certificate for \(G\) need not transfer
to \(vC\).  Solving \(Ux=a\) for a fundamental-circuit selector \(a\)
requires \(a\in\operatorname{im}U\); by (1.5), the cokernel has determinant
\(D_B/\Delta_N(A)\) in general.  The correct direction is to work directly
with the saturated residual row \(vC\), whose gcd is already known from
(1.4), rather than trying to invert a nonprimitive chart transition.

For an overcomplete short kernel family \(C'=CX\), the free block is \(UX\)
and its residual row is \((vC)X\).  It preserves the full residual ideal only
when \(X\) generates the unit Fitting ideal, equivalently when the family
generates the saturated kernel module.  Individual short kernel vectors do
not imply this saturation.

## 4. Consequence of the active-set Casoratian

At every irreducible \(g\ne\Theta\), Note 1707 proves that the old exterior
vector and the augmented exterior vector are primitive after localization.
Equivalently,

\[
 \nu_g\Delta_N(A)=0,
 \qquad \nu_g\Delta_{N+1}(A;v)=0.                            \tag{4.1}
\]

Formula (1.4) therefore yields

\[
 \nu_g\gcd(vC)=0\qquad(g\ne\Theta)                          \tag{4.2}
\]

for **every** saturated kernel basis \(C\).  Hence its residual ideal has at
most an explicit common factor \(\Theta^a\).  At the actual selected point
\(\theta=b^\alpha>1\), this monomial is favourable for lower bounds.

This closes the unit-ideal/multiplicity issue after passing to a saturated
kernel basis.  It does not supply a height-controlled basis or a short
certificate.

## 5. A general height obstruction

No theorem for arbitrary matrices can bound a saturated kernel basis by the
largest input height only once.  Work already over \(\mathbf Z\).  Let
\(a_1,\ldots,a_N\) be pairwise coprime positive integers and take

\[
 A=\left(\operatorname{diag}(a_1,\ldots,a_N)\ \middle|\
          \mathbf1_N\right).                                  \tag{5.1}
\]

where the first \(N\) columns are diagonal and the last column consists of
ones.  Its primitive rank-one kernel is generated by

\[
 c=\left(-\frac L{a_1},\ldots,-\frac L{a_N},L\right)^t,
 \qquad L=\prod_{i=1}^Na_i.                                  \tag{5.2}
\]

The coordinates have gcd one, so every integral saturated kernel basis is
\(\pm c\).  If \(\log a_i\asymp B\), then

\[
 h(A)=O(B),qquad h(c)=\log L+O(1)=\Theta(NB).                \tag{5.3}
\]

The same is a projective-height obstruction over \(\mathbf Q[\Theta]\) with
constant entries.  Thus Smith, Popov, minimal approximant bases, and
fraction-free kernel algorithms cannot generically improve \(NB\) to
\(B+\operatorname{poly}(q)\).  Forney indices control polynomial degrees,
not this arithmetic denominator accumulation.

Any improvement for the economical Hermite matrix must exploit its orbit,
confluent, or displacement structure.

## 6. A sufficient short saturated-basis theorem

The remaining useful target can now be stated without reference to a chart.
Suppose one constructs a saturated kernel basis \(C\) such that

\[
 h(C)+\deg C\le H_C,                                         \tag{6.1}
\]

and, after removing the explicit common monomial from
\(r=vC=(r_1,\ldots,r_m)\), a certificate

\[
 \sum_{j=1}^mX_jr_j=d\ne0                                  \tag{6.2}
\]

with

\[
 \max_j(h(X_j)+\deg X_j)+h(d)\le H_X.                       \tag{6.3}
\]

Then \(c=CX\) is a genuine polynomial kernel vector and

\[
 vc=d
\]

up to the explicitly restored monomial.  Standard convolution inequalities
give

\[
 h(c)+\deg c
 \le H_C+H_X+O(\log(m(q+1))).                              \tag{6.4}
\]

Therefore the desired cancellation step follows from the concrete theorem

\[
 \boxed{H_C+H_X=O\bigl(B+q^2\log(q+2)\bigr).}                \tag{6.5}
\]

For the economical Hermite matrix, a plausible route is a normalized
minimal-approximant or Popov basis whose transition recurrence has bounded
displacement rank and charges the large coefficient height only in one
initial content.  Existing generic Popov/Bareiss bounds do not prove (6.5):
they permit the repeated-height accumulation exhibited by (5.1).

## 7. Status

The algebraic transition problem is now exact.

1. The free block of a saturated basis has immutable determinant
   \(D_B/\Delta_N(A)\), so a general fixed-chart right inverse is impossible.
2. The saturated residual gcd is exactly
   \(\Delta_{N+1}(A;v)/\Delta_N(A)\); Note 1707 reduces it to an explicit
   \(\Theta\)-power.
3. A general short saturated-basis theorem is false by (5.1)--(5.3).
4. The remaining Hermite-specific theorem is the combined height estimate
   (6.5), not another support or multiplicity statement.

`tools/check-saturated-kernel-duality.py` verifies complementary-minor
duality, the determinantal-divisor quotient, the fixed-chart identity (3.2),
and the rank-one height obstruction exactly.  The general results are the
Smith/exterior proofs above, not extrapolations from those checks.
