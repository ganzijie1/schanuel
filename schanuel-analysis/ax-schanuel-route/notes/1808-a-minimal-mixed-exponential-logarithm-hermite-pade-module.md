# A minimal mixed exponential--logarithm Hermite--Pade module

## 1. Target and auxiliary family

Let

\[
 E(z)=e^{\alpha z},
 \qquad
 G(z)=\log(1+(\beta-1)z),
 \qquad \gamma=\beta-1.
\]

The first target is

\[
 \alpha=1,
 \qquad \beta=2,
 \qquad (E(1),G(1))=(e,\log2).
\]

For integers (I,J\geq0) and (D\geq1), consider

\[
 F(z)=\sum_{0\leq i\leq I}\sum_{0\leq j\leq J}
              P_{ij}(z)E(z)^iG(z)^j,
 \qquad \deg P_{ij}<D.                                      \tag{1.1}
\]

This has

\[
 N=(I+1)(J+1)D                                               \tag{1.2}
\]

rational polynomial coefficients.  Requiring

\[
 \operatorname {ord}_{z=0}F\geq M                            \tag{1.3}
\]

gives \(M\) rational homogeneous linear equations.  Therefore a nonzero
coefficient vector exists whenever \(M<N\).  This is the smallest direct
mixed Hermite--Pade packet containing independent degree growth in both
target values.

## 2. Closed differential module

Put \(x=1+\gamma z\) and use the logarithmic derivation

\[
 \delta=x\frac d{dz}.
\]

Then

\[
 \delta x^k=k\gamma x^k,
 \qquad
 \delta(E^iG^j)=i\alpha xE^iG^j+j\gamma E^iG^{j-1}.           \tag{2.1}
\]

Thus, for fixed \(I,J\), the vector

\[
 \mathcal Y=(E^iG^j)_{0\leq i\leq I,\,0\leq j\leq J}
\]

satisfies a triangular first-order system over
\(\mathbf Q(\alpha,\gamma)(z)\).  The \(j\)-direction is lowering, and the
\(i\)-direction is diagonal.  For a polynomial coefficient \(P\),

