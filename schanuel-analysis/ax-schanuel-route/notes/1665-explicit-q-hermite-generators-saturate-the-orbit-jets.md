# Note 1665. Explicit q-Hermite generators saturate the orbit jets

## 1. The q-shifted-factorial zero factor

Assume here that \(b>1\) and \(\alpha\) is real and nonintegral, and put
\[
x_n=b^n\ (1\le n\le S),\qquad X=e^z,\qquad Y=e^{\alpha z},
\qquad \theta=b^\alpha .
\]
Then
\[
A_S(X)=\prod_{n=1}^S(X-b^n)
=(-1)^Sb^{S(S+1)/2}(X/b^S;b)_S,                 \tag{1.1}
\]
and
\[
[X^k]A_S=(-1)^{S-k}b^{(S-k)(S-k+1)/2}{S\brack S-k}_b. \tag{1.2}
\]
Thus \(A_S(e^z)^T\) has order \(T\) at every \(n\log b\), but its
\(X\)-degree and exponential type are already \(ST\).  Its elementary
height bound is
\[
h(A_S^T)=O\bigl(TS^2(h(b)+1)\bigr).               \tag{1.3}
\]
For \(\delta=X\partial_X+\alpha Y\partial_Y=d/dz\),
\[
\delta A_S(x_n)=x_nA'_S(x_n)
=(-1)^{S-n}b^{nS-n(n-1)/2}
\prod_{d=1}^{n-1}(b^d-1)\prod_{d=1}^{S-n}(b^d-1). \tag{1.4}
\]
The first surviving jet is therefore a product of algebraic collision
binomials.  However, this construction has paid exactly \(ST\) units of
type for \(ST\) zeros.  Multiplication by it is a single-frequency zero
factor, not a use of the second frequency.

## 2. A genuine two-frequency generator

Let \(H_{S,T}(X)\) be the unique polynomial of degree below \(ST\) with
\[
H_{S,T}^{(r)}(x_n)=(\alpha)_{\underline r}x_n^{\alpha-r}
\quad(1\le n\le S,\ 0\le r<T).                    \tag{2.1}
\]
Ordinary and Euler jets are equivalent at the nonzero \(x_n\), so
\[
F_{S,T}(z)=e^{\alpha z}-H_{S,T}(e^z)              \tag{2.2}
\]
has those same \(ST\) zero conditions.  Confluent Hermite interpolation
uses the cardinal factors
\[
L_n(X)=\prod_{m\ne n}\left({X-x_m\over x_n-x_m}\right)^T \tag{2.3}
\]
and truncated Taylor series of \(1/L_n\).  It follows that
\[
H_{S,T}(X)=\sum_{n=1}^S\theta^n h_{n,T}(X),
\qquad h_{n,T}\in\overline{\mathbf Q}[X],          \tag{2.4}
\]
where the algebraic constant field contains \(b,\alpha\).  Hence the
\(\theta\)-degree is at most \(S\), rather than \(ST\), and directly from
(2.3)
\[
h_{\rm coeff}(H_{S,T})
=O_{b,\alpha}\bigl(TS^2+ST\log(ST+2)\bigr).        \tag{2.5}
\]
This genuine degree improvement is nevertheless critical rather than
supercritical.

## 3. Exact presentation of the finite jet ideal

Over \(K=\overline{\mathbf Q}(\theta)\), restriction of \(Y=X^\alpha\) to
the finite jet scheme is represented by \(H_{S,T}\).  Thus
\[
K[X,Y]\longrightarrow K[X]/(A_S^T),\qquad
X\mapsto X,\quad Y\mapsto H_{S,T}(X)
\]
has the exact kernel
\[
\ker=(A_S(X)^T,\;Y-H_{S,T}(X)).                   \tag{3.1}
\]
Equivalently, every polynomial vanishing to order \(T\) on the graph at
all orbit centres has the normal form
\[
P=A_S^TQ+(Y-H_{S,T})R.                             \tag{3.2}
\]
In particular the Hermite representative of \(X^{j\alpha}\) is
\(H_{S,T}^j\bmod A_S^T\).  Tensoring with \(Y^j\) creates no hidden family
of cheap generators: the kernel consists of the trivial single-frequency
factor and this one genuine two-frequency interpolation error.

