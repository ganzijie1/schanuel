# Arbitrary coefficient charts are factorial-Schur, and small row perturbations stay quartic

## 1. Every raw coefficient chart has one partition

Put

\[
 \mathcal S_D=\{(i,j):i+j\leq D\},\qquad
 N=\binom{D+2}{2},\qquad m_j=D-j+1,
\]

and let

\[
 f_{i,j}(t)=\log(1+t)^i(1+t)^j.
\]

Choose arbitrary distinct coefficient rows

\[
 0\leq s_1<s_2<\cdots<s_N
\]

and write \(\Delta_R=\det([t^{s_r}]f_{i,j})\), with the columns ordered
first by \(j\) and then by \(i\).  Define

\[
 \lambda_a=s_{N+1-a}-(N-a)\quad(1\leq a\leq N).       \tag{1.1}
\]

The strict increase of the rows says exactly that \(\lambda\) is a
partition.  Its size is the total row excess

\[
 |\lambda|=\sum_{r=1}^N s_r-\binom N2.                \tag{1.2}
\]

This is the natural parameter space for *all* raw coefficient-row
Pluecker charts, not only the mixed-radix chart.

## 2. Exact confluent factorial-Schur formula

Set \(x=\log(1+t)\).  Since \(d/dt=e^{-x}d/dx\),

\[
 [t^s]f_{i,j}(t)
 ={1\over s!}\left.
   \left({d\over dx}\right)^{\!\underline{s}}
   x^i e^{jx}\right|_{x=0}
 ={1\over s!}{d^i\over dz^i}z^{\underline{s}}\bigg|_{z=j}. \tag{2.1}
\]

Here \(z^{\underline{s}}=z(z-1)\cdots(z-s+1)\).  The generalized
confluent alternant identity therefore gives

\[
 \boxed{
 \Delta_R={V_D\over\prod_{r=1}^N s_r!}
            s_\lambda(X_D\mid a)},                    \tag{2.2}
\]

up to the one fixed sign caused by the chosen row/column convention, where

\[
 X_D=(0^{m_0},1^{m_1},\ldots,D^{m_D}),\qquad a_q=q-1,
\]

and

\[
 V_D=\prod_{j=0}^D\prod_{i=0}^{m_j-1}i!\,
     \prod_{0\leq j<k\leq D}(k-j)^{m_jm_k}.           \tag{2.3}
\]

In particular, the endpoint is nonzero precisely when the indicated
factorial-Schur integer is nonzero.  When it is nonzero, integrality gives
the unconditional size bound

\[
 \boxed{|\Delta_R|\geq {V_D\over\prod_r s_r!}.}        \tag{2.4}
\]

Thus changing coefficient rows does not leave the Schur problem; it merely
changes its partition.

## 3. A broad all-\(D\) nonzero cone

The column-crossing argument of Note 1432 is not special to its staircase.
For every tableau, all its nonzero factors have sign \((-1)^{|\lambda|}\).
Moreover, if

\[
 \boxed{\max_{\lambda_i>0}(i+\lambda_i)\leq N-D,}     \tag{3.1}
\]

then the explicit tableau

\[
                         T_0(i,j)=i+j+D                \tag{3.2}
\]

fits in \(\{1,\ldots,N\}\), and every one of its factors is strictly
negative.  Consequently

\[
 \boxed{(-1)^{|\lambda|}s_\lambda(X_D\mid a)>0}       \tag{3.3}
\]

for every partition in the cone (3.1).

The largest partition in this cone is

\[
 \lambda_i=N-D-i\quad(1\leq i\leq N-D-1).
\]

Its coefficient rows are particularly simple:

\[
 R_D^{\max}=\{0,1,\ldots,D\}\cup
 \{D+2,D+4,\ldots,2N-D-2\}.                           \tag{3.4}
\]

This supplies a genuinely different, true-log, all-\(D\) nonzero endpoint
family.  It is not arithmetically better in the first exact cases: its
logarithmic reduced denominators for \(D=1,2,3,4,5\) are approximately

\[
 1.099,\quad10.674,\quad55.737,\quad174.392,\quad421.576,
\]

against \(D^3\log(D+1)=0.693,8.789,37.430,103.004,223.970\).
These finite values are diagnostic only; they are not used as an
asymptotic no-go.

## 4. Perturbing the consecutive chart cannot reach cubic height

Let \(\Delta_0=u_D/q_D\) be the reduced consecutive-row determinant.
Equation (2.2) gives the exact comparison

