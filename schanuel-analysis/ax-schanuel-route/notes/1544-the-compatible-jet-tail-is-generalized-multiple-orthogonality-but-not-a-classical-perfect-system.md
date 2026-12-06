# Note 1544. The compatible-jet tail is generalized multiple orthogonality, but not a classical perfect system

## 1. Exact dual functionals

Start with one periodic-Hermite fibre from Note 1535.  Put

\[
 Q(K)=\prod_{k=0}^s(K-k)^m,\quad x=K-s/2,\quad x_k=k-s/2,
\]

and write

\[
 {H_r(K)\over Q(K)}=\sum_{L\ge1}\nu_{r,L}x^{-L}.
\]

For

\[
 {1\over R_k(z)}=\sum_{a\ge0}\rho_{k,a}z^a,\quad
 R_k(z)=\prod_{u\ne k}(k-u+z)^m,
\]

define a linear functional on \(\mathbf Q[x]\) by

\[
 \boxed{
 \mathcal L_r[p]=
 \sum_{k=0}^s\sum_{\ell=1}^{m-r}
 {\rho_{k,m-r-\ell}\over r!(\ell-1)!}
 p^{(\ell-1)}(x_k).}                                  \tag{1.1}
\]

Then Note 1535's coefficient formula is exactly

\[
 \boxed{\nu_{r,L}=\mathcal L_r[x^{L-1}].}             \tag{1.2}
\]

In distribution notation the dual object is

\[
 d\mu_r=
 \sum_{k=0}^s\sum_{\ell=1}^{m-r}
 {(-1)^{\ell-1}\rho_{k,m-r-\ell}\over
  r!(\ell-1)!}\,\delta_{x_k}^{(\ell-1)}.             \tag{1.3}
\]

Indeed its Cauchy transform is

\[
 \boxed{
 \widehat\mu_r(z)=
 \sum_{k,\ell}{\rho_{k,m-r-\ell}\over r!}
 {1\over(z-x_k)^\ell}
 ={H_r(z+s/2)\over Q(z+s/2)}.}                        \tag{1.4}
\]

Thus the principal-part block is literally a multiple moment matrix, but
for **confluent signed distributions**, not for positive Borel measures.
The Pascal and upper-Toeplitz changes of Note 1530 are invertible changes
of the polynomial test basis.  The Newton transport in \(S\) takes finite
linear combinations of the fibre functionals (1.1); there is no general
positivity-preserving operation here, nor a theorem forcing all derivative
masses to cancel.  Consequently Note 1542's full tail is a valid
generalized Hermite--Pade/linear-functional problem, but positivity is not
hidden in the dual coordinates.

For completeness, the exact map to the global tail is as follows.  For a
jet polynomial \(f(z)=\sum_ra_rz^r/r!\), put

\[
 H_{s,f}=\sum_ra_rH_{s,r}.
\]

In the central order \(\sigma_0,\ldots,\sigma_D\), recursively define

\[
 c_{j,f}\equiv {H_{\sigma_j,f}-
 \sum_{u<j}c_{u,f}C_u(\sigma_j)\over C_j(\sigma_j)}
 \pmod {Q_{\sigma_j}},                                \tag{1.5}
\]

and

\[
 \mathscr I_D(f)=\sum_{j=0}^Dc_{j,f}(K)C_j(S).
\]

The global coefficient functionals and the matrix in Note 1542 are

\[
 \Phi_{q,v}(f)=[K^qS^v]\mathscr I_D(f),
 \qquad
 A_{D,h,R}(r;(q,v))=\Phi_{q,v}(z^r/r!).               \tag{1.6}
\]

Equations (1.1) and (1.5)--(1.6) give the requested exact dual-functional
map: (1.1) supplies each fibre's confluent moment functionals, and (1.5)
is the lower-triangular rational coupling between them.  In particular,
the coupling depends on \(D\) and on the Ferrers fibre, unlike a fixed
vector of classical MOP weights.

## 2. Comparison with perfect and AT systems

