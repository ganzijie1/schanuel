# Tensoring classical e and log-2 Pade packets has no resultant slope

## 1. Scope

This note compares the classical diagonal Hermite--Pade linear forms for
\(e\) with the diagonal Pade linear forms for \(\log 2\).  It asks whether
their tensor product can contradict an arbitrary fixed relation

\[
 P(e,\log2)=0,
 \qquad P\in\mathbf Z[X,Y]\setminus\{0\}.                    \tag{1.1}
\]

The answer for the plain tensor product is negative.  Finite tensor
determinants do give exact common nonvanishing, but their determinants,
heights, and remainders all factor.  There is no new slope beyond the two
one-variable packets.

The word ``optimal'' below refers to the exact \(n\)-th-root asymptotics of
these classical diagonal packets, not to a claim that they are the best
approximations known in every irrationality-measure problem.

## 2. The classical diagonal packet for e

Define

\[
 Q_m(z)=\sum_{k=0}^m(-1)^k\binom{2m-k}{m}\frac{z^k}{k!},
 \qquad P_m(z)=Q_m(-z).
\]

The standard Hermite remainder is

\[
 Q_m(z)e^z-P_m(z)
 =\frac{(-1)^m z^{2m+1}}{(m!)^2}
   \int_0^1 e^{tz}t^m(1-t)^m\,dt.                            \tag{2.1}
\]

At \(z=1\), put

\[
 q_m=m!Q_m(1),\qquad p_m=m!P_m(1),
 \qquad \varepsilon_m=q_me-p_m.
\]

Then \(p_m,q_m\in\mathbf Z\), and

\[
 |\varepsilon_m|
 =\frac1{m!}\int_0^1 e^t[t(1-t)]^m\,dt.
\]

Laplace's principle and the unique maximum \(t(1-t)=1/4\) give

\[
 \lim_{m\to\infty}(m!|\varepsilon_m|)^{1/m}=\frac14,
 \qquad
 A_e(m):=-\log|\varepsilon_m|
 =m\log m+(\log4-1)m+O(\log m).                              \tag{2.2}
\]

Moreover

\[
 Q_m(1)\sim e^{-1/2}\binom{2m}{m},
 \qquad
 P_m(1)\sim e^{1/2}\binom{2m}{m},
\]

so Stirling's formula gives the integer coefficient height

\[
 H_e(m):=\log\max(|p_m|,|q_m|)
 =m\log m+(\log4-1)m+O(\log m).                              \tag{2.3}
\]

Thus the integer remainder and the coefficient height have the same
leading \(m\log m\) scale:

\[
 A_e(m)=H_e(m)+O(\log m).                                    \tag{2.4}
\]

The \(e\)-packet is close to slope one, but does not have an unbounded
smallness-to-height surplus.

## 3. The diagonal packet for log 2

Let \((A_n(Z),B_n(Z))\) be the diagonal Pade pair for \(\log(1-Z)\), normalized
as in Rivoal's upper-Pade-table formula:

\[
 B_n(Z)\log(1-Z)-A_n(Z)=R_n(Z),
 \qquad \operatorname {ord}_{Z=0}R_n\geq2n+1,                \tag{3.1}
\]

with \(B_n\in\mathbf Z[Z]\) and \(d_nA_n\in\mathbf Z[Z]\), where

\[
 d_n=\operatorname {lcm}(1,\ldots,n).
\]

The exact formulas are

\[
 Z^nB_n(1/Z)=\frac1{n!}
 \left(\frac d{dZ}\right)^n[Z^n(1-Z)^n]
 =P_n^{\mathrm{Leg}}(1-2Z),                                  \tag{3.2}
\]

and

\[
 R_n(Z)=Z^{2n+1}\int_0^1
 \frac{t^n(1-t)^n}{(Zt-1)^{n+1}}\,dt.                       \tag{3.3}
\]

At \(Z=-1\), put

\[
 s_n=d_nB_n(-1),\qquad r_n=d_nA_n(-1),
 \qquad \eta_n=s_n\log2-r_n=d_nR_n(-1).                     \tag{3.4}
\]

The coefficient satisfies \(B_n(-1)=(-1)^nP_n^{\mathrm{Leg}}(3)\), and therefore

\[
 \lim_{n\to\infty}|B_n(-1)|^{1/n}=3+2\sqrt2.                \tag{3.5}
\]

