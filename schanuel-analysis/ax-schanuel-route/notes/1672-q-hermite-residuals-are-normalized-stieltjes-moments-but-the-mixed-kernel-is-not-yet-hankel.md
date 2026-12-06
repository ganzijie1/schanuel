# Note 1672. q-Hermite residuals are normalized Stieltjes moments, but the mixed kernel is not yet Hankel

## 1. The multiplicity direction has an exact generating function

Keep the notation of Notes 1665 and 1668:
\[
x_m=b^m,\quad Q(X)=\prod_{m=1}^S(X-x_m),\quad
D_n(T)=[x_1^T,\ldots,x_n^{T+1},\ldots,x_S^T]X^\alpha .
\]
The divided difference has order $N=ST$.  On a contour enclosing the
positive nodes, in a domain carrying one branch of $z^\alpha$,
\[
D_n(T)={1\over2\pi i}\int_\Gamma
 {z^\alpha\,dz\over (z-x_n)Q(z)^T}.                                  \tag{1.1}
\]
Consequently, for small $t$,
\[
\mathcal D_n(t):=\sum_{T\ge1}D_n(T)t^{T-1}
={1\over2\pi i}\int_\Gamma
 {z^\alpha\,dz\over(z-x_n)(Q(z)-t)}.                                 \tag{1.2}
\]
If $z_m(t)$ are the algebraic inverse branches of $Q$, residues express
$\mathcal D_n$ as a finite sum of algebraic pullbacks of $z^\alpha$.
Since $z^\alpha$ satisfies $zf'-\alpha f=0$, closure under algebraic
pullback proves that $\mathcal D_n$ is D-finite over
$\overline{\mathbf Q}(b,\alpha)(t)$.  Equivalently, for fixed $S,n$,
$T\mapsto D_n(T)$ satisfies a finite-order linear recurrence with
polynomial coefficients in $T$.

This is an existence theorem, not yet a useful low-order recurrence.  Its
order and coefficient heights can grow with $S$, and P-recursiveness does
not lower-bound an arbitrary linear combination of its solutions.

For $S=1$,
\[
D_1(T)={ (\alpha)_{\underline T}\over T!}b^{\alpha-T},\qquad
{D_1(T+1)\over D_1(T)}={\alpha-T\over b(T+1)}.                         \tag{1.3}
\]
For $S=2$, put $q=1-b^{-1}$.  The beta integral gives
\[
\begin{split}
D_1(T)&={ (\alpha)_{\underline{2T}}\over(2T)!}
b^{2(\alpha-2T)}{}_2F_1(2T-\alpha,T+1;2T+1;q),\\
D_2(T)&={ (\alpha)_{\underline{2T}}\over(2T)!}
b^{2(\alpha-2T)}{}_2F_1(2T-\alpha,T;2T+1;q).                          \tag{1.4}
\end{split}
\]
Thus fixed-$S$ ratio asymptotics are accessible by creative telescoping
or saddle point analysis, but already involve a genuine mixed
hypergeometric residual rather than orbit-binomial products.

## 2. One common Dirichlet spline at each multiplicity

Let $U=(U_1,\ldots,U_S)$ have the symmetric Dirichlet distribution with
all parameters equal to $T$, and put $Z=\sum_mU_mx_m$.  Size biasing
the Dirichlet density gives the exact common-measure identity
\[
D_n(T)={ (\alpha)_{\underline N}\over N!}
S\,\mathbf E\bigl[U_n Z^{\alpha-N}\bigr].                            \tag{2.1}
\]
Indeed increasing the $n$-th parameter from $T$ to $T+1$ multiplies
the density by $NU_n/T=SU_n$.  Conditional expectation rewrites this as
\[
D_n(T)={ (\alpha)_{\underline N}\over N!}S
\int_{x_1}^{x_S}h_{n,T}(z)z^{\alpha-N}\,d\rho_T(z),
\quad h_{n,T}(z)=\mathbf E(U_n\mid Z=z),                              \tag{2.2}
\]
where $\rho_T$ is the Dirichlet-spline law of $Z$.  The functions
$h_{n,T}$ are nonnegative and sum to one.

