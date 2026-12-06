# Periodic Hermite top coefficients form a principal-part Toeplitz system

## 1. Setup

Fix integers \(s\ge0\), \(m\ge1\), and put
\[
Q(K)=\prod_{k=0}^s(K-k)^m,\qquad n=(s+1)m.
\]
For \(0\le r<m\), let \(H_{s,r}(K)\) be the unique polynomial of degree
less than \(n\) satisfying
\[
H_{s,r}(k+z)\equiv {z^r\over r!}\pmod {z^m}
\qquad(0\le k\le s).
\]
Write
\[
Q(K)=K^n+q_1K^{n-1}+q_2K^{n-2}+\cdots
\]
and
\[
b_{r,j}=[K^{n-j}]H_{s,r}\qquad(j\ge1).
\]

This note gives an exact finite formula for the \(b_{r,j}\), and then
expresses the **one-fibre** Pascal-tail block as a product of a
principal-part moment matrix, an upper Toeplitz matrix, and an integral
Pascal cardinal matrix.

## 2. Principal parts at the Hermite nodes

For each node \(k\), define
\[
R_k(z)=\prod_{\substack{0\le u\le s\\u\ne k}}(k-u+z)^m,
\qquad
{1\over R_k(z)}=\sum_{a\ge0}\rho_{k,a}z^a.
\]
Near \(K=k\), the interpolation condition gives
\[
{H_{s,r}(k+z)\over Q(k+z)}
={z^{r-m}\over r!R_k(z)}+\text{a power series}.
\]
Therefore the partial-fraction coefficient of \((K-k)^{-\ell}\) is
\[
A_{r;k,\ell}={\rho_{k,m-r-\ell}\over r!},
\qquad 1\le\ell\le m-r.
\tag{2.1}
\]

Expand at infinity:
\[
{H_{s,r}(K)\over Q(K)}
=\sum_{L\ge1}\mu_{r,L}K^{-L}.
\]
Since
\[
(K-k)^{-\ell}
=\sum_{L\ge\ell}{L-1\choose\ell-1}
k^{L-\ell}K^{-L},
\]
equation (2.1) gives the closed moment formula
\[
\boxed{
\mu_{r,L}
=\sum_{k=0}^s
\sum_{\ell=1}^{\min(L,m-r)}
{\rho_{k,m-r-\ell}\over r!}
{L-1\choose\ell-1}k^{L-\ell}.}
\tag{2.2}
\]

## 3. Toeplitz recurrence for the highest coefficients

Multiplying the Laurent expansion by \(Q\) yields
\[
\boxed{
b_{r,j}=\sum_{a=0}^{j-1}q_a\mu_{r,j-a},
\qquad q_0=1.}
\tag{3.1}
\]
Thus the first \(h\) highest coefficients are obtained from the first
\(h\) principal-part moments by the unit upper Toeplitz matrix
\[
\begin{pmatrix}
1\\
q_1&1\\
q_2&q_1&1\\
\vdots&\vdots&\ddots&\ddots
\end{pmatrix}.
\]
Equations (2.2)--(3.1) are valid for every \(s,m,r,h\); they are not a
finite-data conjecture.

The moment matrix is a confluent binomial/Hankel matrix: its \(L\)-th
column is a sum of the sequences
\[
{L-1\choose\ell-1}k^{L-\ell}.
\]
Hence every proposed central determinant is now an explicit finite
difference determinant, rather than a determinant of an implicit
Hermite inverse.

## 4. Closed Pascal-tail cardinal basis

Let the retained tail be
\[
q_0,q_0+1,\ldots,q_0+a-1,\qquad q_0=n-a.
\]
The \(\ell\)-th Pascal cardinal polynomial is
\[
\boxed{
\Phi_\ell(K)=K^{q_0}
\sum_{u=0}^{a-1-\ell}
(-1)^u{q_0+u-1\choose u}(K-1)^{\ell+u},
\quad0\le\ell<a,}
\tag{4.1}
\]
where the \(u=0\) coefficient is \(1\), including when \(q_0=0\).
Indeed (4.1) is the truncation of
\[
K^{q_0}K^{-q_0}(K-1)^\ell=(K-1)^\ell
\]
at order \(a\) around \(K=1\).  Consequently
\[
{1\over i!}\Phi_\ell^{(i)}(1)=\delta_{i\ell}
\qquad(0\le i<a).
\tag{4.2}
\]
This proves directly that the frame is integral and inverse to
\[
E(i,j)={q_0+j\choose i}.
\]

