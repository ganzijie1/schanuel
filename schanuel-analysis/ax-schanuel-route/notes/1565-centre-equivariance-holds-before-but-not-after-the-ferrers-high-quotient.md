# Note 1565. Centre equivariance holds before, but not after, the Ferrers high quotient

Note 1564 isolated the identity

\[
                         J_k=B_kJ_1A_k                                      \tag{1.1}
\]

as the condition under which the cubic Newton--Andreief correction can be
paid once in a multicentre argument.  This note proves (1.1) for the complete
finite exponential-polynomial packet and locates the precise obstruction to
applying it to the correction of Notes 1558 and 1562.  The obstruction is
already present in degree two: the centre action does not descend to the
chosen Ferrers high quotient.  Thus (1.1) is not currently a theorem for
the global packet used there.

## 1. Exact finite shift packet

Fix a finite set of algebraic frequencies \(\lambda\ne0\), and let

\[
                    e_{d,\lambda}(t)=t^d\lambda^t,
                    \qquad 0\le d\le D.                              \tag{1.2}
\]

Here \(\lambda^t\) is only notation for the exponential solution with
logarithmic derivative \(z_\lambda\); all coefficient identities below are
polynomial identities in \(z_\lambda\).  Translation by \(c=k-1\) gives

\[
 e_{d,\lambda}(t+c)
 =\lambda^c\sum_{e=0}^d{d\choose e}c^{d-e}e_{e,\lambda}(t).          \tag{1.3}
\]

Let \(A_k\) be the block triangular matrix in (1.3).  If \(O_k\) denotes
any fixed finite prefix of ordinary or Hasse jets at \(t=k\), differentiation
commutes with translation and hence

\[
                              \boxed{O_k=O_1A_k}.                    \tag{1.4}
\]

For radial jets put \(R=t\,d/dt\).  The all-order identity

\[
 R^q=\sum_{\ell=0}^q
       \left\{\matrix{q\\\ell}\right\}t^\ell {d^\ell\over dt^\ell} \tag{1.5}
\]

defines a lower triangular frame \(C(k)\), with diagonal \(k^q\), between
ordinary and radial jets at every nonzero integer \(k\).  Therefore

\[
             \boxed{J_k=C(k)C(1)^{-1}J_1A_k}.                       \tag{1.6}
\]

This is the largest unconditional finite-packet version of (1.1) needed
for the centre-Krylov model of Notes 1316 and 1320.  It proves exact
transport of the complete sequence state space; it says nothing yet about
the selected Newton remainder quotient.

## 2. Heights of the finite transport

For the log-product frequencies

\[
                         \lambda=2^u3^v,qquad |u|,|v|\le L,          \tag{2.1}
\]

the entries of \(A_k\) are

\[
 \lambda^{k-1}{d\choose e}(k-1)^{d-e}.                              \tag{2.2}
\]

With the standard lattice sup norms, both \(A_k\) and its inverse obey

\[
 h_{\rm op}(A_k^{\pm1})
 \le 2L(k-1)\log6+D\log\max(2,k)+O(\log(DL+2)).                     \tag{2.3}
\]

The harmless factor two makes the estimate symmetric under negative
frequencies and inversion; no asymptotic sharpness is claimed.  From
\(\left\{\matrix q\\\ell\right\}\le q!\) and (1.5), for jets through
order \(T-1\),

\[
 h_{\rm op}\bigl((C(k)C(1)^{-1})^{\pm1}\bigr)
 \le T\log k+2\log(T!)+O(T).                                      \tag{2.4}
\]

Thus the centre frames cost \(O(T\log k+T\log T)\), while the shift on a
fixed frequency box costs \(O(Lk+D\log k)\).  These are centre costs, not
an additional copy of the Newton correction height.

