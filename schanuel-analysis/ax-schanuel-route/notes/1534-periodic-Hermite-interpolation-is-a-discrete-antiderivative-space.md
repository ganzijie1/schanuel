# Periodic Hermite interpolation is a discrete-antiderivative space

## 1. Statement

Fix integers \(s\geq1\) and \(m\geq1\), put
\[
 W_{s,m}(K)=\prod_{k=0}^{s-1}(K-k)^m,
 \qquad \Delta H(K)=H(K+1)-H(K),
\]
and let \(V_{s,m}\) be the space of polynomials \(H\), of degree
strictly less than \((s+1)m\), whose order-\((m-1)\) jets at
\(0,1,\ldots,s\) are all equal after translation to the origin.

Then
\[
 H\in V_{s,m}
 \quad\Longleftrightarrow\quad
 W_{s,m}\mid\Delta H .                                      \tag{1.1}
\]
Moreover, difference induces an isomorphism
\[
 V_{s,m}/\mathbf Q
   \xrightarrow{\ \sim\ }
 \mathbf Q[K]_{\leq m-2},
 \qquad H\longmapsto {\Delta H\over W_{s,m}}.                \tag{1.2}
\]
For \(B\ne0\), if \(d=\deg B\), the normalized discrete primitive
\(H(0)=0\), \(\Delta H=W_{s,m}B\), satisfies
\[
 \deg H=sm+d+1,
 \qquad
 [K^{sm+d+1}]H={ [K^d]B\over sm+d+1}.                        \tag{1.3}
\]
Consequently a degree-echelon basis of \(V_{s,m}\) has degrees
\[
 0,\ sm+1,\ sm+2,\ldots,\ sm+m-1=(s+1)m-1.                  \tag{1.4}
\]

## 2. Proof

Equality of the translated jets at consecutive nodes \(k,k+1\) says
exactly that \(\Delta H\) vanishes to order at least \(m\) at \(k\).
For \(k=0,\ldots,s-1\), the factors \((K-k)^m\) are pairwise
coprime, proving (1.1).

If \(\deg H<(s+1)m\), then \(\deg\Delta H\leq(s+1)m-2\).
After division by the monic degree-\(sm\) polynomial \(W_{s,m}\), the
quotient has degree at most \(m-2\).  The kernel of \(\Delta\) consists
of constants.  Conversely every polynomial has a polynomial discrete
antiderivative, so every \(W_{s,m}B\), \(\deg B\leq m-2\), gives an
element of \(V_{s,m}\).  This proves (1.2).

Finally, if \(H=cK^n+\cdots\), then
\(\Delta H=ncK^{n-1}+\cdots\).  Since \(W_{s,m}\) is monic, comparison
with \(W_{s,m}B\) proves (1.3), and (1.4) follows.

## 3. The one-fibre filtered rank problem in its smallest form

Let \(A=H\bmod K^m\) be the common local jet.  If the allowed local
columns are \(K,K^2,\ldots,K^R\), while the top \(w\) coefficients
must vanish, then (1.3) changes the filtered rank problem on this one
fibre into the injectivity assertion
\[
 \left\{
 B:\deg B\leq m-w-2,
 \quad
 \bigl(\Delta^{-1}(W_{s,m}B)\bmod K^m\bigr)
       \in\langle K,\ldots,K^R\rangle
 \right\}=0.                                                  \tag{3.1}
\]
Thus the one-fibre problem is a concrete Birkhoff
interpolation/subresultant problem between two degree flags.  It no
longer requires the full Hermite inverse matrix.

The global Ferrers matrix is not a direct sum of these one-fibre
problems: Newton interpolation in the parameter \(s\) couples the
fibres.  Consequently (3.1) is a local factorization of the global
matrix, not by itself an equivalent proof of global primitive rank.
After inserting the monic \(G_v\) transition, the remaining all-degree
object is a coupled family of these flag subresultants.

This reformulation also locates the arithmetic obstruction.  On the
monomial coefficient lattice, \(\Delta\) is triangular with diagonal
\(1,2,\ldots,n\); multiplication by the monic \(W_{s,m}\) is unit
triangular on the degree flag.  The possible new prime divisors therefore
enter through the discrete-antidifference indices
\[
 sm+1,sm+2,\ldots,sm+m-1,                                    \tag{3.2}
\]
and through the low-jet/high-degree flag intersection, not through the
Hermite CRT denominators themselves.  In the binomial basis
\(\Delta\binom K{j+1}=\binom K j\), so (3.2) is precisely the cost of
returning from the divided-power lattice to the integral monomial/Hasse
lattice.

## 4. What computation can and cannot prove

The accompanying exact checker verifies (1.1)--(1.4), the quotient-basis
isomorphism, and reconstruction by Bernoulli-polynomial antidifference in
a finite box.  Those computations audit the formula; they are not an
all-\(D\) proof of (3.1).  The local all-degree target is the
\(D\)-smoothness of the explicit flag-subresultant/Fitting ideal in
(3.1), after the already-forced diagonal contents (3.2) are saturated.
The global target additionally contains the integral Newton coupling
between the fibres.
