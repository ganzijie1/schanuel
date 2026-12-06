# The cusp jet realizes all Smith gain but the mixed target determinant expands

## The Smith volume has an exact cusp minor

Let

\[
V_j=Q^{m-j}\widetilde G_{6+6j},
\qquad0\le j\le m,
\]

and let (\Delta_m) be the product of the Smith factors of their integral
coefficient matrix.  Form the cusp Hasse matrix

\[
C_m=\left(
\frac1{a!}\frac{d^a}{d\lambda^a}V_j(1)
\right)_{0\le a,j\le m}.
\]

For every (1\le m\le10), exact calculation gives

\[
\boxed{|\det C_m|=\Delta_m.}
\]

Thus one explicit cusp-jet Pluecker coordinate realizes the complete
finite index of the multilevel theta lattice.  There is no hidden finite
gain beyond the cusp multiplicity flag, and no Smith factor has been lost
in passing to jets.

Equivalently, define the rational Newton basis (W_s) by

\[
\partial_\lambda^{[a]}W_s(1)=\delta_{a,s}.
\]

The determinant of its change-of-basis matrix is (1/\Delta_m), and the
verified (F)-adic flag gives

\[
W_s=F^sU_s.
\]

The equality between the cusp determinant and Smith volume, together with
the divisibility of every (W_s), is checked in
`check-mixed-newton-gauss-manin.py`.

## Coupling the flag to the logarithm-product zero

Let

\[
H(\lambda)=2A(\lambda)^2-A(\lambda)B(\lambda)-q.
\]

Under the hypothetical algebraic relation, (H(b)=0) at (b=-1/2), and
Note 383 gives

\[
H'(b)=\frac23\log864.
\]

Pair cusp order (s) with complementary target multiplicity (m-s):

\[
\Psi_s=W_sH^{m-s}.
\]

The target Hasse-jet matrix of the (\Psi_s), with derivative orders
(0,\ldots,m), is triangular after reversing the columns.  Its determinant
is

\[
\det J_b(\Psi_0,\ldots,\Psi_m)
=\pm H'(b)^{S_m}\prod_{s=0}^mW_s(b),
\]

where

\[
S_m=\frac{m(m+1)}2.
\]

Since

\[
F(1,b)=b(1-b)=-\frac34,
\]

this becomes the exact factorization

\[
\boxed{
|\det J_b|
=\left(\frac{\log864}{2}\right)^{S_m}
\prod_{s=0}^m|U_s(b)|.
}
\]

This is the sought formal coupling between the full theta multiplicity
flag and the length-lowering Gauss--Manin boundary.  It uses the complete
Smith-normalized Newton basis, not an assumed differential stability of
the endpoint ideal.

## The sign of the resulting metric

Unfortunately,

\[
\frac{\log864}{2}=3.380\ldots>1.
\]

Moreover the exact algebraic residuals also expand.  In the computed
range,

\[
\log\prod_{s=0}^m|U_s(-1/2)|
\]

starts at (3.817\ldots) for (m=1) and reaches
(80.383\ldots) for (m=10).  Thus both factors in the boxed target
determinant have the wrong archimedean sign.

**FINITE-RANGE THEOREM.** Through ten levels, the cusp jet captures the
entire Smith gain exactly, and the fully coupled theta/Gauss--Manin target
determinant is expanding after that gain is removed.

**BARRIER.** More finite divisibility in the same cusp flag cannot repair
the construction: all of it is already charged by (\det C_m).  Ordinary
target derivatives expose the nonzero logarithmic boundary but do not
make it small.

**REVISED LIVE TARGET.** Insert an analytic smallness mechanism before the
target jet, such as an artificial-cusp integral or a Green kernel, while
retaining the exact cusp Newton normalization.  It must reduce the factor
(\log864/2) and the algebraic values (U_s(b)) without reintroducing an
equal finite denominator cost.  This is now a metrized comparison problem,
not a missing-rank or missing-Smith-factor problem.
