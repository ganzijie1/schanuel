# Note 2006. Moving marked jets are formally constant, but the mark retains the full cylinder

## 1. Verdict

Let

\[
 G=\mathbf G_a^n\times\mathbf G_m^n,qquad
 P=(a,b),\quad b=e^a,qquad V_m=[m]V,quad P_m=[m]P.   \tag{1.1}
\]

Here \(V=\operatorname {Loc}_{\overline{\mathbf Q}}(P)\), so \(P\) is the
\(\overline{\mathbf Q}\)-generic point of the irreducible variety \(V\).

In centred formal-group logarithm coordinates, the map ([m]) is exactly
scalar multiplication by (m).  After dividing the target coordinates by
(m), not merely the tangent space or a fixed (k)-jet but the complete
embedded formal germ satisfies

\[
 \boxed{\operatorname{Norm}_m(\widehat{V_m}_{P_m})
       =\widehat V_P.}                                 \tag{1.2}
\]

This constancy does not compress the marked points.  The normalization uses
the moving centre (P_m) and the externally supplied integer (m); there is
no algebraic power map with a variable exponent over a finite-type parameter
line.  In the finite-type marked jet bundle, forgetting the jet shape still
projects the normalized marked jet to (P_m).

More strongly, in the absence of a period character, the marked points of
**every infinite subsequence** have closure

\[
 \boxed{A_a\times\mathbf G_m^n,}                      \tag{1.3}
\]

of dimension (n+1+\rho), where

\[
 \rho=\operatorname {trdeg}_{\overline{\mathbf Q}}[a].
\]

Therefore moving normalized jets cannot construct the dimension-(n)
marked-envelope compression (MEC) of Note 2005.  In fact MEC itself implies
a period character and hence ACE.  It is not a surviving route to G4.

## 2. Exact formal-germ invariance

Use centred coordinates at (P)

\[
 u_i=X_i-a_i,\qquad v_i=\log(Y_i/b_i),                \tag{2.1}
\]

and at (P_m=(ma,b^m))

\[
 U_i=X_i-ma_i,\qquad V_i=\log(Y_i/b_i^m).             \tag{2.2}
\]

These are formal coordinates over (mathbf C).  At every fixed jet order,
the truncated logarithm and exponential have rational coefficients, so they
also give algebraic coordinate changes on the finite jet bundle.

The local homomorphism induced by ([m]) is

\[
 U_i\longmapsto m u_i,qquad
 V_i\longmapsto
 \log\left((Y_i/b_i)^m\right)=m v_i.                 \tag{2.3}
\]

Let (I\subset\mathbf C[[u,v]]) be the completed ideal of (V) at (P).
Since (m\ne0), (2.3) is a formal automorphism.  If

\[
 \widetilde U_i=U_i/m,qquad \widetilde V_i=V_i/m,    \tag{2.4}
\]

then the completed ideal of (V_m), expressed in
((\widetilde U,\widetilde V)), is exactly (I).  Reducing modulo the
((k+1))-st power of the maximal ideal proves (1.2) for every embedded
(k)-jet, without a smoothness assumption.

Genericity controls the other preimages of \(P_m\). Such a preimage has the
form \((a,\zeta b)\), with \(\zeta\in\mu_m^n\). If it lies on \(V\) at the
generic point, then \(\zeta V=V\), so \(\zeta\) belongs to the vertical
stabilizer. Its local image is the same as the branch at \(P\), because
\([m]\circ\zeta=[m]\). Thus no extra local branch changes the reduced
embedded image germ. At a nongeneric special point this conclusion need not
hold.

For a graph (v=c_1u+c_2u^2+c_3u^3+\cdots), the unnormalized image is

\[
 V=c_1U+{c_2\over m}U^2+{c_3\over m^2}U^3+\cdots.    \tag{2.5}
\]

Thus ordinary higher fundamental coefficients move.  Multiplying the
degree-(r) coefficient by (m^{r-1}), or equivalently using (2.4), returns
the original coefficient.  “The jets are constant” is true only with this
precise weighted normalization.

## 3. The finite-type marked jet space

Fix (k) and one embedded-jet Hilbert function.  Translation in the group,
followed by the truncated formal logarithm, identifies the corresponding
marked jet parameter space with

\[
 \mathscr J_k\simeq G\times H_k,                      \tag{3.1}
\]

where (H_k) is a finite-type Grassmannian stratum parametrizing ideals in

\[
 \overline{\mathbf Q}[u,v]/(u,v)^{k+1}.               \tag{3.2}
\]

After the external normalization (2.4), the moving jet points have the form

\[
 \xi_m=(P_m,h),\qquad h=j_P^kV\in H_k(\mathbf C).     \tag{3.3}
\]

Let (Z_k) be their (overline{\mathbf Q})-Zariski closure.  The marked
projection gives

\[
 \overline{\{P_m:m\in M\}}^{\rm Zar}
 \subseteq\overline{\pi_G(Z_k)},qquad
 \dim Z_k\ge\dim\overline{\{P_m:m\in M\}}.           \tag{3.4}
\]

Forgetting the mark may make the shape constant, but then it forgets the
points that MEC must contain.  Retaining the mark preserves the entire orbit
closure.  No finite-order choice of (k) changes (3.4).

### Proposition 3.1 (low-dimensional marked incidence is already MEC)

Suppose a closed \(\overline{\mathbf Q}\)-subvariety

\[
 Z\subset\mathscr J_k,\qquad \dim Z\le n,              \tag{3.5}
\]

contains \(\xi_m\) for infinitely many \(m\). Then