If instead one uses the amplitude node \(\xi=k\beta\) of Notes 1314 and
1316, (2.2) contains \(((k-1)\beta)^{d-e}\).  Conditional on
\(\beta^2=\log2\log3\) being algebraic, (2.3) acquires the term
\(D h(\beta)\).  In the original additive coordinate
\(x_2-x_1\), however, the translation is
\((k-1)(\log3-\log2)\), which is not known to lie in the fixed number
field under that hypothesis.  Passing between these frames uses the
parameter \(s'=\log2/\beta\).  Consequently the square-root dilation proves
analytic conjugacy, but by itself does not give an adelically normed
fixed-number-field conjugacy of the original source lattice.

## 3. The Ferrers high quotient is not centre invariant

Use the exact square Ferrers evaluation matrix of Note 1509,

\[
 B_D((q,v),(s,j,i))
 =s^v{q!\over(q-i)!}j^{q-i},                                      \tag{3.1}
\]

and let \(G_c\) be additive translation on the source columns,

\[
 a^ix^{s-j}y^j\longmapsto
 (a+c)^ix^{s-j}y^j
 =\sum_{e\le i}{i\choose e}c^{i-e}a^ex^{s-j}y^j.                  \tag{3.2}
\]

In the Ferrers standard-monomial frame the same complete action is

\[
                              L_c=B_DG_cB_D^{-1}.                   \tag{3.3}
\]

Write

\[
 L_{D,T}=\langle K^qS^v:q+v<T\rangle,
 \qquad H_{D,T}=\langle K^qS^v:q+v\ge T\rangle.                   \tag{3.4}
\]

For the high projection to carry an induced centre action, its kernel
\(L_{D,T}\) must be invariant under \(L_c\).  It is not.  At the first
nonvacuous prescribed cutoff,

\[
 D=2,\qquad h=3,\qquad \tau_D=4,\qquad T=1,                       \tag{3.5}
\]

exact rational calculation gives

\[
 [K^0S^0]L_1
 = [K^0S^0]+[K^1S^0]+\tfrac12[K^2S^0]+\cdots .                    \tag{3.6}
\]

In particular, the coefficient from the low cell \((0,0)\) to the high
cell \((1,0)\) is exactly one.  Degree one has \(T=0\), so (3.5) is the
minimal counterexample for this prescribed family.  The same low-to-high
leakage occurs at \(D=5\), where the arithmetic prefix first becomes
nonvacuous, and it occurs separately for pure additive translation and
pure torus scaling.

Hence there is no map \(\bar L_c\) on the current high quotient satisfying

\[
                    \pi_HL_c=\bar L_c\pi_H.                         \tag{3.7}
\]

This is a structural obstruction, not a rank failure and not a finite-field
resonance.  The monic \(G_v\) theorem of Note 1525 proves that *Newton
reduction* preserves the low filtration.  It does not say that the
independent *centre action* (3.3) preserves it.

## 4. Consequence for the correction \(X_D\)

The multi-minor right inverse \(X_D\) of Notes 1558 and 1562 corrects the
map only after restriction to \(H_{D,T}\).  Equations (1.4)--(1.6) show
that the complete raw jet packet can use one transported correction.
Equation (3.7) shows that the same conclusion cannot be descended to the
present high-Ferrers packet by functoriality: the quotient on which \(X_D\)
lives is not a representation of centre translation.

This does **not** prove that every possible multicentre correction must be
different.  An ad hoc family of splittings could conceivably cancel the
low-to-high leakage.  What is now required is the stronger datum

\[
 \widetilde X_D:\text{a centre-stable complete filtered packet}
       \longrightarrow\text{source},                              \tag{4.1}
\]

whose high component is the old \(X_D\), together with a bound for the low
homotopy that restores (3.7).  Equivalently, one may replace (3.4) by a
centre-stable filtration and redo the normality and height theorems there.
Until one of these is proved, Note 1564's one-payment conclusion remains
conditional for the Schanuel construction.

No Schanuel conclusion, and not even the global packet identification of
Note 1557, follows from the finite conjugacy (1.6).

`tools/check-centre-equivariant-packet-boundary.py` verifies the symbolic
shift identity, the Stirling radial frame, the exact rational counterexample
at \(D=2\), and a regression of the leakage at \(D=5\).