The exponential rate of the remainder follows from maximizing

\[
 \frac{t(1-t)}{1+t}
\]

at \(t=\sqrt2-1\).  Its maximum is \(3-2\sqrt2\).  Together with
\(\log d_n=n+o(n)\), this gives

\[
 \begin{aligned}
 -\log|\eta_n|
   &=\bigl(\log(3+2\sqrt2)-1\bigr)n+o(n),\\
 H_\ell(n):=\log\max(|r_n|,|s_n|)
   &=\bigl(1+\log(3+2\sqrt2)\bigr)n+o(n).                    \tag{3.6}
 \end{aligned}
\]

Numerically, the smallness and height rates are

\[
 a_\ell=0.762747174\ldots,
 \qquad h_\ell=2.762747174\ldots,
 \qquad a_\ell/h_\ell=0.276079\ldots.                       \tag{3.7}
\]

These formulas are the diagonal \(p=q=n\), \(Z=-1\) specialization of
Rivoal's exact Pade formulas.  They are stronger than the raw
\(t^n(1-t)^n/(1+t)\) integral, whose denominator clearing would unnecessarily
use \(d_{2n}\).

## 4. Direct elimination against a hypothetical relation

Let

\[
 u_m=\frac{p_m}{q_m},\qquad v_n=\frac{r_n}{s_n},
\]

and suppose \(P\) in (1.1) has bidegree \((d_x,d_y)\), with both degrees
positive.  If \(P(u_m,v_n)\ne0\), integrality gives

\[
 |P(u_m,v_n)|\geq |q_m|^{-d_x}|s_n|^{-d_y}.                  \tag{4.1}
\]

Because \(P(e,\log2)=0\), a fixed compact-neighborhood mean-value bound
gives

\[
 |P(u_m,v_n)|
 \leq C_P\left(\frac{|\varepsilon_m|}{|q_m|}
                  +\frac{|\eta_n|}{|s_n|}\right).           \tag{4.2}
\]

Combining (4.1)--(4.2), a contradiction would require both

\[
 \begin{aligned}
 (d_x-1)H_e(m)+d_yH_\ell(n)-A_e(m)&\longrightarrow-\infty,\\
 d_xH_e(m)+(d_y-1)H_\ell(n)-a_\ell n&\longrightarrow-\infty,
                                                                    \tag{4.3}
 \end{aligned}
\]

There is no choice of \(m,n\to\infty\) satisfying (4.3).  If \(d_y\geq2\),
the second line contains
\((d_y-1)h_\ell n-a_\ell n\), which is positive because
\(h_\ell>a_\ell\).  If \(d_y=1\) and \(d_x\geq2\), the first line, together
with (2.4), leaves at least the positive term \(H_\ell(n)-O(\log m)\) in
the borderline case \(d_x=2\), while the second line forces \(n\) large
enough to dominate \(d_xH_e(m)\); the two requirements are incompatible.
The sole remaining mixed case is \((d_x,d_y)=(1,1)\), where (4.3) would
require simultaneously

\[
 h_\ell n<A_e(m)+o(m+n),
 \qquad
 H_e(m)<a_\ell n+o(m+n).
\]

But \(A_e(m)=H_e(m)+O(\log m)\) and \(a_\ell<h_\ell\), so these inequalities
are incompatible.  Hence even an independently guaranteed nonzero value
\(P(u_m,v_n)\) has no resultant slope.

## 5. Exact tensor determinants

Use two adjacent levels and set

\[
 M_e=\begin{pmatrix}q_m&-p_m\\q_{m+1}&-p_{m+1}\end{pmatrix},
 \qquad
 M_\ell=\begin{pmatrix}s_n&-r_n\\s_{n+1}&-r_{n+1}\end{pmatrix}.
\]

Their Kronecker product acts on the monomial vector

\[
 (e\log2,e,\log2,1)^T
\]

and gives the four product remainders

\[
 (\varepsilon_i\eta_j)_{i\in\{m,m+1\},\,j\in\{n,n+1\}}.
\]

The exact determinant is

\[
 \det(M_e\otimes M_\ell)=\det(M_e)^2\det(M_\ell)^2\ne0.     \tag{5.1}
\]

