# The normalized confluent exponential-jet determinant line costs at least one-half \(D^4\log D\)

## 1. The exact jet matrix

Fix distinct integer frequencies \(0,1,\ldots,J-1\), with multiplicities
\(m_0,\ldots,m_{J-1}\geq1\), and put

\[
 r=\sum_{j=0}^{J-1}m_j.
\]

Use the exponential-polynomial basis

\[
                         f_{j,k}(t)=t^ke^{jt},
 \qquad 0\leq j<J,\quad0\leq k<m_j.                  \tag{1.1}
\]

The first \(r\) normalized derivatives at zero form the square matrix

\[
 C_{q,(j,k)}
 ={f_{j,k}^{(q)}(0)\over q!}
 =[t^q]t^ke^{jt}
 =
 \begin{cases}
 j^{q-k}/(q-k)!,&q\geq k,\\
 0,&q<k,
 \end{cases}
 \quad0\leq q<r.                                      \tag{1.2}
\]

Clear the row denominators by

\[
                         A=\operatorname {diag}(0!,1!,\ldots,(r-1)!)C.
                                                               \tag{1.3}
\]

Then

\[
 A_{q,(j,k)}=q^{\underline{k}}j^{q-k}
 ={d^k\over dj^k}j^q,                                \tag{1.4}
\]

so \(A\) is the standard integral confluent Vandermonde matrix.

## 2. Determinant and exact reduced denominator

The confluent Vandermonde formula gives

\[
 \boxed{
 \det A=\pm V(\mathbf m),\qquad
 V(\mathbf m)=
 \prod_{j=0}^{J-1}\prod_{k=0}^{m_j-1}k!\,
 \prod_{0\leq j<h<J}(h-j)^{m_jm_h}.}                 \tag{2.1}
\]

Let

\[
                         P_r=\prod_{q=0}^{r-1}q!.
\]

Then

\[
                         \det C=\pm{V(\mathbf m)\over P_r},         \tag{2.2}
\]

and its reduced denominator is exactly

\[
 \boxed{B(\mathbf m)={P_r\over\gcd(P_r,V(\mathbf m))}.}             \tag{2.3}
\]

Prime by prime this is

\[
 v_p(B)=\max\left\{0,\
 \sum_{q=0}^{r-1}v_p(q!)
 -\sum_j\sum_{k=0}^{m_j-1}v_p(k!)
 -\sum_{j<h}m_jm_hv_p(h-j)\right\}.                  \tag{2.4}
\]

This valuation formula is the exact Smith-determinant answer.  It is
important to retain the gcd in (2.3): for a general multiplicity profile
\(V(\mathbf m)\) need not divide \(P_r\).  For example
\(\mathbf m=(2,1,1,2)\) gives \(P_r=34560\) and
\(V(\mathbf m)=1296\).

The Smith invariants of \(A\) refine (2.1), but the normalized map \(C\)
also contains the non-unimodular row scaling (1.3).  Therefore the Smith
form of \(A\) alone must not be quoted as the denominator of \(C\);
(2.3)--(2.4) are the correct reduced determinant lattice.

## 3. The balanced rectangle

For bidegrees \(d_X=K-1\), \(d_Y=L-1\), take

\[
                         m_0=\cdots=m_{L-1}=K,\qquad r=KL.          \tag{3.1}
\]

Write

\[
                         S(n)=\sum_{q=0}^{n-1}\log(q!).
\]

Since

\[
 \prod_{0\leq j<h<L}(h-j)=\prod_{h=1}^{L-1}h!,
\]

equation (2.1) becomes

\[
 \boxed{\log V=L\,S(K)+K^2S(L),\qquad \log P_r=S(KL).}              \tag{3.2}
\]

The Barnes-superfactorial asymptotic

\[
 S(n)={1\over2}n^2\log n-{3\over4}n^2+O(n\log n)                    \tag{3.3}
\]

therefore yields

\[
 \log{P_r\over V}
 ={1\over2}K^2L(L-1)\log K
 +O(K^2L\log L+KL\log(KL)).                         \tag{3.4}
\]

Because \(\gcd(P_r,V)\leq V\), the *reduced* denominator, not merely the
raw denominator, satisfies

\[
 \boxed{\log B\geq\log(P_r/V).}                                      \tag{3.5}
\]

In the balanced case \(K=L=D+1\),

\[
 \boxed{\log B\geq
 {1\over2}D^4\log D+O(D^4).}                         \tag{3.6}
\]

Thus the determinant-line (top exterior power) cost has leading coefficient
at least \(1/2\).  It is
strictly larger than the \(1/24\) allowance of Notes 1451--1452 by a
factor of at least twelve.  Any failure of \(V\mid P_r\) only makes the
reduced denominator larger, so no uncomputed Smith cancellation can
reverse this conclusion.

For rectangles through \(K,L\leq6\), exact computation happens to give
\(V\mid P_r\), so (3.4) is the observed exact main term.  The proof of the
\(1/2\) lower coefficient does not require extending that finite pattern
to all \(K,L\).

## 4. General dense multiplicity profiles

The same obstruction is profile-stable.  Suppose, as \(D\to\infty\),

\[
 J=O(D),\qquad \max_jm_j=O(D),\qquad
 r=A D^2+O(D) \quad(A>0),                             \tag{4.1}
\]

and impose the explicit logarithmic-energy condition

\[
 \sum_{0\leq j<h<J}m_jm_h
 \left|\log{h-j\over D}\right|=O(D^4).                \tag{4.2}
\]