## 4. The old mixed residual returns in the first nonzero jet

The Hermite remainder formula is
\[
X^\alpha-H_{S,T}(X)
=A_S(X)^T[x_1^T,\ldots,x_S^T,X]u^\alpha.           \tag{4.1}
\]
If
\[
D_n=[x_1^T,\ldots,x_n^{T+1},\ldots,x_S^T]u^\alpha,
\]
then
\[
F_{S,T}^{(T)}(n\log b)
=T!\bigl(x_nA'_S(x_n)\bigr)^TD_n.                 \tag{4.2}
\]
For positive nodes, the generalized mean-value theorem gives some
\(\xi_n\in[b,b^S]\) such that
\[
D_n={ (\alpha)_{\underline{ST}}\over(ST)!}
\xi_n^{\alpha-ST}.                                 \tag{4.3}
\]
This proves nonvanishing and fixes the sign for nonintegral real
\(\alpha\), but is not a binomial factorization.  Already for
\(S=2,T=1,n=1\),
\[
D_1={\theta\bigl(\theta-1-\alpha(b-1)\bigr)
\over b^2(b-1)^2}.                                 \tag{4.4}
\]
The affine residual in (4.4), rather than the collision factors in
\(A'_S\), is the first mixed alternant left over in Notes 1662--1663.
Moreover, the gamma quotient gives, for fixed nonintegral \(\alpha\), a
polynomial factor in \(N\) for
\[
{ |(\alpha)_{\underline N}|\over N!}.
\]
Together with (4.3), this implies
\[
-\log|D_n|=O_{b,\alpha}(S^2T+\log(ST+2)).          \tag{4.5}
\]
Thus each individual first residual is already controlled additively at
the selected real place.  The factor \(T!\) in (4.2) makes the logarithm
of the first surviving derivative equal to
\(T\log T+O_{S,b,\alpha}(T)\), up to the explicit algebraic factor (1.4);
it is not an exceptionally small auxiliary value.

## 5. Criticality and the precise remaining bridge

The function (2.2) has the \(ST+1\) distinct real frequencies
\[
0,1,\ldots,ST-1,\alpha
\]
and exactly \(ST\) prescribed zeros counted with multiplicity.  It
saturates the real exponential Chebyshev bound \(N-1\) for \(N\) distinct
frequencies.  There is no spare Schwarz multiplicity; normalizing the
coefficient of \(Y\) to one also leaves no Siegel smallness.

Forcing cancellation of the residuals \(D_n\) imposes the next jet layer.
By (3.1), its coefficients are exactly the mixed Hermite rows whose minors
and Schur residuals occur in Notes 1660, 1662, and 1663.  The apparent
product factorization is then lost.  Thus any truly two-dimensional
low-type improvement returns to the mixed interpolation kernel.

The calculation does isolate a narrower conditional bridge.  Formula
(4.5) already controls one divided difference; what is missing is a
uniform additive lower bound for the **first mixed cancellation
determinants** built from several such divided differences, strong enough
to survive one extra jet layer.  Equivalently, one needs to show that the
actual auxiliary numerator retains a sign-coherent divided-difference
integral after primitive Vandermonde content is removed.  Present estimates
either lose that positivity under cancellation or pay the generic
multiplicative degree-height cost.

So the explicit q-Hermite construction gives a canonical target but not a
proof of the anchor.  Multiplying by \(A_S(e^z)^T\), or tensoring this factor
with \(e^{\alpha z}\), is degree-critical rather than the missing
supercritical auxiliary function.

`tools/check-explicit-q-hermite-generators.py` verifies the product and
derivative formulas, small Hermite identities, the jet-ideal normal form,
the residual (4.4), and the dimension/type ledger.