This is the precise Curry--Schoenberg/B-spline interface.  It does not yet
put $n\mapsto D_n$ into a standard B-spline basis: the $S$ Peano kernels
come from knot multisets in which the same global list
$(x_1^T,\ldots,x_S^T)$ receives one extra copy at different positions.
They all have support $[x_1,x_S]$, rather than being consecutive local
windows of one knot vector.  For $S=2$, conditioning is deterministic and
\[
h_{1,T}(z)={x_2-z\over x_2-x_1},\qquad
h_{2,T}(z)={z-x_1\over x_2-x_1};                                     \tag{2.3}
\]
this is an ordinary two-function Chebyshev system.  For $S\ge3$, proving
that the conditional barycentric functions form an AT system or a totally
positive collocation family is a separate, presently open step.  Standard
B-spline collocation total positivity cannot simply be quoted for it.
Indeed Note 1671 gives explicit three-centre fibres for which the naive
barycentric Andreief integrand has both signs.  Any AT-system theorem would
therefore have to arise only after conditional averaging or a further
symmetrization; it cannot be the pointwise determinant argument that works
for two centres.

## 3. Varying multiplicity gives an exact Stieltjes moment sequence

A Laplace transform removes the $T$-dependence of the Dirichlet law.
Assume $ST>\alpha$, put
\[
c_T=\Gamma(T+1)\Gamma(T)^{S-1}=T!((T-1)!)^{S-1},\qquad
A_{n,T}=c_T|D_n(T)|.
\]
Reflection, the Dirichlet density, and the change $v_m=ru_m$ give
\[
A_{n,T}={1\over|\Gamma(-\alpha)|}
\int_{\mathbf R_+^S}
 (\textstyle\sum_m v_m)^{-\alpha-1}e^{-\sum_mx_mv_m}
 v_n\left(\prod_{m=1}^Sv_m\right)^{T-1}dv.                           \tag{3.1}
\]
Push the positive (possibly only sigma-finite near the origin) measure
preceding the power forward by $p(v)=\prod_mv_m$, and call it $\nu_n$.
Then
\[
A_{n,T}=\int_0^\infty p^{T-1}\,d\nu_n(p).                             \tag{3.2}
\]
Fix any integer $T_0$ with $ST_0>\alpha$.  The measure
$p^{T_0-1}d\nu_n(p)$ is finite and has infinite support.  Hence the tail
$A_{n,T_0+k}$, indexed by $k\ge0$, is a strict Stieltjes moment sequence.
If already $S>\alpha$, one may take $T_0=1$.  In particular every
admissible tail Hankel and shifted Hankel minor is positive:
\[
\det(A_{n,r+i+j})_{0\le i,j<k}>0,\qquad
\det(A_{n,r+1+i+j})_{0\le i,j<k}>0.                                  \tag{3.3}
\]
Andreief's identity makes these integrals of squared Vandermondes.  Also
\[
A_{n,T}A_{n,T+2}>A_{n,T+1}^2,                                        \tag{3.4}
\]
and each shifted tail formal moment series has a Stieltjes continued
fraction with positive coefficients.  It is only a formal assertion: these normalized
moments grow factorially, so their ordinary generating series can have
radius zero.  This does not conflict with the convergent ordinary
generating function $\mathcal D_n(t)$ in (1.2), because multiplication by
$c_T$ changes the coefficient growth by factorial order.

## 4. Why the actual kernel is not yet a Hankel determinant

The theorem above controls every cancellation determinant made from one
fixed distinguished centre and consecutive multiplicity levels.  Restoring
the explicit factor $c_T$ costs $O_S(T\log T)$, which is acceptable at
fixed $S$.  It still does not identify the actual primitive
orbit-Hermite numerator with such a determinant:

1. The measures $\nu_n$ differ with $n$.  A mixed-centre Andreief
   formula has different weights and no automatic squared Vandermonde.
2. The auxiliary kernel at one fixed $T$ mixes frequency columns and jet
   rows; it does not naturally run through consecutive multiplicities.
3. The positivity uses the distinguished real equality
   $b^\alpha=\theta$, not a polynomial identity in a free complex
   specialization of $\theta$.

Thus the Stieltjes route proves a genuine totally positive subfamily, not
the selected-place estimate.  The remaining finite target is a normal-form
theorem showing that, after collision/factorial content and row/column
scalings are removed, the first primitive mixed cofactor is either a
same-centre multiplicity Hankel minor or a multiple-measure determinant
whose conditional Dirichlet-spline weights form an AT system.  No such
reduction is currently proved, so Note 1672 does not prove the anchored
Gel'fond statement or Schanuel's conjecture.

`tools/check-q-hermite-stieltjes-recurrence.py` checks (1.3)--(1.4), the
Dirichlet size-bias identity, the Laplace scaling ledger, factorial
normalization, and strict numerical Hankel positivity.
