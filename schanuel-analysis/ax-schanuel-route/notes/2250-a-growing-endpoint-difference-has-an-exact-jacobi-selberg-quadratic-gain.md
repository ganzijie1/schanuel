# Note 2250. A growing endpoint difference has an exact Jacobi--Selberg quadratic gain

## 1. The endpoint operator

Let \(E\) denote forward shift on a moment sequence and let

\[
 a_q(R)=\int_0^R u^q\,du=\frac{R^{q+1}}{q+1},
 \qquad 0<R<1.                                     \tag{1.1}
\]

For every integer \(s\ge0\),

\[
 (R-E)^sa_q(R)
 =\int_0^R u^q(R-u)^s\,du
 =R^{q+s+1}\frac{q!s!}{(q+s+1)!}.                 \tag{1.2}
\]

This is an integral finite-difference operator:

\[
 (R-E)^s=\sum_{l=0}^s(-1)^l\binom slR^{s-l}E^l.   \tag{1.3}
\]

For a Kummer endpoint \(R=-D/V\), its homogeneous form is
\((-D-VE)^s\); all binomial coefficients are integers and the powers of
\(V\) belong to the declared pivot reservoir.  Thus no transcendental
coefficient is introduced.

## 2. Exact determinant

Put

\[
 H_{m,n}^{(s)}(R)
 =\det\left(\int_0^R
 u^{n+i+j}(R-u)^s\,du\right)_{0\le i,j<m}.          \tag{2.1}
\]

Andreief and the Jacobi--Selberg integral give

\[
 \boxed{
 H_{m,n}^{(s)}(R)=
 R^{m(n+s+m)}
 \prod_{j=0}^{m-1}
 \frac{j!\,(n+j)!\,(s+j)!}
 {(n+s+m+j)!}.}                                    \tag{2.2}
\]

In particular the exact ratio to the unlifted Hilbert pivot is

\[
 \boxed{
 \frac{H_{m,n}^{(s)}(R)}{H_{m,n}^{(0)}(R)}
 =R^{ms}\prod_{j=0}^{m-1}
   \frac{(s+j)!}{j!}
   \frac{(n+m+j)!}{(n+s+m+j)!}.}                   \tag{2.3}
\]

Every factor is positive.  Fixed \(s\) gives only \(O(m)\) relative
decay, agreeing with Note 2249.  The new point is to take \(s\asymp m\).

## 3. Exact square-order constant

Let \(n=\lambda m+O(1)\), \(s=cm+O(1)\), with \(\lambda\ge0\) and
\(c>0\).  Riemann summation in (2.3) gives

\[
 \frac1{m^2}\log\frac{H_{m,n}^{(s)}(R)}
                         {H_{m,n}^{(0)}(R)}
 \longrightarrow
 \mathcal J(\lambda,c,R),                          \tag{3.1}
\]

where

\[
 \boxed{
 \mathcal J(\lambda,c,R)=
 c\log R+
 \int_0^1\int_0^c
 \log\frac{x+y}{\lambda+1+x+y}\,dy\,dx<0.}       \tag{3.2}
\]

The logarithmic singularity at \((0,0)\) is integrable.  Both terms are
strictly negative, so

\[
 H_{m,n}^{(s)}(R)
 \le H_{m,n}^{(0)}(R)
 \exp\bigl(-( -\mathcal J+o(1))m^2\bigr).          \tag{3.3}
\]

This is the missing relative quadratic effect.  It is produced by a
zero of order \(s\) at the endpoint, not by the tail weight
\((1-u)^{-1}\), which costs only \(e^{O(m)}\).

## 4. Redundancy cost

The convolution (1.3) maps a width-\((m+s)\) shift window to \(m\)
lifted columns.  If \(s=cm\), its redundancy factor is \(1+c\), still
constant.  Packing disjoint windows in the weighted reference simplex
therefore retains

\[
 \asymp\frac{M_H}{m+s}
\]

packets.  With \(m\asymp H\), (3.3) contributes order \(M_HH\), the
correct global scale.

## 5. Application to the relation moment sum

For a component of Note 2247 with endpoint \(R_\alpha\), applying
\((R_\alpha-E)^s\) multiplies its pushforward measure by
\((R_\alpha-u)^s\).  A product over the finitely many candidate top
endpoints handles a signed sum without first deciding which component is
dominant.  In the conjugate-tuple matrix the operators must be installed
through the finite edge-union module of Note 2239, so that after every
embedding a positive-density subpacket uses its adapted algebraic
endpoint.

The remaining ELC theorem is now algebraic rather than analytic:

1. realize the rectangular convolution (1.3) inside the complete
   Pluecker shift window;
2. compute its maximal-minor Smith content after homogenization;
3. prove that the common \(V^s\) and binomial content are paid by the
   shared pivot reservoir only once;
4. retain the every-selection dichotomy after the constant-width
   redundancy.

The Jacobi--Selberg calculation proves that, if this integral lift is
installed, its **archimedean** surplus is strictly quadratic with an
explicit constant.  Note 2253 audits the factorial quotient in (2.3)
and shows that this universal surplus is repaid at finite places unless
the alleged relation supplies an additional, genuinely relation-specific
endpoint cancellation.

## 6. Verification

Run `python tools/check-note2250-endpoint-jacobi-lift.py`.
