# Note 2149. The resolvent logarithm realizes Weyl derivatives as an exact algebraic-kernel integral

## 1. Exact scalar identity

For a positive algebraic number \(b\),
\[
\boxed{
\log b=\int_0^1{b-1\over1+t(b-1)}\,dt.}               \tag{1.1}
\]
Every integrand value at algebraic \(t\) is algebraic.  The logarithm
appears only after the archimedean integral is taken.

Let \(E\) be the shift \((Ef)(h)=f(h+1)\).  On
\(\Phi(h)=b^h\),
\[
(E-I)(I+t(E-I))^{-1}\Phi
={b-1\over1+t(b-1)}\Phi.                              \tag{1.2}
\]
Therefore
\[
\boxed{
\partial_h\Phi=(\log E)\Phi,qquad
\log E:=\int_0^1(E-I)(I+t(E-I))^{-1}\,dt.}            \tag{1.3}
\]
This is exact and is consistent with Note 2140: no finite algebraic shift
operator equals \(\partial_h\); the missing operation is the integral.

## 2. Polynomial-exponential jets need only finitely many shifts per integrand

Let
\[
V_r(b)=\{q(h)b^h:\deg q\le r\}.                       \tag{2.1}
\]
It is shift invariant.  Write
\[
E=b(I+N),\qquad N^{r+1}=0                              \tag{2.2}
\]
after identifying \(I+N\) with polynomial translation by one.  Put
\(a(t)=1+t(b-1)\).  On \(V_r(b)\),
\[
\boxed{
(I+t(E-I))^{-1}
={1\over a(t)}\sum_{j=0}^{r}
\left(-{tb\over a(t)}\right)^jN^j.}                  \tag{2.3}
\]
Thus, for every fixed \(t\), the resolvent is a polynomial of degree at
most \(r\) in the finite shift matrix, with coefficients rational in
\(b,t\).  No infinite shift tail occurs on a fixed jet-thickness block.

Moreover, on this block
\[
\boxed{
\int_0^1(E-I)(I+t(E-I))^{-1}\,dt
=\log b\,I+\log(I+N)=\partial_h,}                    \tag{2.4}
\]
where
\[
\log(I+N)=\sum_{j=1}^{r}{(-1)^{j+1}\over j}N^j       \tag{2.5}
\]
is finite.

## 3. Several logarithms and the polynomial relation

For commuting coordinate shifts \(E_i\), define
\[
\mathcal D_i=\int_0^1(E_i-I)(I+t(E_i-I))^{-1}\,dt.   \tag{3.1}
\]
On \(q(h)\beta^{sh}\), with the chosen positive-real branches,
\[
\mathcal D_i=\partial_{h_i},qquad
\mathcal D_i\beta^{sh}=sL_i\beta^{sh}.                \tag{3.2}
\]
Hence Note 2139's homogenized Weyl operator has the exact kernel form
\[
\boxed{
\mathscr P_s
=\sum_\alpha f_\alpha s^{d-|\alpha|}\mathcal D^\alpha,} \tag{3.3}
\]
and annihilates the pure exponential because \(P(L)=0\).  Products of the
one-dimensional integrals in (3.1) give a finite-dimensional multiple
integral whose pointwise kernels have algebraic coefficients.

The commutators with multiplication by \(v\cdot h\) remain those of
Note 2139, so the Ferrers tangent factors of Notes 2133--2134 survive this
realization.

## 4. Determinant interface

On a prescribed finite-thickness Ferrers block, insert (2.3) into every
\(\mathcal D_i\).  Multilinearity writes its derivative determinant as a
finite multiple integral of determinants of shifted algebraic samples.
This has exactly the desired separation:

- the original sample values are algebraic and retain their number-field
  denominator bounds;
- the true logarithmic derivative and tangent defect appear only in the
  archimedean integral identity;
- there is no false finite-difference equality and no infinite shift tail
  inside a fixed block.

What remains is directional: the global proof needs an upper bound for the
original kernel-adapted minor from the small Ferrers derivative block.
Equation (2.4) directly expresses the derivative block as an average of
shifted sample minors; reversing this comparison requires either a
sign-regular/positive kernel or a bounded inverse on the selected Ferrers
sector.  This is now the precise **resolvent determinant comparison (RDC)**
problem.

For non-positive or complex conjugate eigenvalues, (1.1) must be replaced
by a polygonal path integral \(\int dz/z\) matching the chosen logarithm
branch.  The positive rational base case \((2,3)\) already uses (1.1)
without this complication.

Run `python tools/check-note2149-resolvent-logarithm.py`.

