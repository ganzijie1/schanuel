# Note 2085. The rank-one boundary parameter has a forced nonzero excess coefficient

## 1. Residual forms in the rank-one normal form

Take the dense-source branch of Note 2084.  After clearing finite Kummer
denominators, its additive normal form is
\[
 x'=Qx+q\,t+b,                                       \tag{1.1}
\]
where \(Q\) and \(q\) are rational and \(q\ne0\) in the genuinely
non-Kummer case.  Introduce the toric coordinate \(z=e^t\), and put
\[
 \omega=d\log y-dx,\qquad
 \omega'=d\log y'-dx',\qquad
 \theta=d\log z-dt.                                  \tag{1.2}
\]
The toric Kummer equations give the exact residual identity
\[
 \boxed{\omega'=Q\omega+q\,\theta.}                  \tag{1.3}
\]
The affine constant \(b\) disappears after differentiation.

## 2. Pullback of the target excess line

Let
\[
 \eta'=(\lambda')^t\omega'
\]
generate the target logarithmic excess line.  Pulling it back through
(1.3) gives
\[
\boxed{
 \eta'=(Q^t\lambda')^t\omega
       +((\lambda')^tq)\,\theta.}                    \tag{2.1}
\]
Thus the coefficient of the only new logarithm direction is the scalar
\[
                         c=(\lambda')^tq.             \tag{2.2}
\]

If the target is itself a minimal defect-one locus, Note 2076 applies:
\[
 (\lambda')^tk\ne0
 \quad\text{for every }0\ne k\in\mathbf Q^m.          \tag{2.3}
\]
Since \(q\ne0\) is rational,
\[
 \boxed{c\ne0.}                                      \tag{2.4}
\]
No choice of a genuinely new rank-one direction can make its excess
coefficient vanish.

## 3. The second-excess wedge

Let \(E\) be the source conormal space at the marked specialization, and
let
\[
 L=\langle\eta\rangle
 =E\cap\operatorname {Ann}(\mathcal D)
\]
be its unique excess line.  Suppose the marked correspondence identifies
the old source contribution in (2.1) modulo \(L\), so that for some scalar
\(a\)
\[
 \eta'=a\eta+c\,\theta_E,                             \tag{3.1}
\]
where \(\theta_E\in E\) is the specialized auxiliary residual.
Then
\[
 \boxed{\eta\wedge\eta'
       =c\,\eta\wedge\theta_E.}                       \tag{3.2}
\]
Because \(c\ne0\),
\[
 \eta'\text{ is independent of }\eta
 \quad\Longleftrightarrow\quad
 [\theta_E]\ne0\text{ in }E/L.                        \tag{3.3}
\]

If the correspondence also makes \(\eta'\) annihilate the source
exponential distribution, independence gives
\[
 \dim(E\cap\operatorname {Ann}\mathcal D)\ge2.
\]
Equivalently the distribution-to-normal matrix loses rank.  Note 1368 then
produces a positive-dimensional exponential germ through the selected
point, contradicting minimal-counterexample isolation.

## 4. Exact cancellation alternative

The only possible escape is
\[
 \boxed{\theta_E\in L.}                               \tag{4.1}
\]
This says that the new logarithm residual collapses exactly onto the old
excess direction under boundary specialization.  It is the full-locus
version of the Kodaira--Spencer cancellation in Note 2069.

The alternatives are therefore exhaustive:
\[
\begin{array}{ccl}
[\theta_E]\ne0\text{ in }E/L
&\Longrightarrow&\text{second excess line and contradiction},\\
[\theta_E]=0
&\Longrightarrow&\text{exact rank-one boundary cancellation}.
\end{array}                                           \tag{4.2}
\]

Unlike a general determinant condition, the coefficient multiplying this
test is already proved nonzero by rational projection minimality.

## 5. Sharpened marked-correspondence target

To close the Ax--Schanuel route through a corank-one family, it is now enough
to construct a marked boundary correspondence satisfying:

1. the rank-one normal form of Note 2084 has \(q\ne0\);
2. the target excess generator is identified with a source conormal
   generator;
3. the primitive auxiliary residual \(\theta=d\log z-dt\) has nonzero class
   in \(E/L\).

Condition 1 automatically makes its coefficient nonzero.  Conditions 2--3
then force the second excess covector.  Standard split suspensions fail
Condition 3 because their Kodaira--Spencer class identifies \(\theta_E\)
with the old excess line.  A successful theta, degeneration, or exceptional
intersection construction must specifically prevent that collapse.

