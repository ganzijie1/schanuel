# Note 2083. Ax--Schanuel classifies every dominant finite correspondence of exponential graphs as Kummer

## 1. Setup

Let
\[
 \mathcal C\subset G_n\times G_m
\]
be an irreducible algebraic correspondence defined over
\(\overline{\mathbf Q}\), finite and dominant over \(G_n\).  Suppose
\(\mathcal C\) contains an \(n\)-dimensional analytic branch
\[
 \mathcal A\subset\mathcal C\cap(\Gamma_n\times\Gamma_m) \tag{1.1}
\]
whose projection to \(\Gamma_n\) has generic rank \(n\).

Locally on \(\mathcal A\), write
\[
 (x,e^x;x',e^{x'}).
\]
Because \(\mathcal C\to G_n\) is finite, every coordinate of \(x'\) and
\(e^{x'}\) is algebraic over
\[
 K=\mathbf C(x_1,\ldots,x_n,e^{x_1},\ldots,e^{x_n}).  \tag{1.2}
\]
The functions \(x_1,\ldots,x_n\) are independent local coordinates, and
their exponentials are algebraically independent over \(\mathbf C(x)\).
Hence
\[
 \operatorname {trdeg}_{\mathbf C}
 \mathbf C(x,x',e^x,e^{x'})=2n.                       \tag{1.3}
\]
Equivalently, the analytic branch \(\mathcal A\) is Zariski dense in
\(\mathcal C_{\mathbf C}\): its closure maps dominantly to the Zariski-dense
exponential graph in \(G_n\), so it has dimension at least \(2n\), while
\(\dim\mathcal C=2n\).  This density is essential when constants are
descended in Section 3.

## 2. Differential Ax--Schanuel forces rational linearity

Let
\[
 \ell=\operatorname {ldim}_{\mathbf Q}
 \langle x_1,\ldots,x_n,x'_1,\ldots,x'_m\rangle/
 \mathbf C.                                           \tag{2.1}
\]
The differential rank of the complete tuple \((x,x')\) is \(n\), because
the \(x_i\) themselves are local coordinates.  Ax's differential theorem
gives
\[
 \operatorname {trdeg}_{\mathbf C}
 \mathbf C(x,x',e^x,e^{x'})
 \ge \ell+n.                                          \tag{2.2}
\]
Together with (1.3),
\[
                         \ell\le n.                    \tag{2.3}
\]
But \(x_1,\ldots,x_n\) are rationally independent modulo constants, so
\(\ell\ge n\).  Therefore \(\ell=n\), and every target additive coordinate
lies in their rational span modulo constants:
\[
 \boxed{x'=Qx+b,\qquad
 Q\in\operatorname {Mat}_{m,n}(\mathbf Q),\
 b\in\mathbf C^m.}                                    \tag{2.4}
\]

This is already a classification over \(\mathbf C\): no nonlinear finite
algebraic branch can carry an open family of exponential-graph points.

## 3. Arithmetic descent removes the affine constant

Choose a positive integer \(d\) clearing all denominators of \(Q\), and put
\[
 N=dQ\in\operatorname {Mat}_{m,n}(\mathbf Z).
\]
On the correspondence branch,
\[
                         dx'-Nx=db.                    \tag{3.1}
\]
The left side is an algebraic rational function on the irreducible
\(\overline{\mathbf Q}\)-variety \(\mathcal C\), constant on a dense
analytic branch.  It is therefore constant in the function field.  Since
the constant field of a geometrically integral variety over
\(\overline{\mathbf Q}\) is \(\overline{\mathbf Q}\),
\[
                         db\in\overline{\mathbf Q}^m.  \tag{3.2}
\]

Exponentiating (3.1) gives
\[
 (y')^d=e^{db}y^N.                                    \tag{3.3}
\]
The same constant-field argument, or the fact that both sides are
algebraic coordinates on \(\mathcal C\), gives
\[
                         e^{db}\in\overline{\mathbf Q}^{*m}. \tag{3.4}
\]
Hermite--Lindemann now forces
\[
                         db=0,\qquad e^{db}=1.         \tag{3.5}
\]
Thus
\[
 \boxed{dx'=Nx,\qquad (y')^d=y^N.}                    \tag{3.6}
\]

After allowing different denominators in different rows, (3.6) is exactly
a finite rational Kummer correspondence.

## 4. Classification theorem

### Theorem 4.1

Every finite dominant algebraic correspondence over
\(\overline{\mathbf Q}\) which carries an open \(n\)-dimensional analytic
family from \(\Gamma_n\) to \(\Gamma_m\) is, on that component, a rational
Kummer correspondence
\[
 x'=Qx,\qquad y'=y^Q                                  \tag{4.1}
\]
interpreted after finite root covers.

Theorem 2082 is the degree-one integral case.  The present theorem includes
all finite multivalued covers and shows that a Hecke-like correspondence on
the bare exponential group has no additional nonlinear freedom.

## 5. Exact boundary of the theorem

The hypothesis is deliberately an open analytic family.  A correspondence
may still:

1. meet \(\Gamma_n\times\Gamma_m\) only at isolated points;
2. acquire a graph-compatible branch only on a boundary divisor;
3. identify marked normal lines without mapping a neighborhood of the
   exponential graph;
4. live in a larger period or theta moduli space and specialize to an
   isolated exponential incidence.

These are precisely the exceptional-intersection mechanisms still under
investigation.  Ax--Schanuel cannot classify them by the dimension count
above because their analytic branch has rank zero or smaller than \(n\).

Consequently the search space is now sharply divided:

\[
\begin{array}{c|c}
\text{open graph-preserving map/correspondence}
&\text{integral or rational Kummer, fully classified}\\
\text{isolated or boundary marked correspondence}
&\text{possible source of a second excess conormal}
\end{array}                                           \tag{5.1}
\]

Any claimed nonlinear global Hecke, theta, symplectic, or spectral
correspondence must therefore exhibit where it leaves the hypotheses of
Theorem 4.1; otherwise it reduces to Kummer.