Mahler's notion of a perfect system requires normality of the complete
Hermite--Pade table, not merely one selected multi-index.  See
[Mahler, *Perfect systems*, Compositio Math. 19 (1968), 95--166](https://www.numdam.org/item/CM_1968__19_2_95_0/).
Our fixed-\(D\) rational vector (1.4) is a legitimate algebraic
Hermite--Pade system, but it cannot be perfect for all indices: the common
denominator \(Q\) clears every component once the allowed denominator
degree reaches \(\deg Q\).  The desired tail full-rank theorem is finite
normality for one restricted index, not Mahler perfectness.

Nikishin's AT criterion starts with a positive measure \(d\sigma\) and
ordinary functions \(u_j\) such that

\[
 \{u_j,xu_j,\ldots,x^{n_j-1}u_j\}_{j=1}^p
\]

is a Chebyshev system; the Markov functions
\(\int u_j(x)/(z-x)\,d\sigma(x)\) then form a perfect system.  This is
Theorem 1 and Definition 5 of
[Nikishin, *On simultaneous Pade approximants*, Math. USSR-Sb. 41
(1982), 409--425](https://www.mathnet.ru/links/51b7eaa2b21e25efe3e789020307774b/sm2815_eng.pdf).

The exact duals (1.3) violate the hypotheses in two independent ways:

1. they contain derivatives of point masses, hence are not Borel measures;
2. their Cauchy transforms have poles of order \(\ell>1\), whereas the
   Cauchy transform of a finite positive atomic measure has only simple
   poles with residues of one sign.

Calling (1.1) a generalized multiple-orthogonality system is correct.
Invoking the classical AT perfectness theorem for it is not.

## 3. It is neither Angelesco nor Nikishin

In an Angelesco system the positive measures live on pairwise disjoint
intervals.  This disjoint-support mechanism is already explicit in
[Angelesco, *Sur deux extensions des fractions continues algebriques*,
C. R. Acad. Sci. Paris 168 (1919), 262--265](https://www.mathnet.ru/links/fa5c31a665c1ea26f0c347a0d90b78f4/ipmp_2184_refs_eng.pdf)
and in the modern orthogonality formulation of
[Aptekarev, *Asymptotics of simultaneously orthogonal polynomials in the
Angelesco case*](https://www.mathnet.ru/links/cde2528f624b60cdfb423390f435ec3a/sm1728_eng.pdf).
All the functionals (1.3), by contrast, are supported on the same nodes
\(x_0,\ldots,x_s\), with confluent derivatives at those nodes.  Artificially
putting copies of a node on disjoint labelled spaces would destroy the
real-line zero-counting argument and is not an Angelesco representation.

A Nikishin system is generated recursively from positive measures on
successive disjoint intervals by Cauchy transforms; its components are
again ordinary signed measures with constant-sign densities on the root
support.  The construction and its perfectness mechanism originate in
[Nikishin's 1980 paper](https://www.mathnet.ru/links/51b7eaa2b21e25efe3e789020307774b/sm2815_eng.pdf);
the general perfectness theorem is proved in
[Fidalgo Prieto--Lopez Lagomasino, *Nikishin systems are perfect*](https://arxiv.org/abs/1001.0554).
Derivative delta masses and shared higher-order poles in (1.3)--(1.4)
cannot arise from that construction.  Hence the present system is not a
classical or degenerate positive Nikishin system.

## 4. Reflection splitting does not restore an AT system

Reflection gives

\[
 \nu_{r,L}=0\quad\hbox{unless}\quad L\equiv (s+1)m-r\pmod2.
\]

In one parity block put \(y=x^2\); the columns
\(L=L_0,L_0+2,\ldots\) become the ordinary moment tests
\(1,y,y^2,\ldots\) for the push-forward confluent functional.  If this
were a classical AT representation

\[
 \widetilde{\mathcal L}_r[p]
 =\int_0^{s^2/4}p(y)w_r(y)\,d\sigma(y)                \tag{4.1}
\]

with \(d\sigma\ge0\), then the one-function Chebyshev condition forces
each \(w_r\) to have a constant nonzero sign.  After one row signature,
all its moments of \(1,y,y^2,\ldots\) must therefore be nonnegative.

The smallest same-parity two-row example already contradicts this.  For
\(s=1,m=4\), rows \(r=1,3\) and columns \(L=1,3\) give

\[
 \begin{pmatrix}20&-1\\[1mm]1/3&1/12\end{pmatrix}.     \tag{4.2}
\]

For \(s=1,m=5\) they give

\[
 \begin{pmatrix}-70&5/2\\[1mm]-5/3&-1/12\end{pmatrix}.\tag{4.3}
\]

The first row in each matrix has moments of \(1\) and \(y\) with opposite
signs.  Moreover the product of all four entries is negative, invariant
under arbitrary row and column signatures.  Therefore reflection parity
does not recover a positive AT/Chebyshev moment system.

Note 1535's failure of total positivity **by itself** would not exclude
every abstract AT realization: total positivity is basis- and order-
dependent, and AT only imposes the relevant Chebyshev determinants.  What
does exclude the natural realization is the exact functional map (1.1),
followed by the parity push-forward (4.1) and the sign contradiction
(4.2)--(4.3).  An unrelated invertible change of all moment columns might
hide these signs, but then it would no longer identify the Ferrers tail
with the monomial moment conditions required by the classical theorem.

## 5. What remains usable from multiple orthogonality

The useful import is algebraic rather than positivity-based:

* regard (4.3) of Note 1542 as a type-I generalized Hermite--Pade problem
  over the linear functionals (1.1);
* use minimal approximant bases, block-Hankel displacement, and nearest-
  neighbour recurrences as algorithms for the tail matrix;
* prove finite normality of the single Ferrers multi-index directly.

Classical perfect/AT/Angelesco/Nikishin theorems do not supply that finite
normality.  In particular, the number and coefficients of the functionals
depend on \(D,m,r\), and the global Newton coupling mixes fibres; there is
no fixed positive vector of measures whose full multi-index table contains
all the matrices \(A_{D,h,R}\).

`tools/check-mop-classification-obstruction.py` verifies the exact
delta-derivative moment map, the presence of higher derivative masses, and
the minimal even/odd parity-AT sign obstructions.
