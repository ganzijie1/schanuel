# Note 2259. Three-sheet cross-elimination preserves a full rational Cauchy kernel

## 1. Why the full Weyl filter is too strong

The operator of Note 2258 kills every characteristic mode
\(1,3,3/2,-2,2\).  Substituting the exact rational parts of the moments
shows

\[
 (\mathcal W\mathcal M)(i,j)=u_i                 \tag{1.1}
\]

independent of \(j\).  Hence every finite filtered interior of order
greater than one has determinant zero.  Rationality was achieved by
destroying the Cauchy rank.

## 2. Cross-eliminate only the two logarithmic channels

For \(r\in\{1/3,2/3,-1/2,1/2\}\), put

\[
 J_r(i,j)=r^iI_r(i,j),\qquad
 q_r(d)=1-r^{-d},\qquad d=j-i.                     \tag{2.1}
\]

Off the diagonal, the logarithmic part of \(J_r\) is

\[
 \frac{q_r(d)}d\operatorname {Li}_1(r).            \tag{2.2}
\]

Use the three sheets

\[
 r_1=1/3,qquad r_2=2/3,qquad r_4=1/2.            \tag{2.3}
\]

Their \((\log2,\log3)\)-coefficient vectors are

\[
 v_1=(-1,1),\qquad v_2=(0,1),\qquad v_4=(1,0),
 \qquad v_1-v_2+v_4=0.                            \tag{2.4}
\]

Define, for \(i\ne j\),

\[
 \boxed{
 K(i,j)=
 q_{r_2}(d)q_{r_4}(d)J_{r_1}(i,j)
 -q_{r_1}(d)q_{r_4}(d)J_{r_2}(i,j)
 +q_{r_1}(d)q_{r_2}(d)J_{r_4}(i,j),}              \tag{2.5}
\]

and put \(K(i,i)=0\).  Each logarithmic coefficient in (2.5) is the
common product

\[
 \frac{q_{r_1}(d)q_{r_2}(d)q_{r_4}(d)}d
\]

times \(v_1-v_2+v_4\), so it vanishes exactly.  Therefore

\[
 \boxed{K(i,j)\in\mathbf Q\quad\text{for all }i,j\ge0.}           \tag{2.6}
\]

Unlike the full annihilator, this construction removes only the
two-dimensional logarithmic boundary space, not all exponential modes.

## 3. Two-sided diagonal realization

Pointwise multiplication by \(q_r(j-i)\) is an algebraic two-sided
operation:

\[
 q_r(j-i)A_{ij}
 =A_{ij}-r^iA_{ij}r^{-j}.                           \tag{3.1}
\]

Thus each product in (2.5) is a composition of differences between a
matrix and rational diagonal conjugates of that matrix.  No
entry-dependent transcendental coefficient is used, and denominators
involve only powers of \(2\) and \(3\).

## 4. Exact symmetrization

Since \(I_r(i,j)=I_r(j,i)\) and
\(q_r(-d)=-r^dq_r(d)\), every term of (2.5) satisfies the same reversal
factor.  As

\[
 r_1r_2r_4=1/9,
\]

we get

\[
 \boxed{K(i,j)=9^{j-i}K(j,i).}                     \tag{4.1}
\]

Consequently the matrix

\[
 S(i,j)=9^iK(i,j)                                  \tag{4.2}
\]

is rational symmetric.  This reduces nonvanishing to a symmetric finite-
section problem rather than an arbitrary nonsymmetric determinant.

## 5. Exact finite evidence and the remaining theorem

Let

\[
 K_n=(K(i,j))_{0\le i,j<n}.                        \tag{5.1}
\]

Exact fraction elimination gives

\[
 \det K_n\ne0\qquad(2\le n\le18).                 \tag{5.2}
\]

No floating-point decision is used.  The signs vary, so ordinary
positive definiteness is not the explanation.

The next target is:

> **Cross-kernel nonvanishing.** Prove \(\det K_n\ne0\) on an infinite
> cofinal set of \(n\), ideally every sufficiently large prime.

Possible mechanisms are a displacement-rank recurrence, a fixed-prime
residue-block factorization as in the Catalan paper, or a sign-regular
indefinite Gram representation.  Once this is proved, the target boundary
\(\mathcal M(0,0)=\log2\log3\) can be attached by a finite Schur
complement without sacrificing the growing rational body.

## 6. Verification

Run `python tools/check-note2259-three-sheet-cross-kernel.py`.