\[
 \Delta_R=\Delta_0\,
 {s_\lambda(X_D\mid a)\over L_R},\qquad
 L_R={\prod_r s_r!\over\prod_{r=0}^{N-1}r!}\in\mathbf Z. \tag{4.1}
\]

Prime by prime, division by the integer \(L_R\) cannot cancel a denominator
prime of \(\Delta_0\).  Hence

\[
 \operatorname{den}(\Delta_R)
 \geq {q_D\over\gcd(q_D,s_\lambda(X_D\mid a))}
 \geq {q_D\over|s_\lambda(X_D\mid a)|}.              \tag{4.2}
\]

For the positive cone (3.1), every tableau factor has absolute value at
most \(2N\), and the number of tableaux is at most \(N^{|\lambda|}\).
Therefore

\[
 0<|s_\lambda(X_D\mid a)|\leq(2N^2)^{|\lambda|}.      \tag{4.3}
\]

For every prime \(N/2<p<N\) with \(p>D\), the numerator (2.3) is prime to
\(p\), while \(\prod_{r=0}^{N-1}r!\) contains \(p^{N-p}\).  The prime
number theorem thus gives

\[
                         \log q_D=\Omega(N^2)=\Omega(D^4). \tag{4.4}
\]

Combining (4.2)--(4.4) proves, under the sign-cone hypothesis (3.1), the
useful uniform exclusion

\[
 \boxed{|\lambda|=o(D^4/\log D)\quad\Longrightarrow\quad
        \log\operatorname{den}(\Delta_R)=\Omega(D^4).} \tag{4.5}
\]

In particular every bounded, one-row, or total \(O(D^3)\) perturbation of
the consecutive chart still misses \(O(D^3\log D)\).  Any low-denominator
raw chart in this sign-controlled cone must have a *macroscopic* Schur
shape of size at least order \(D^4/\log D\).  This explains why the good
small-degree one-row exchanges in Note 1434 cannot persist asymptotically.

## 5. Macroscopic shapes do not create analytic collision credit

One might hope that the forced high rows of a macroscopic shape pay for
themselves through the logarithmic tail.  This fails for every individual
surviving terminal term, independently of the row shape.

Let a terminal assignment have tail labels \(a_r\), tail order \(T=D+2\),
and residual coefficient indices

\[
 u_r=s_r-Ta_r\geq0.
\]

Inside a fixed terminal class \(a\), a nonzero wedge forces the \(u_r\) to
be distinct.  If that class has size \(n_a\), then

\[
 \sum_{r:a_r=a}u_r\geq\binom{n_a}{2}.                 \tag{5.1}
\]

Summing gives the exact universal inequality

\[
 \boxed{W:=T\sum_ra_r+\sum_a\binom{n_a}{2}
       \leq\sum_rs_r=:S.}                            \tag{5.2}
\]

Thus coefficient extraction consumes all tail-plus-collision order in
every surviving term.  Row-dependent radii do not alter this conclusion:
the alternant support function is bounded by the same distinct residual
indices.  The remaining tail cofactor can save at most

\[
 \left(\sum_ra_r\right)\log T\leq {S\over T}\log T.  \tag{5.3}
\]

For rows in an \(O(D^2)\) reservoir, \(S=O(D^4)\), so (5.3) is only
\(O(D^3\log D)\).  It cannot repair a quartic denominator left by (4.5).

## 6. Boundary left open

This audit finds a new all-\(D\) nonzero family but closes the easy way of
using it:

1. arbitrary raw charts are exactly factorial-Schur charts;
2. all sign-controlled charts within \(o(D^4/\log D)\) row excess retain a
   quartic reduced denominator;
3. every surviving tail term has nonpositive net Cauchy radius credit;
4. the tail cofactor is at most cubic-logarithmic in a quadratic reservoir.

The only coefficient-row possibility not excluded here is a macroscopic
partition \(|\lambda|=\Omega(D^4/\log D)\) whose factorial-Schur integer
simultaneously cancels almost all factorial primes.  That is a genuinely
new global valuation theorem, not a perturbation of the consecutive or
mixed-radix chart.  Alternatively one must leave raw coefficient
extraction and use a normalized interpolation functional or the
principal-parts/Arakelov route of Note 1452.

`tools/check-arbitrary-coefficient-factorial-schur.py` verifies (1.1)--(2.2)
on exact arbitrary row sets, the positive cone and maximal family, the
denominator comparison, and the termwise collision inequality.