If, on this fixed fibre,
\[
\Pi_{r,\ell}
\]
denotes the periodic-Hermite row after the Pascal column change,
then
\[
\boxed{
\Pi_{r,\ell}
=\sum_{j=0}^{a-1}
b_{r,a-j}[K^{q_0+j}]\Phi_\ell(K).}
\tag{4.3}
\]
Combining (2.2), (3.1), and (4.3) is the one-fibre
principal-part--Toeplitz--Pascal factorization.

It is not yet the global \(S^0\) Ferrers block.  In the central Newton
ordering, every nearby fibre with \(\deg Q_s>T\) can contribute to the
coefficient of \(S^0\) through the constant term of its Newton polynomial.
The correction coefficients \(A_{j,r}\) and their sum
\(\sum_j C_j(0)A_{j,r}\) are given in Note 1532.  Omitting that sum is not
a valid construction of the global central tail.

## 5. The determinant target

Let \(\Pi^{(w)}\) now denote the first \(w\) Pascal columns of the
**Newton-corrected global central block** and the first \(R\) primitive
normal rows, after the prescribed row-content division.  Equations
(2.2)--(4.3) compute each local ingredient, while Note 1532's filtered
Newton recursion assembles them.
The relevant arithmetic invariant is
\[
\Delta_w=\gcd\{\det \Pi^{(w)}_J:|J|=R\}.
\tag{5.1}
\]
The local formulas together with that Newton recursion give every
determinant in (5.1) as an explicit finite binomial sum.  For a prime
\(p>D\), the saturated central block
has full row rank precisely when at least one of these determinants is
nonzero modulo \(p\).

This formulation explains the frequent \(R+1\) phenomenon without
asserting it as a theorem: an \(R\times(R+1)\) block offers \(R+1\)
maximal minors whose Bezout gcd may be a unit even when no distinguished
minor is.  The formula does not prove that their gcd is always
\(D\)-smooth.

## 6. The exact \(D=21\) resonance

At
\[
D=21,\quad h=9,\quad T=123,\quad R=5,
\]
the first six Pascal columns correspond to \(q=123,\ldots,128\).
Modulo \(23\), after exact integral primitive normalization, they have
rank four.  Their unique left relation is
\[
14\beta_1+10\beta_2+13\beta_3+\beta_4=0,
\tag{6.1}
\]
with zero coefficient on \(\beta_5\).  The seventh column pairs with
the left side of (6.1) to \(7\ne0\pmod {23}\), and raises the rank to
five.

Thus
\[
\Delta_6A_{21}=(23),\qquad
\Delta_7A_{21}=A_{21}.
\]
The Newton-corrected Toeplitz--Pascal construction of Note 1532 reproduces
the exact resonance: \(R+1\) columns fail because all six maximal minors
share the residual factor \(23\), while the additional moment column
breaks the common left kernel.  The one-fibre formula (2.2)--(4.3) alone
does not establish this global statement.  This is the smallest
counterexample to the rule that \(R+1\) always suffices.

## 7. Scope

The one-fibre coefficient formula (2.2)--(4.3) is proved in all parameters.
Its exact implementation agrees with independently constructed Hermite
interpolants for the symbolic tests \(D\le10\).

No all-\(D\) nonvanishing theorem for (5.1) is claimed.  The finite
Smith data through \(D=26\) remain evidence only.  The remaining problem
is now precise: control the gcd of maximal minors of the explicit
binomial-moment--Toeplitz--Pascal matrix after forced-content division.

The checker
tools/check-periodic-hermite-top-toeplitz-formula.py verifies the
principal-part formula, Toeplitz recurrence, closed Pascal cardinal
basis, and separately calls the independent global constructor for the
exact \(D=21,p=23\) regression.  The corrected fast global assembly is
verified by tools/scan-central-pascal-resonances.py.