This holds, for example, for bounded Riemann-sampled profiles.  Then

\[
 \log P_r=A^2D^4\log D+O(D^4).                        \tag{4.3}
\]

Moreover,

\[
 \sum_{j<h}m_jm_h
 ={1\over2}\left(r^2-\sum_jm_j^2\right)
 ={A^2\over2}D^4+O(D^3),                              \tag{4.4}
\]

while the within-frequency factorials have size only
\(O(D^3\log D)\).  Hence

\[
 \log V={A^2\over2}D^4\log D+O(D^4),                  \tag{4.5}
\]

and (3.5) gives

\[
 \boxed{\log B\geq{A^2\over2}D^4\log D+O(D^4).}       \tag{4.6}
\]

For the total-degree triangle of Note 1434,
\(m_j=D-j+1\), so \(A=1/2\) and

\[
                         \log B\geq{1\over8}D^4\log D+O(D^4).       \tag{4.7}
\]

Even this sparser profile has determinant-line cost at least three times
the \(1/24\) gate.

## 5. Exact small Smith data

The first balanced row-cleared Smith forms are:

\[
\begin{array}{c|c|l}
(K,L)&r&\operatorname {SNF}(A)\\ \hline
(1,1)&1&(1)\\
(2,2)&4&(1,1,1,1)\\
(3,3)&9&(1,1,1,1,2,2,4,16,16)\\
(4,4)&16&(1,1,1,1,2,2,2,2,16,48,48,48,288,864,7776,69984).
\end{array}                                                        \tag{5.1}
\]

Their products agree with (2.1).  These invariant factors are highly
nonuniform.  Their **product** controls the determinant line, but neither
their product nor the reduced denominator of \(\det C\) controls the
largest invariant factor, a selected cofactor, or the operator norm of
\(C^{-1}\).

This distinction is decisive.  Passing back to normalized derivatives
reinstates all row factorials in the top exterior power, so (3.6) remains
valid for a simultaneous determinant/volume scalarization.  Inverting the
map to recover one coefficient from the maximum of the derivative window
can pay only the largest relevant inverse coefficient.  Note 1465 proves
by Hermite cardinal polynomials that

\[
                  \log\|C^{-1}\|_\infty=\Theta(D^2\log D),          \tag{5.2}
\]

even though \(-\log|\det C|=\Theta(D^4\log D)\).  Exact small cases already
show the separation: for \(D=4,5\),
\(\log\max_{a,b}|(C^{-1})_{a,b}|\) is approximately \(51.65\) and \(82.73\),
respectively.

## 6. Relation to the earlier factorial-Schur matrices

This is not a new escape from Notes 1434 and 1447--1452.

1. For the total-degree multiplicities \(m_j=D-j+1\), \(C\) is exactly the
   consecutive true-log coefficient chart of Note 1434 after the
   unit-diagonal coordinate change \(x=\log(1+t)\).  Formula (2.2) is
   precisely Note 1434's confluent formula.
2. The mixed-radix rows of Notes 1430--1433 replace the consecutive rows
   \(0,\ldots,r-1\) by a sparse set.  Their generalized alternant is the
   factorial-Schur residual \(\Psi_D\); Note 1451 proves that even its full
   size cannot cancel the separate quartic ledger.
3. The integral matrix \(C_D\) of Note 1447 is the row-cleared residual
   matrix whose determinant is \(\Psi_D\), not the present consecutive
   confluent matrix \(A\).  Its theta/Smith interface therefore does not
   cancel the row-factorial cost in (1.3).

Thus the matrix in Note 1462 §7 has an exact arithmetic determinant line.
Its rectangular determinant coefficient is at least \(1/2\), and its
triangular coefficient at least \(1/8\), both above \(1/24\).  This closes
only an argument that takes the full determinant/top wedge as its scalar
arithmetic object.  It does **not** close the max-window recovery argument,
whose correct operator estimate is Note 1465.

## 7. Consequence

If an argument wedges all \(r\) normalized derivatives and applies an
adelic lower bound to that determinant line, then using unnormalized
derivatives merely moves the product of the \(q!\)'s into the comparison
lattice.  For this **full-wedge architecture**, the excess determinant
cost above the \(1/24\) scale is

\[
 \left({1\over2}-{1\over24}\right)D^4\log D
 ={11\over24}D^4\log D-O(D^4)                         \tag{7.1}
\]

in the rectangular scale (and \(1/12\) in the triangular scale).  More
precisely, if no earlier positive surplus is available and the final net
inequality must retain the full \(1/24\) gain of Note 1452, the new positive
contribution must be at least \(1/2+1/24=13/24\) in the rectangular scale,
or \(1/8+1/24=1/6\) in the triangular scale.

No such conclusion follows for an argument using
\(\max_{q<r}|f^{(q)}(0)/q!|\).  That argument needs a bound for a row or
operator norm of \(C^{-1}\), not the product of all Smith invariants.
Note 1465 supplies the quadratic-logarithmic Hermite-cardinal bound and is
therefore complementary, not contradictory, to the present volume audit.

The checker tools/check-confluent-exponential-jet-lattice.py verifies the
determinant, reduced valuation formula, exact Smith tables, the failure of
automatic divisibility for general profiles, and convergence of the
balanced determinant-line lower coefficient to \(1/2\).  It deliberately
does not use the determinant as a proxy for the inverse operator norm.
