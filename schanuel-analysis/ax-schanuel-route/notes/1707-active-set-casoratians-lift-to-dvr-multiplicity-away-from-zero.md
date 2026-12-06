# Note 1707. Active-set Casoratians lift to DVR multiplicity away from zero

## 1. The local theorem

Let \({\cal O}=K[[u]]\), with fraction field \({\cal K}\), and let

\[
 C=(A_B\;A_E)\in{\cal O}^{N\times M},\qquad
 v=(v_B\;v_E)\in{\cal O}^{1\times M}.                        \tag{1.1}
\]

Assume \(D_0=\det A_B\ne0\), and put \(d=\nu(D_0)\).  For every
outside column \(e\), define

\[
 G_e=\det\begin{pmatrix}A_B&A_e\\v_B&v_e\end{pmatrix}.       \tag{1.2}
\]

The following DVR statement supplies the multiplicity upgrade missing from
the radical argument of Note 1706.

**Saturated-row lemma.**  If

\[
 \operatorname{rank}\bar C=N,
 \qquad
 \operatorname{rank}\begin{pmatrix}\bar C\\\bar v\end{pmatrix}=N+1,
                                                                    \tag{1.3}
\]

then

\[
 \boxed{\min_{e\in E}\nu(G_e)\le\nu(D_0).}                 \tag{1.4}
\]

This holds for an arbitrary base \(B\), even when its specialization is
singular.  The first rank condition concerns the *whole* column set, not the
chosen chart.

Apply this with \(u=\Theta-\tau\) to the complete economical grid

\[
 \beta_{ij}=i+j\alpha,\qquad0\le i,j<r,                      \tag{1.5}
\]

and old rows

\[
 C_{(n,t),(i,j)}=\beta_{ij}^{\,t}b^{in}\Theta^{jn},
 \qquad0\le t<q_n,quad N=\sum_{n=0}^{S-1}q_n.              \tag{1.6}
\]

Let \(v\) be the first new jet \((a,q_a)\) at any node.  If

\[
 \tau\ne0,qquad r(r-S+1)>N,                                \tag{1.7}
\]

then the active-set Casoratian proves both ranks in (1.3).  Therefore, for
every nonsingular polynomial chart determinant \(D_0\),

\[
 \boxed{
 \min_e\nu_{\Theta-\tau}(G_e)
 \le\nu_{\Theta-\tau}(D_0),\qquad \tau\ne0.}                \tag{1.8}
\]

Thus the nonzero-support theorem of Note 1706 does lift to full DVR
multiplicity.  No multilevel Casoratian is needed after the two rank
statements are recognized as saturation data.

## 2. Exterior incidence gives the shortest proof

Let the old rows have exterior product

\[
 w\in\bigwedge^N{\cal O}^M,
 \qquad h=w\wedge v\in\bigwedge^{N+1}{\cal O}^M.             \tag{2.1}
\]

Their coordinates are precisely the minors
\(w_B=D_B\) and \(h_{B\cup e}=\pm G_e\).  Since the second rank condition
in (1.3) says \(\bar h\ne0\), choose an ordered \((N+1)\)-set \(C\) with
\(h_C\) a unit.  The exterior incidence relation is

\[
 \boxed{
 w_Bh_C=
 \sum_{e\in C\setminus B}\epsilon(B,C;e),
 h_{B\cup e}w_{C\setminus e}.}                              \tag{2.2}
\]

For increasingly ordered indices one valid sign convention is