Thus the four bilinear forms are independent, but their nonvanishing is
entirely inherited from the two one-variable pairs.  The adjugate cost in
recovering \((1,e,\log2,e\log2)\) inherits the same factorial and Pade
heights, so (5.1) creates no surplus.

There is a more general common-nonvanishing statement.  Choose distinct
levels \((m_0,\ldots,m_{d_x})\) and \((n_0,\ldots,n_{d_y})\).  The evaluation
matrix of the monomials \(X^aY^b\), \(0\leq a\leq d_x\),
\(0\leq b\leq d_y\), on the Cartesian grid \((u_{m_i},v_{n_j})\) is a
Kronecker product of two Vandermonde matrices.  Hence

\[
 \det V=
 \prod_{i<i'}(u_{m_{i'}}-u_{m_i})^{d_y+1}
 \prod_{j<j'}(v_{n_{j'}}-v_{n_j})^{d_x+1},                  \tag{5.2}
\]

up to the declared row/column-order sign.  It is nonzero once the selected
rational approximants are distinct.  Therefore no polynomial of the given
bidegree vanishes on the whole grid.

Equation (5.2) solves finite common nonvanishing, but not its arithmetic
cost: after clearing denominators, it is exactly the product of the two
one-variable Vandermonde determinants.  Symmetric powers and larger tensor
grids multiply smallness and height by the same degree scale, leaving the
deficit in Section 4 unchanged.

## 6. What a multilevel theta determinant would have to add

A useful multilevel theta/interpolation determinant cannot have a leading
matrix equivalent over the integral coefficient lattice to

\[
 V_e\otimes V_\ell
\]

or to symmetric powers of \(M_e\otimes M_\ell\).  Such matrices already
provide rank and common nonvanishing, but no improved slope.

The missing gain must be genuinely mixed.  Concretely, one needs a packet
\(Q_{N,k}(X,Y)\in\mathbf Z[X,Y]\) such that:

1. for every fixed irreducible \(P(X,Y)\) involving both variables, the
   restrictions of a bounded selected subpacket to \(P=0\) have a nonzero
   resultant for all sufficiently large \(N\);
2. the logarithmic height of that resultant is smaller than the sum of the
   separate Hermite factorial cost and logarithmic Pade cost by an amount
   comparable with the interpolation volume;
3. the values \(Q_{N,k}(e,\log2)\) retain the corresponding mixed analytic
   decay.

The first item alone is not enough: the Cartesian Vandermonde already has
it.  The required theorem is an integral, non-Kronecker common-nonvanishing
statement with a strict height surplus.  A theta lift could contribute only
if its cross-level principal symbol has this property; a determinant that
triangularizes back to the tensor product cannot improve (4.3).

## 7. Conclusion

The classical packets have exact rates

\[
 \begin{array}{c|c|c}
 &-\log|\text{integer remainder}|&\log\text{coefficient height}\\ \hline
 e&m\log m+(\log4-1)m+O(\log m)
       &m\log m+(\log4-1)m+O(\log m)\\
 \log2&(\log(3+2\sqrt2)-1)n+o(n)
       &(1+\log(3+2\sqrt2))n+o(n).
 \end{array}
\]

Their tensor product has exact finite nonvanishing but no net elimination
margin, even for a hypothetical bilinear relation.  This does not rule out
a genuinely coupled Hermite--Pade or theta construction.  It rules out
claiming progress from a simple product of the two classical approximants.

The companion checker
`tools/check-exp-log2-tensor-pade-determinant.py` verifies the exact Pade
orders, integrality, adjacent determinants, Kronecker identity, and a
finite Cartesian Vandermonde factorization.

## Primary references

* M. Prevost and T. Rivoal, *Remainder Pade Approximants for the
  Exponential Function*, Constructive Approximation 25 (2007), 109--123,
  DOI 10.1007/s00365-006-0635-6.
* T. Rivoal, *Convergents and irrationality measures of logarithms*,
  Revista Matematica Iberoamericana 23 (2007), 931--952,
  DOI 10.4171/RMI/519, especially Lemma 1.
* T. Rivoal, *Simultaneous Pade approximants to the Euler, exponential and
  logarithmic functions*, Journal de Theorie des Nombres de Bordeaux 27
  (2015), 565--589, DOI 10.5802/jtnb.914.  This supplies genuine
  simultaneous-function context, but does not turn the decomposable packet
  above into an algebraic-independence theorem for \(e,\log2\).