\[
 W=\overline{\pi_G(Z)}
\]

has dimension at most \(n\) and contains the corresponding \(P_m\). This is
the absolute marked-envelope form of MEC. If \(\dim W\le n-1\), the constant
family over any curve is an MEC family. If \(\dim W=n\), choose a
nonconstant rational function on each relevant component of \(W\), resolve
its graph over \(\mathbf P^1\), and retain an infinite marked subsequence in
its domain. Its fibres have dimension at most \(n-1\), giving MEC.

Conversely, the total incidence
\(\mathcal E\subset C\times G=C\times\mathscr J_0\) in MEC has dimension at
most \(n\): it is precisely a low-dimensional order-zero marked incidence.
Requiring the actual normalized \(k\)-jets for \(k\ge1\) is stronger, but
its projection supplies no weaker conclusion. Thus higher marked jets do
not create an intermediate notion between MEC and the point-orbit
envelope.

The same conclusion holds for compatible all-order jets: their inverse
limit can remember the formal germ, but an inverse limit is not a new
finite-type incidence and its projection still contains every (P_m).

## 4. Every infinite nonperiodic subsequence recovers the cylinder

Assume

\[
 (u-v)\cdot a\notin2\pi i\mathbf Q
 \quad\text{for all distinct }u,v\in\mathbf Z^n.      \tag{4.1}
\]

Let (M\subset\mathbf Z_{>0}) be infinite and let (Z_M) be the
(overline{\mathbf Q})-closure of \(\{P_m:m\in M\}\).  Choose finitely
many Laurent-polynomial generators (F_1,\ldots,F_r) of (I(Z_M)).  Each
sequence

\[
 F_i(ma,b^m)                                           \tag{4.2}
\]

is a generalized power sum.  Skolem--Mahler--Lech says its zero set is a
finite union of arithmetic progressions and a finite set.  The common zero
set of all (F_i) contains the infinite set (M), so it contains one
infinite progression (r+q\mathbf Z_{\ge0}).

On that progression the toric bases are ((b^u)^q).  Condition (4.1)
remains true after multiplying exponents by (q).  The polynomial--
exponential independence argument of Note 1799 therefore gives

\[
 \overline{\{P_{r+q\ell}:\ell\ge0\}}^{\rm Zar}
 =A_a\times\mathbf G_m^n.                             \tag{4.3}
\]

The right side contains every (P_m) and is contained in (Z_M) by the
progression construction.  Hence equality holds:

\[
 \boxed{Z_M=A_a\times\mathbf G_m^n,
 \quad\dim Z_M=n+1+\rho.}                             \tag{4.4}
\]

Combining (3.4) and (4.4) shows that every finite-type marked-jet incidence
containing an infinite normalized jet subsequence has dimension at least
(n+1+\rho) in the nonperiodic branch.

## 5. The radial model resolves, but does not shrink, the cylinder

For the radial exponential germ

\[
 t\longmapsto(ta,e^{ta}),                             \tag{5.1}
\]

the normalized logarithmic tangent is the line spanned by ((a,a)), and
all higher logarithmic derivatives vanish.  Remembering its projective
additive direction (z=[a]) produces the incidence

\[
 x_i z_j-x_j z_i=0\qquad(1\le i,j\le n).              \tag{5.2}
\]

Over the (overline{\mathbf Q})-locus of (z=[a]), its base image is
exactly (A_a\times\mathbf G_m^n).  Its dimension is still

\[
 \rho+1+n=n+1+\rho.                                  \tag{5.3}
\]

Thus the moving tangent may resolve the direction of the additive cylinder;
it does not supply a toric cut or a dimension drop.

## 6. MEC is already a period-character criterion

Suppose MEC of Note 2005 holds: a curve (C) and a closed

\[
 \mathcal E\subset C\times G
\]

with fibres of dimension at most (n-1) contain (P_m) in their fibres for
infinitely many (m).  The closure (W) of the image of \(\mathcal E\) in
(G) has

\[
 \dim W\le n.                                         \tag{6.1}
\]

If (4.1) held, (4.4) would force

\[
 n+1+\rho\le\dim W\le n,                             \tag{6.2}
\]

which is impossible.  Therefore there are distinct (u,v\) with

\[
 (u-v)\cdot a\in2\pi i\mathbf Q.                     \tag{6.3}
\]

After multiplication by a denominator, this yields a nonzero integral
character (w\) with (e^{w\cdot a}=1\), which is ACE.

Hence

\[
 \boxed{\text{MEC}\Longrightarrow\text{period character}\Longrightarrow
 \text{ACE}.}                                         \tag{6.4}
\]

The weaker conclusion “period character or G4” in Note 2005 is valid but
not sharp.  MEC cannot serve as an independent route to G4 in the
no-character branch.

## 7. Final boundary

Moving marked jets provide an exact functorial identity, not arithmetic
compression:

\[
\begin{array}{c|c}
\text{forget the mark}&\text{constant normalized formal germ, no envelope}\\
\hline
\text{retain the mark}&\text{full }A_a\times\mathbf G_m^n\text{ projection}\\
\hline
\text{force total dimension}\le n&\text{period character / ACE already}
\end{array}
\]

A useful jet theorem would therefore need genuinely new arithmetic data:
for example, a low-height \(\overline{\mathbf Q}\)-specialization of the
transcendental jet shape that also imposes a toric equation.  Formal
normalization, finite-order incidence, and compatibility of all orders do
not provide it.

Run

    python tools/check-note2006-moving-marked-jets.py

for the truncated logarithm identity, weighted graph jets, and the additive
direction incidence.