\[
 \epsilon(B,C;e)=(-1)^{N+#\{c\in C:c<e\}+
                              \#\{b\in B:b>e\}}.             \tag{2.3}
\]

Identity (2.2) follows by expanding \(h=w\wedge v\) in the coordinates of
\(v\); all coefficients of \(v_j\) are ordinary Pluecker relations for the
decomposable vector \(w\).  Equivalently it is the Laplace identity for a
matrix containing the \(N\) old rows and the appended row.

Now \(\nu(w_Bh_C)=\nu(D_B)=d\).  If every fixed-\(B\) border had valuation
at least \(d+1\), every term on the right of (2.2) would have valuation at
least \(d+1\), because all \(w_{C\setminus e}\) are integral.  This is
impossible in a DVR.  Hence (1.4).

This proof actually needs only primitivity of the augmented exterior vector
\(h\).  The active-set Casoratian proves that primitivity directly.  The old
row primitivity is nevertheless useful in the Laurent interpretation below
and follows from the old-row Casoratian.

## 3. Laurent interpretation of the same lemma

Over \({\cal K}\), put

\[
 \lambda=v_BA_B^{-1}.                                       \tag{3.1}
\]

For an outside column, the Schur-complement identity gives, up to the fixed
column-order sign,

\[
 v_e-\lambda A_e=\frac{G_e}{D_0}.                            \tag{3.2}
\]

On the base columns, \(v_B-\lambda A_B=0\).  Suppose contrary to (1.4)
that every \(G_e\) has valuation at least \(d+1\).  Then

\[
 v-\lambda C\in u{\cal O}^{1\times M}.                      \tag{3.3}
\]

It remains to justify reduction modulo \(u\), since \(\lambda\) was defined
over the fraction field.  Expand

\[
 \lambda=\sum_{h\ge-h_0}\lambda_hu^h.                       \tag{3.4}
\]

If \(h_0>0\), (2.3) says \(\lambda C\) is integral.  Its leading negative
coefficient therefore gives

\[
 \lambda_{-h_0}\bar C=0.                                    \tag{3.5}
\]

The first rank condition in (1.3) forces
\(\lambda_{-h_0}=0\), a contradiction.  Hence \(\lambda\in{cal O}^{1\times
N}\).  Reducing (2.3) modulo \(u\) now yields

\[
 \bar v=\bar\lambda\bar C,                                  \tag{3.6}
\]

contradicting the second rank condition.  This proves (1.4).

In Smith language, \(\operatorname{rank}\bar C=N\) says that the old full
row lattice is saturated: all its row Smith exponents are zero.  The Laurent
principal part in (2.4) has nowhere to hide.  This is exactly the Smith datum
which a radical common-zero argument does not record.

## 4. Why the active-set Casoratian supplies both ranks

Specialize (1.6) at \(\Theta=\tau\ne0\).  A left relation among the old rows
is an identity on the complete grid

\[
 \sum_{n\in A}b^{in}\tau^{jn}P_n(i+j\alpha)=0,              \tag{3.1}
\]

where \(A\) is the active node set, \(s=|A|\le S\), and
\(\deg P_n<q_n\).  The active Casoratian

\[
 W_A(z)=\det\bigl(b^{kn}P_n(z+k)\bigr)_{0\le k<s,n\in A}    \tag{3.2}
\]

has nonzero leading coefficient

\[
 \left(\prod_{n\in A}\operatorname{lc}P_n\right)
 \prod_{n<m\in A}(b^m-b^n),                                \tag{3.3}
\]

degree at most \(N-s\), and the
\(r(r-s+1)\) distinct roots \(i+j\alpha\).  Condition (1.7) makes the root
count larger than the degree.  Hence no old-row relation exists and
\(\operatorname{rank}\bar C=N\).

If the appended edge row lies in the old row span, the same identity has
\(\deg P_a\le q_a\), with its top coefficient fixed and nonzero, while all
other degree bounds remain strict.  The Casoratian now has degree at most
\(N\), the same nonzero leading coefficient, and still more than \(N\)
roots.  This proves the augmented rank condition.

The use of \(\tau\ne0\) is structural.  It ensures that the null vector from
the \(s\) horizontal shifts retains every active component.  At
\(\tau=0\), whole node blocks can disappear on all \(j>0\) columns.

## 5. The statement is false at \(\Theta=0\)

The exceptional component from Note 1706 is already a multiplicity
counterexample with the actual exponent-grid structure.  Take \(S=2\),

\[
 q_0=1,\qquad q_1=r,\qquad \alpha>r\text{ irrational},       \tag{4.1}
\]

and use the lowest \(N=r+1\) frequencies.  They are

\[
 (0,0),(1,0),\ldots,(r-1,0),(0,1).                          \tag{4.2}
\]

At \(\Theta=0\), the node-one rows on the \(j=0\) columns form a weighted
Vandermonde matrix, while the node-zero constant row pivots on \((0,1)\).
Therefore

\[
 D_0(0)\ne0,qquad \nu_\Theta(D_0)=0.                        \tag{4.3}
\]

Append the node-one jet of order \(r\).  Its values on the \(r\) columns
\((i,0)\) interpolate from the old orders \(0,ldots,r-1\), and every
outside column has \(j>0\), hence vanishes at \(\Theta=0\) on the node-one
block.  Thus

\[
 G_e(0)=0\quad\hbox{for every }e\notin B,qquad
 \min_e\nu_\Theta(G_e)\ge1>0=\nu_\Theta(D_0).               \tag{4.4}
\]

So (1.8) cannot be extended uniformly to \(\tau=0\).  This is not an
arbitrary matrix counterexample; it uses the complete two-dimensional
economical frequency grid and the actual orbit-Hermite row formula.

## 6. The remaining \(\Theta\)-power is explicit at the selected point

Apply (1.8) to every irreducible \(g\ne\Theta\).  If
\(\gamma=\gcd_eG_e\), all nonmonomial prime multiplicities in \(\gamma\)
are bounded by their multiplicities in \(D_0\).  After cancelling the legal
common chart content, the only possible residual common factor is therefore

\[
 \Theta^m.                                                    \tag{6.1}
\]

Note 1691's warning remains correct for an unknown common polynomial: one
cannot divide it away without controlling its selected value.  The known
monomial (6.1) is different.  At the actual selected point

\[
 \theta=b^\alpha>1,
\]

one has \(|\theta^m|\ge1\), so it is favourable in every lower bound and may
be separated with no loss.  More generally, for fixed \(\theta>0\), it has
the exact visible cost

\[
 -\log\min(1,|\theta|^m)=m\log^+(1/|\theta|).                \tag{6.2}
\]

A completely unconditional degree bound is

\[
 m\le\max_e\deg_\Theta G_e
 \le(N+1)(S-1)(r-1)=O_S(Nr).                                \tag{6.3}
\]

This crude bound is not small enough for the target ledger when
\(|\theta|<1\) and \(r\asymp\sqrt N\).  No such charge occurs in the actual
normalization \(b>1,\alpha>0\).  A route allowing \(|\theta|<1\) would need
either inversion of the parameter or the sharper zero-component Smith
analysis below; it should not silently declare \(\Theta^m\) free.

## 7. Colon closure is not yet short auxiliary-vector closure

The multiplicity theorem closes the fixed-chart colon support away from
\(\Theta=0\).  It does not by itself produce a Siegel-short auxiliary vector.
The distinction is module-theoretic.

For each outside column \(e\), the polynomial fundamental circuit is

\[
 z^{(e)}_e=D_0,
 \qquad z^{(e)}_B=-\operatorname{adj}(A_B)A_e,                \tag{7.1}
\]

with all other free coordinates zero, and

\[
 vz^{(e)}=\pm G_e.                                           \tag{7.2}
\]

Even if a short Bezout identity \(\sum_eA_eG_e=d\) is known, the resulting
kernel vector

\[
 z=\sum_eA_ez^{(e)}                                         \tag{7.3}
\]

still contains the entries of \(\operatorname{adj}(A_B)A_E\) and \(D_0A_e\).
The coefficient height of the \(A_e\) and of the residuals \(G_e\) does not
bound the height of (7.3).  Dividing the residuals by legal common content
also does not justify dividing every coordinate of (7.1) by that content.

This differs from Note 1689's starting point.  There one first assumes an
explicitly constructed short symbolic-kernel family

\[
 c^{(1)},\ldots,c^{(s)}.                                     \tag{7.4}
\]

Let \(U\in R^{E\times s}\) be its matrix of free coordinates.  Its residual
row is

\[
 (D_0vc^{(1)},\ldots,D_0vc^{(s)})=G\,U,                     \tag{7.5}
\]

up to the common orientation convention.  Thus its residual ideal is a
subideal of the fundamental-circuit ideal.  The latter being the unit ideal
does not imply that the former is the unit ideal.  For example,

\[
 G=(1,0),\qquad U=\begin{pmatrix}u&0\\0&1\end{pmatrix}       \tag{7.6}
\]

has \((G_1,G_2)=(1)\), but the residuals of the displayed submodule generate
only \((u)\).

To transfer a fundamental-circuit Bezout selector back to the short family,
one needs a **saturated short-module transition theorem**: the free-coordinate
matrix \(U\) must have a polynomial right inverse on the required selector
(or unit maximal-minor ideal), and that inverse must have additive height
\(O(B+q^2\log q)\).  Equivalently, one needs a short, height-controlled basis
of the saturated kernel module, not merely short individual kernel vectors.

Therefore Note 1707 closes non-\(\Theta\) gcd multiplicities for the fixed
fundamental-circuit border family.  It does not close the final cancellation
or height step of Notes 1689 and 1703.

## 8. What remains at zero for balanced shapes

For balanced large-jet shapes, the old full matrix at \(\Theta=0\) is not
row-saturated: all node-\(n\ge1\) rows are supported on only the \(r\)
columns with \(j=0\).  The principal-part coefficient
\(\lambda_{-h_0}\) in (2.5) can therefore lie in a genuine left kernel.
Root counting cannot remove it.

The missing datum is the filtered Smith position of the appended row relative
to the old full-grid row lattice.  Concretely one needs Smith bases for

\[
 C(\Theta)\sim
 \bigl(\operatorname{diag}(Theta^{\sigma_1},\ldots,
 \Theta^{\sigma_N})\;0\bigr)                                \tag{5.1}
\]

together with the coordinates of \(v\) in the corresponding saturated row
basis.  The desired fixed-chart inequality is equivalent to saying that the
Schur residual cannot gain one more \(\Theta\) than \(D_0\).  Neither the
rank profile at zero nor the nonzero-specialization Casoratian determines
these relative Smith coordinates.

Thus the result is complete away from zero, false at zero for arbitrary
Ferrers shapes, and still a genuine local Smith problem at zero for the
balanced shapes used in the main route.

## 9. Checks

`tools/check-active-set-dvr-multiplicity.py` verifies an exact saturated-row
DVR example with a singular chart, checks the Casoratian leading coefficient,
and constructs the \(S=2\), \(q=(1,r)\) economical-grid counterexample over
\(\mathbf Q(\sqrt{17})[\Theta]\).  The checker confirms
\(\nu(D_0)=0\), every outside border is divisible by \(\Theta\), and at least
one border is nonzero.  The general statements are proved above, not inferred
from the finite instance.