\[
 \delta(PE^iG^j)
 =\bigl(xP'+i\alpha xP\bigr)E^iG^j
  +j\gamma P E^iG^{j-1}.                                    \tag{2.2}
\]

Formula (2.2) is the exact derivative engine for a jet packet at \(z=1\).
It introduces no new transcendental function.  Polynomial degree can rise
by one under each application because of the term \(i\alpha xP\); this
growth must be included in every height estimate.

## 3. Exact Taylor coefficients

Let \(s(n,j)\) denote the signed Stirling number of the first kind.  The
standard identity

\[
 G(z)^j=j!\sum_{n\geq j}s(n,j)\gamma^n\frac{z^n}{n!}
\]

gives

\[
 [z^r]\,E(z)^iG(z)^j
 =\frac{j!}{r!}
   \sum_{n=j}^{r}\binom rn s(n,j)\gamma^n(i\alpha)^{r-n}.     \tag{3.1}
\]

For a basis element \(z^kE^iG^j\), replace \(r\) in (3.1) by \(r-k\),
and set the coefficient to zero for \(r<k\).

In the principal case \(\alpha=\gamma=1\), equation (3.1) implies

\[
 r![z^r]E^iG^j\in\mathbf Z.                                 \tag{3.2}
\]

More generally, if \(\alpha=A/B\) and \(\gamma=C/Q\) are reduced rationals,
then a common denominator divides

\[
 r!(BQ)^r.                                                    \tag{3.3}
\]

The elementary estimate \(|s(n,j)|\leq n!\) gives, for bounded \(i,j\),

\[
 \log H\bigl([z^r]E^iG^j\bigr)
 =O\bigl(r\log r+r\log(1+i+|A|+B+|C|+Q)+j\log(j+2)\bigr).   \tag{3.4}
\]

This estimate is deliberately stated as a rational height, not merely an
absolute-value bound: the logarithmic Taylor coefficients can be small
archimedeanly while their numerator and denominator have factorial size.

## 4. Linear algebra and the raw height cost

Let \(A_{M;I,J,D}\) be the \(M\times N\) matrix formed from (3.1), including
the shifts \(z^k\).  If \(M<N\), rational linear algebra produces a nonzero
kernel vector.  After clearing row denominators, a direct Siegel-lemma bound
has the shape

\[
 \log H(P_{ij})
 \ \ll\ \frac{M}{N-M}
 \left(M\log M+M\log(I+2)+D\log(M+2)\right)+O(N\log N).       \tag{4.1}
\]

For a fixed positive kernel proportion \(N-M\asymp N\) and \(M\asymp N\),
the raw cost is therefore \(O(M\log M)\).  Formula (4.1) is not claimed
optimal.  Improving its factorial term is precisely one possible role for
a structured Hermite determinant, divided derivatives, or an integral
triangular basis.

The companion checker constructs \(A_{M;I,J,D}\) exactly.  At

\[
 (I,J,D,N,M)=(1,1,2,8,7)
\]

it has rank seven and a one-dimensional rational kernel; its resulting
form has exact order seven.  This is a finite sanity check, not an all-size
rank theorem.

## 5. What zero estimates are already available

The functions \(E\) and \(G\) are algebraically independent over
\(\mathbf C(z)\) when \(\alpha\gamma\ne0\).  Indeed, continuation around
the logarithmic singularity sends

\[
 G\longmapsto G+2\pi i
\]

while leaving \(E\) fixed.  Applying all integer monodromy translates to a
hypothetical polynomial relation first separates its powers of \(G\).
The remaining relations are exponential polynomials

\[
 \sum_i A_i(z)e^{i\alpha z}=0,
\]

whose distinct exponential terms are linearly independent over
\(\mathbf C(z)\).  Consequently a nonzero coefficient vector in (1.1)
never defines the zero function.

For each fixed finite packet, the exact multiplicity bound at any regular
point is computable: form its infinite Taylor-jet matrix and stop when its
column rank reaches \(N\).  Denote the last required row at \(z=1\) by

\[
 \mu(I,J,D;1).                                                \tag{5.1}
\]

Then every nonzero form has some derivative of order at most \(\mu\) that
does not vanish at \(1\).  Finite Wronskian or jet computation therefore
supplies all fixed-level zero estimates needed for experiments.

What is not being asserted is a sharp uniform all-size estimate for
(\mu(I,J,D;1)), or a uniform zero-dimensionality theorem for the ideal
generated by a selected derivative packet.  Such a theorem is a standard
structural hypothesis in applying a multivariate algebraic-independence
criterion; functional independence alone does not give its optimal
constants.

## 6. Analytic propagation from zero to the target

The nearest singularity of \(G\) is \(z=-1\), so the ordinary Taylor disk
at zero has \(z=1\) exactly on its boundary.  A useful continuation
coordinate on the slit plane is

\[
 w=\frac{\sqrt{1+z}-1}{\sqrt{1+z}+1},
 \qquad
 z=\frac{4w}{(1-w)^2}.                                       \tag{6.1}
\]

It sends \(z=0\) to zero and \(z=1\) to

\[
 w_1=3-2\sqrt2=0.171572875\ldots.                             \tag{6.2}
\]

Choose \(w_1<\rho<1\).  If \(F\) has a zero of order \(M\) at zero, the
maximum principle applied to \(F(z(w))/w^M\) gives

\[
 |F(1)|\leq
 \max_{|w|=\rho}|F(z(w))|\left(\frac{w_1}{\rho}\right)^M.    \tag{6.3}
\]

On this circle put

\[
 Z_\rho=\frac{4\rho}{(1-\rho)^2},
 \qquad
 L_\rho=\max_{|w|=\rho}
 \left|2\log\frac{1+w}{1-w}\right|.
\]

If the coefficient height is \(H\), a direct bound from (1.1) is

\[
 \log\max_{|w|=\rho}|F(z(w))|
 \leq \log\bigl((I+1)(J+1)DH\bigr)
 +(D-1)\log\max(1,Z_\rho)+I|\alpha|Z_\rho
 +J\log\max(1,L_\rho).                                      \tag{6.4}
\]

The same argument applies to a derivative packet, with \(M\) replaced by
\(M-\kappa\) and with the explicit coefficient growth obtained from (2.2).

## 7. The single missing slope inequality

Let \(Q_T(X,Y)\) be a nonzero polynomial obtained by evaluating a selected
derivative \(\delta^{\kappa_T}F_T\) at \(z=1\).  Thus

\[
 Q_T(e,\log2)=\delta^{\kappa_T}F_T(1)\ne0.
\]

Write \(d_T\) for its total degree and \(h_T\) for its logarithmic
coefficient height, including derivative growth.  Equations (6.3)--(6.4)
give the available smallness exponent

\[
 \begin{aligned}
 \sigma_T(\rho)={}&(M_T-\kappa_T)\log\frac{\rho}{w_1}-h_T\\
 &-(D_T-1)\log\max(1,Z_\rho)-I_TZ_\rho
   -J_T\log\max(1,L_\rho)-O(\log N_T).                       \tag{7.1}
 \end{aligned}
\]

Fix a resultant/Bezout algebraic-independence criterion whose hypotheses
include a zero-dimensional selected derivative packet.  Conditional on
verifying those structural hypotheses for the present packet, the following
is a sufficient numerical target for excluding every fixed algebraic curve
through \((e,\log2)\):

\[
 \boxed{
 \frac{\sigma_T(\rho_T)}
 {d_T h_T+d_T^2\log(d_T+2)}\longrightarrow+\infty .}         \tag{7.2}
\]

Here the denominator models the asymptotic elimination cost against a fixed
hypothetical irreducible relation: the relevant multihomogeneous resultant
height has the shape
\(O_Q(d_T h_T+d_T^2\log(d_T+2))\).  Thus divergence in (7.2) is the
sufficient slope target suggested by that chosen criterion: it would beat
the unknown but fixed degree and height of the relation once nonvanishing
of the selected resultant and the criterion's remaining hypotheses have
been established.  This note proves neither a universal criterion with
exactly this denominator nor those structural hypotheses.

The present raw estimates do not establish (7.2).  With
\(M_T\asymp N_T\), the conformal gain is only \(O(M_T)\), whereas the
available generic Siegel-lemma estimate controls the height only at the
coarser \(O(M_T\log M_T)\) scale.  This mismatch makes the resulting lower
bound for \(\sigma_T\) useless; it does **not** prove that specially chosen
kernel vectors cannot have substantially smaller height.  Nor has a sharp
uniform bound for \(\kappa_T\) and the zero-dimensional derivative
selection been proved here.

Therefore (7.2) is a conditional sufficient target, not a proved general
specialization lemma.  This note is a framework and a quantitative
diagnosis, not a proof that \(e\) and \(\log2\) are algebraically
independent.  A successful
mixed Hermite--Pade construction must supply enough integral divisibility
or determinant cancellation to make (7.2) hold; merely increasing the
vanishing order inside the raw Taylor lattice does not do so.
