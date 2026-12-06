# Note 2247. The relation--Hankel sequence is a finite signed Hausdorff-moment sum

## 1. Move the cutoff with the Hankel index

For \(0<\rho_i<1\), put

\[
 g_{i,N}=\sum_{l=1}^N\frac{\rho_i^l}{l},\qquad
 L_i=-\log(1-\rho_i),\qquad
 t_{i,N}=L_i-g_{i,N}.
\]

The tail has the exact moment representation

\[
 t_{i,N}=\sum_{l>N}\frac{\rho_i^l}{l}
 =\int_0^{\rho_i}\frac{s^N}{1-s}\,ds.             \tag{1.1}
\]

Choose integer offsets \(b_i\) and positive integer slopes \(\lambda_i\),
and define

\[
 R_q=P\bigl(g_{1,b_1+\lambda_1q},\ldots,
             g_{n,b_n+\lambda_nq}\bigr).          \tag{1.2}
\]

Every \(R_q\) is algebraic and is available from the homogeneous
Pluecker logarithm circuit of Notes 2232--2235.  The RBHV candidate is
the growing Hankel matrix \((R_{q_0+i+j})_{0\le i,j<m}\), sharing its
pivots with the reference reservoir.

## 2. Exact finite Taylor decomposition

Assume \(P(L)=0\).  Since \(P\) is a polynomial, Taylor expansion is
finite and exact:

\[
 R_q=
 \sum_{0<|\alpha|\le d}
 \frac{(-1)^{|\alpha|}}{\alpha!}
 (\partial^\alpha P)(L)
 \prod_i t_{i,b_i+\lambda_iq}^{\alpha_i}.          \tag{2.1}
\]

For each \(\alpha\), introduce \(\alpha_i\) copies \(s_{i,h}\) of the
integration variable in (1.1).  Then

\[
 \prod_i t_{i,b_i+\lambda_iq}^{\alpha_i}
 =\int U_\alpha(s)^q\,d\mu_\alpha(s),\qquad
 U_\alpha(s)=\prod_{i,h}s_{i,h}^{\lambda_i},       \tag{2.2}
\]

where \(d\mu_\alpha\) is a positive product measure.  Its endpoint is

\[
 \mathcal R_\alpha=\prod_i\rho_i^{\lambda_i\alpha_i}.             \tag{2.3}
\]

Thus \((R_q)\) is a **finite signed sum of positive Hausdorff moment
sequences**.  No transcendental number has been inserted into the
algebraic matrix; \(L\) occurs only in the analytic decomposition of its
algebraic entries.

## 3. Newton endpoint separation

Let

\[
 \mathcal S_L(P)=\{\alpha\ne0:(\partial^\alpha P)(L)\ne0\}.
\]

For generic positive integer \(\boldsymbol\lambda\), the finitely many
numbers \(\mathcal R_\alpha\), \(\alpha\in\mathcal S_L(P)\), are distinct
unless the \(\log\rho_i\) satisfy a forced rational relation.  More
generally, independent cutoff slopes may be perturbed lexicographically;
this is the same anisotropic separation mechanism used in Note 2214.
Choose a unique largest endpoint \(\mathcal R_{\alpha_*}\).

Laplace's endpoint estimate gives

\[
 \prod_i t_{i,b_i+\lambda_iq}^{\alpha_i}
 \sim C_\alpha\,\mathcal R_\alpha^q q^{-|\alpha|},
 \qquad C_\alpha>0.                                \tag{3.1}
\]

Hence the scalar sequence has one exponentially dominant positive-moment
component, multiplied by the fixed nonzero sign
\((-1)^{|\alpha_*|}(\partial^{\alpha_*}P)(L)\).

The model sequence

\[
 h_q=\frac{\mathcal R^q}{(q+1)^r}                 \tag{3.2}
\]

is itself a positive Hausdorff moment sequence: \((q+1)^{-r}\) is the
moment sequence of the product of \(r\) independent uniform variables.
All its Hankel minors are positive, and the factor \(\mathcal R^q\)
contributes the exact quadratic row/column factor
\(\mathcal R^{m(q_0+m-1)}\).

## 4. The sharpened RBHV gate

Pointwise dominance in (3.1) is not yet enough for determinants whose
order also tends to infinity: the smallest eigenvalue of a Hankel matrix
may be exponentially tiny.  The remaining analytic core is now the
following precise stability statement.

> **Newton-separated Hankel stability (NSHS).**  A finite signed sum of
> product-tail moment sequences with a unique largest endpoint has the
> same square-order logarithmic Hankel rate as its dominant component,
> uniformly for the generalized column selections used by the packet,
> up to an explicitly bounded transition/content term.

After NSHS, RBHV still requires one arithmetic comparison: subtract the
pathwise lcm, conjugate endpoints and Smith content from that dominant
square-order rate and compare the result with the shared base pivots.
But the object whose valuation must be computed is no longer abstract:
it is the concrete algebraic Hankel determinant

\[
 \det\bigl(P(g_{\mathbf b+\boldsymbol\lambda(q_0+i+j)})\bigr)_{i,j<m}.
                                                                    \tag{4.1}
\]

This construction also explains why a fixed scalar relation coordinate
was too thin in Note 2242: moving the cutoff across both Hankel indices
turns linear tail decay into a quadratic determinant exponent.

## 5. Verification

Run `python tools/check-note2247-signed-moment-relation.py`.

