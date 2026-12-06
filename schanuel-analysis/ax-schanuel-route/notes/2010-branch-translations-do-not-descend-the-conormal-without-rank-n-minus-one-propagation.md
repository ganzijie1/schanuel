# Note 2010. Branch translations do not descend the conormal without rank-\(n-1\) propagation

## 1. Verdict

In Note 2008 let
\[
 F\in\overline{\mathbf Q}[X_1,\ldots,X_n],\quad B=Z(F),\quad
 F(a)=0,\quad e^a=\beta\in(\overline{\mathbf Q}^*)^n, \tag{1.1}
\]
where \(a\) is the generic point of the irreducible hypersurface \(B\).
The other logarithm branches are \(a+2\pi i k\), \(k\in\mathbf Z^n\).
Branch ambiguity says only
\[
 e^{a+2\pi i k}=\beta;                                \tag{1.2}
\]
it does not say
\[
 F(a+2\pi i k)=0.                                     \tag{1.3}
\]
Thus one generally cannot evaluate the Gauss map of \(B\) at the other
branches.

The exact threshold is: propagation on a rank-\(r\) period lattice gives
\(r\) rational tangent directions; ranks below \(n-1\) leave
positive-dimensional conormal ambiguity; rank \(n-1\) forces a
rational-normal affine hyperplane and DLL; rank \(n\) forces \(F=0\).

## 2. Explicit failure

Let \(\tau\) be transcendental over \(\overline{\mathbf Q}\) and take
\[
 F(X_1,X_2)=X_2-X_1^2,\qquad a=(\tau,\tau^2).          \tag{2.1}
\]
Then \(F(a)=0\), the coordinates of \(a\) are \(\mathbf Q\)-linearly
independent, and
\[
 \nabla F(a)=(-2\tau,1).                              \tag{2.2}
\]
The Gauss map \((x,x^2)\mapsto[-2x:1]\) is nonconstant. Moreover,
\[
\begin{aligned}
 F(a+2\pi i k)
 &=\tau^2+2\pi i k_2-(\tau+2\pi i k_1)^2\\
 &=2\pi i(k_2-2k_1\tau)+4\pi^2k_1^2.                 \tag{2.3}
\end{aligned}
\]
For \(k=(0,1)\), this is nonzero.

This refutes the proposed algebraic-geometric inference; it is not a
counterexample to logarithmic Schanuel, since it does not assert that
\(e^\tau,e^{\tau^2}\) are algebraic. An actual pure-log defect-one example
would itself resolve the open residue.

Translating the equation does not descend anything. The polynomial
\[
 F_k(X)=F(X-2\pi i k)                                 \tag{2.4}
\]
vanishes at \(a+2\pi i k\) and has
\(\nabla F_k(a+2\pi i k)=\nabla F(a)\), but is defined over
\(\overline{\mathbf Q}(\pi i)\), not generally over
\(\overline{\mathbf Q}\). It transports the original conormal.

## 3. Lattice-grid propagation theorem

Let \(L\subset\mathbf Z^n\) have rank \(r\), and put
\(L_{\mathbf C}=\operatorname {Span}_{\mathbf C}L\).

### Theorem 3.1

If
\[
 F(a+2\pi i\ell)=0\qquad(\ell\in L),                  \tag{3.1}
\]
then
\[
 a+L_{\mathbf C}\subseteq B,\quad
 L_{\mathbf C}\subseteq T_aB,\quad
 \nabla F(a)\in L_{\mathbf C}^{\perp}.                \tag{3.2}
\]

Choose a basis \(\ell_1,\ldots,\ell_r\) and restrict
\[
 G(T)=F\!\left(a+2\pi i\sum_{\nu=1}^rT_\nu\ell_\nu\right). \tag{3.3}
\]
This polynomial vanishes on \(\mathbf Z^r\). Repeated univariate
interpolation gives \(G=0\), proving the affine-plane containment.
Differentiation proves the tangent and conormal statements. It is enough
to assume vanishing on any Zariski-dense subset of \(L_{\mathbf C}\).

## 4. Sharp rank threshold

The annihilator in (3.2) has dimension \(n-r\). For \(r<n-1\), its
projectivization has positive dimension and no conormal line is determined.

For \(r=n-1\), the irreducible hypersurface \(B\) contains the affine
\((n-1)\)-plane \(a+L_{\mathbf C}\). Equality of dimensions gives
\[
 B=a+L_{\mathbf C}.                                   \tag{4.1}
\]
Let \(c\in\mathbf Z^n\setminus\{0\}\) be the primitive normal to \(L\).
Then
\[
 B=Z(c\cdot X-c\cdot a),\qquad
 [\nabla F]=[c]\in\mathbf P^{n-1}(\mathbf Q).         \tag{4.2}
\]
Because \(B\) is defined over \(\overline{\mathbf Q}\), its affine constant
also descends:
\[
 c\cdot a\in\overline{\mathbf Q}.                     \tag{4.3}
\]
This is DLL, and inhomogeneous Baker contradicts it in the pure-log setting.

For \(r=n\), Theorem 3.1 gives \(B=\mathbf A^n\), hence \(F=0\). A nonzero
polynomial cannot be invariant under the full logarithm deck group.

## 5. Gauss map and the missing lemma

The Gauss map is
\[
 \gamma_B(x)=[F_1(x):\cdots:F_n(x)].                  \tag{5.1}
\]
At the generic point,
\[
 \gamma_B(a)\in\mathbf P^{n-1}(\overline{\mathbf Q}) \tag{5.2}
\]
forces this rational map to be constant. In characteristic zero, an
irreducible hypersurface with constant Gauss map is an affine hyperplane.
Thus (5.2) is precisely the geometric form of DLL.

Branch translations yield (5.2) only if enough **same-hypersurface**
incidences provide \(n-1\) independent tangent period vectors. Equality of
the exponentials provides none. Finite samples are also insufficient:
polynomial interpolation can impose finitely many zeros while leaving the
first jet at \(a\) free if degree may grow.

The minimal clean sufficient statement is:

> **Rank-\(n-1\) branch propagation (RBP).** There is a rank-\(n-1\)
> sublattice \(L\subset\mathbf Z^n\) such that
> \[
> F(a+2\pi i\ell)=0\qquad(\ell\in L).                 \tag{5.3}
> \]

Then
\[
 \mathrm{RBP}\Longrightarrow
 [\nabla F(a)]\in\mathbf P^{n-1}(\mathbf Q)
 \Longrightarrow B\text{ is a }\overline{\mathbf Q}\text{-hyperplane}
 \Longrightarrow\mathrm{DLL}.                         \tag{5.4}
\]
RBP is not ordinary logarithm monodromy: \(B\) is a relation in logarithm
coordinates, not the pullback of a torus subvariety. Its first-order
equivalent sufficient input is that \(T_aB\) contain \(n-1\) independent
integral period vectors.

## 6. Conclusion

\[
\begin{array}{c|c}
\text{datum}&\text{consequence}\\ \hline
F(a)=0&\text{one isolated branch}\\
e^{a+2\pi ik}=e^a&\text{no translated zero of }F\\
\text{rank-}r\text{ same-}F\text{ propagation}&r\text{ rational tangents}\\
r<n-1&\text{conormal ambiguity}\\
r=n-1&\text{rational constant conormal and DLL}\\
r=n&F=0
\end{array}
\]

Run

    python tools/check-note2010-branch-conormal.py

for exact checks.
