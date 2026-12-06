# Note 1733. The first \(T=r-1\) star determinant has only collision factors

## 1. The canonical square star

Put

\[
 p=T=r-1.
\]

Order the \(r^2\) box columns by \((j,i)\).  Take as base chart

\[
 J_0=\{(i,0):0\le i<p\}\cup\{(i,p):0\le i\le p\}.          \tag{1.1}
\]

It has \(2p+1\) columns.  There are exactly

\[
 (p+1)^2-(2p+1)=p^2                                      \tag{1.2}
\]

columns outside \(J_0\).  Exchange the fixed column \((0,0)\) with each
outside column, and include \(J_0\) itself.  The normalized residuals have
degree at most

\[
 D=p^2,                                                    \tag{1.3}
\]

so their coefficient vectors form a canonical square matrix

\[
 P_p(\alpha,b)\in
 \mathbf Z[\alpha,b]^{(p^2+1)\times(p^2+1)}.               \tag{1.4}
\]

For \(p=3\), this is exactly the \(10\times10\) RREF-selected minor of the
\((r,T)=(4,3)\) packet in Notes 1725 and 1729.

## 2. Exact symbolic determinant for \(p=3\)

Direct exact bivariate elimination and factorization give

\[
\boxed{
\begin{aligned}
\det P_3(\alpha,b)
={}&2^{15}3^{13}\,
\alpha^{15}\cdot
(3\alpha-1)^9(3\alpha+1)^9\\
&\quad\cdot(3\alpha-2)^3(3\alpha+2)^3\,
b^{27}(b-1)^{36}.
\end{aligned}}                                             \tag{2.1}
\]

Here adjacent factors are multiplied.  Equivalently,

\[
 \det P_3
 =2^{15}3^{13}\alpha^{15}
   \prod_{\epsilon=\pm1}(3\alpha+\epsilon)^9
   \prod_{\epsilon=\pm1}(3\alpha+2\epsilon)^3
   b^{27}(b-1)^{36}.                                      \tag{2.2}
\]

Thus

\[
 \deg_\alpha\det P_3=39,\qquad
 \deg_b\det P_3=63,                                       \tag{2.3}
\]

and the integer constant is

\[
 52242776064=2^{15}3^{13}.                                \tag{2.4}
\]

There is no additional irreducible bivariate factor.

## 3. The two preceding cases

The same canonical construction gives

\[
 \det P_1=-\alpha(b-1)^2,                                 \tag{3.1}
\]

and

\[
 \det P_2
 =-2^5\alpha^5b^5(2\alpha-1)^2(2\alpha+1)^2(b-1)^{10}.
                                                               \tag{3.2}
\]

Equation (3.2) agrees with the independent low-side Schur--Pluecker
calculation in Note 1728.  The present checker reconstructs all three
matrices directly from the Laplace--Vandermonde residual formula rather
than importing that factorization.

## 4. Collision interpretation

For the extreme layers \(j=0\) and \(j=p\),

\[
 \beta_{i,0}=i,\qquad \beta_{i',p}=i'+p\alpha.
\]

Hence

\[
 p\alpha=d,\qquad |d|<p,                                  \tag{4.1}
\]

is an actual collision between suitable extreme-layer frequencies.  Every
\(\alpha\)-zero in (2.1), (3.1), and (3.2) lies on this collision divisor.
Not every collision in the entire box is forced to be a zero of this
particular minor; the statement concerns the extreme-layer divisor selected
by (1.1).

The remaining factors also have direct degeneracy meanings.  At \(b=0\)
the lower-node weights \(b^i\) collapse, while at \(b=1\) they lose their
\(i\)-separation.  For \(p=3\), exact specialized ranks are

\[
\begin{array}{c|ccccc}
 &\alpha=0&\alpha=1/3&\alpha=2/3&b=0&b=1\\ \hline
\operatorname {rank}P_3&3&4&7&0&3.
\end{array}                                                \tag{4.2}
\]

The determinant multiplicities are generally larger than the immediate
coranks, so rank specialization alone does not prove (2.1).

## 5. Finite factor-support conjecture

The three exact cases suggest the following deliberately limited
factor-support conjecture for the canonical square star:

\[
 \det P_p(\alpha,b)
 =C_p\,b^{u_p}(b-1)^{v_p}
   \prod_{d=-(p-1)}^{p-1}(p\alpha-d)^{e_{p,d}},             \tag{5.1}
\]

where \(C_p\in\mathbf Z\setminus\{0\}\),
\(u_p,v_p\ge0\), and \(e_{p,d}=e_{p,-d}>0\).

The observed data are

\[
\begin{array}{c|c|c|c|c}
p&C_p&u_p&v_p&(e_{p,0},e_{p,1},\ldots,e_{p,p-1})\\ \hline
1&-1&0&2&(1)\\
2&-2^5&5&10&(5,2)\\
3&2^{15}3^{13}&27&36&(15,9,3).
\end{array}                                                \tag{5.2}
\]

Three values do not determine formulas for the exponents or \(C_p\).
Equation (5.1) is a conjecture, not an induction theorem.  Note 1735's
degree-residue block decomposition gives a plausible route to the next
factorizations, but does not by itself prove (5.1).

## 6. Arithmetic meaning and limitation

The absence of a mysterious irreducible factor at \(p=3\) is useful: the
selected determinant's exceptional locus is explained entirely by node
collisions and the two elementary \(b\)-degeneracies.  This is stronger
structure than generic coefficient-matrix inversion sees.

It does not yet prove an additive inverse-height bound.  Evaluating (5.1)
at fixed algebraic \((\alpha,b)\) charges the heights of
\(p\alpha-d\), \(b\), and \(b-1\) with the displayed multiplicities.
Those multiplicities already grow in (5.2).  A short certificate still
requires cancellations between this determinant and the appropriate
adjugate coordinates, or a block inverse which never pays the full product.

Thus (2.1) is exact positive evidence for a structured inverse, but not the
height theorem requested after Note 1729.  No statement for \(p\ge4\), no
asymptotic factorization, and no Schanuel consequence is claimed.

## 7. Reproducible exact check

tools/check-t-equals-r-minus-one-determinant.py builds \(P_p\) directly for
\(p=1,2,3\), proves (2.1), (3.1), and (3.2) by exact symbolic determinant
comparison, checks all degrees and constants, and verifies the specialized
rank table (4.2).  It uses neither floating point nor guessed interpolation.
