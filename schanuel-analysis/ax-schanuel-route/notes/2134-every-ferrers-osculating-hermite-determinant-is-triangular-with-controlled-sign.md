# Note 2134. Every Ferrers osculating Hermite determinant is triangular with controlled sign

## 1. Ferrers data and Hasse jets

Let (A\subset\mathbf N^m) be a finite Ferrers set, meaning

\[
 \alpha\in A,quad0\le\beta\le\alpha
 \quad\Longrightarrow\quad\beta\in A.                      \tag{1.1}
\]

Let (z=(z_0,\ldots,z_{m-1})) be formal local coordinates at the selected
point, and write the pullback of the relation as

\[
 P(z)=\sum_{\gamma\in\mathbf N^m}a_\gamma z^\gamma,qquad
 a_0=0,qquad a_{e_0}=\varepsilon\ne0.                       \tag{1.2}
\]

Here (e_0=(1,0,\ldots,0)) is the rationally approximated tangent level,
and (a_{e_0}=D_1P) is the small nonzero defect of Note 2133.

Use columns

\[
 z^\beta P,qquad\beta\in A,                                \tag{1.3}
\]

and Hasse-jet rows

\[
 [z^{\alpha+e_0}],qquad\alpha\in A.                        \tag{1.4}
\]

The centered coefficient matrix is

\[
 M_{\alpha,\beta}
 =\begin{cases}
 a_{\alpha+e_0-\beta},&\beta\le\alpha+e_0,\\
 0,&\text{otherwise}.
 \end{cases}                                                 \tag{1.5}
\]

## 2. Canonical ordering makes the matrix triangular

Order (A) first by increasing total degree and, within one degree, by
decreasing zeroth coordinate.  Remaining ties may be ordered arbitrarily
but identically for rows and columns.

Suppose (M_{\alpha,\beta}\ne0).

1. If (|\beta|>|\alpha|), then necessarily
   \(|\beta|=|\alpha|+1\) and (\beta=\alpha+e_0); the entry is
   (a_0=0), a contradiction.
2. If (|\beta|=|\alpha|) and \(\beta\ne\alpha\), then
   \(\beta_0=\alpha_0+1\) and some other coordinate has decreased.
   Hence \(\beta\) occurs *before* \(\alpha\) in the canonical order.

Thus every nonzero off-diagonal entry lies strictly to the left of the
diagonal.  Moreover

\[
 M_{\alpha,\alpha}=a_{e_0}=\varepsilon.                     \tag{2.1}
\]

Therefore

\[
 \boxed{\det M=\varepsilon^{|A|}.}                           \tag{2.2}
\]

This proves nonvanishing for every Ferrers shape, not only consecutive
flags.

## 3. Translation back to the original multiplier columns

At a base point (X_0), the original multipliers are (X^\beta P).  Put
(z=X-X_0).  The binomial expansion

\[
 X^\beta=(X_0+z)^\beta
 =z^\beta+\sum_{\gamma<\beta}
   \binom\beta\gamma X_0^{\beta-\gamma}z^\gamma             \tag{3.1}
\]

uses only (gamma\in A) because (A) is downward closed.  In canonical
degree order this is a unitriangular column change with determinant (+1).
Hence (2.2) is unchanged for the original columns (X^\beta P).

If ordinary derivatives are used instead of Hasse coefficients, row
(\alpha) is multiplied by the multi-factorial

\[
 (\alpha+e_0)!=\prod_j(\alpha_j+\delta_{0j})!.               \tag{3.2}
\]

The exact ordinary-derivative formula is therefore

\[
 \boxed{
 \det M_{\rm ord}
 =\left(\prod_{\alpha\in A}(\alpha+e_0)!\right)
  \varepsilon^{|A|}>0\cdot\varepsilon^{|A|}.}               \tag{3.3}
\]

For (m=1), (A=\{0,1\}), this gives
(1!2!\varepsilon^2=2\varepsilon^2), exactly Note 2133.

## 4. Sorting sign

Formula (3.3) uses the same canonical order for rows and columns.  For
arbitrary listed orders obtained by permutations (\rho,\sigma),

\[
 \boxed{
 \det M_{\rho,\sigma}
 =\operatorname{sgn}(\rho)\operatorname{sgn}(\sigma)
  \left(\prod_{\alpha\in A}(\alpha+e_0)!\right)
  \varepsilon^{|A|}.}                                      \tag{4.1}
\]

There is no hidden Ferrers sign.  Sorting rows and columns by the same
permutation preserves the positive canonical sign; sorting only one side
introduces exactly that permutation's parity.

## 5. Boundary of the theorem

Downward closure is essential.  Sparse degree sets not containing their
lower binomial translates do not admit the unitriangular change (3.1), and
their determinants can contain higher Taylor coefficients (a_\gamma) or
vanish accidentally.  Thus “every relevant Ferrers shape” means precisely
every finite monomial order ideal paired with its shifted jet set
(A+e_0).  It does not include arbitrary unrelated row and column degree
sets.

This closes the local nonvanishing and sign gate requested for the
multilevel tangent construction.  The remaining work is global: place this
canonical Ferrers block inside an algebraic interpolation minor at all
conjugate-tuple labels and show that the row/column selections retain a
positive density of the factors (D_1P).

Run: `python tools/check-note2134-ferrers-osculating-hermite.py`

