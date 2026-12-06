# Note 1678. The higher-jet Schur tower remains a confluent alternant; Bareiss isolates the content question

## 1. Every normalized extra jet is one more repeated knot

Keep the notation of Note 1675:

\[
 Q(X)=\prod_{n=1}^S(X-x_n),\qquad N=ST,
\]

and let \(h_\beta\) be the degree-below-\(N\) Hermite representative of
\(X^\beta\) modulo \(Q^T\).  Write

\[
 X^\beta-h_\beta(X)=Q(X)^T d_\beta(X).
\]

For \(k\geq0\), define the level-\(k\) residual matrix by

\[
 R_k(n,\beta):={d_\beta^{(k)}(x_n)\over k!}
 =[x_1^T,\ldots,x_n^{T+k+1},\ldots,x_S^T]X^\beta .       \tag{1.1}
\]

The equality is the repeated-argument derivative identity for divided
differences.  Thus the second extra jet is not a new kind of object: it
adds two copies of the selected knot rather than one, and level \(k\)
adds \(k+1\) copies.

This statement uses normalized quotient jets.  The actual ordinary jets
are triangular combinations of them.  Indeed,

\[
 { (X^\beta-h_\beta)^{(T+k)}(x_n)\over (T+k)!}
 =\sum_{r=0}^k
 { (Q^T)^{(T+k-r)}(x_n)\over (T+k-r)!}
 R_r(n,\beta).                                             \tag{1.2}
\]

The diagonal coefficient is \(Q'(x_n)^T\neq0\).  For the first two
levels this reads

\[
 \begin{aligned}
 {(X^\beta-h_\beta)^{(T)}(x_n)\over T!}
   &=Q'(x_n)^T R_0(n,\beta),\\
 {(X^\beta-h_\beta)^{(T+1)}(x_n)\over (T+1)!}
   &=Q'(x_n)^T R_1(n,\beta)
     +{(Q^T)^{(T+1)}(x_n)\over(T+1)!}R_0(n,\beta).
                                                               \tag{1.3}
 \end{aligned}
\]

Euler jets give another lower-triangular change of rows with nonzero
diagonal.  Hence ordinary, Euler, and quotient-jet towers have the same
rank and the same zero/nonzero pattern of full block determinants, but
not the same arithmetic content.

## 2. The exact iterated Schur tower

Choose disjoint blocks \(\Gamma_0,\Gamma_1,\ldots\), each containing
\(S\) nonpolynomial frequencies and disjoint from
\(P_0=\{0,1,\ldots,N-1\}\).  Put

\[
 A_\ell=
 \bigl(R_k(n,\beta)\bigr)_{
       0\leq k<\ell,\ 1\leq n\leq S;
       \ \beta\in\Gamma_0\cup\cdots\cup\Gamma_{\ell-1}},
 \qquad \Delta_\ell=\det A_\ell,                              \tag{2.1}
\]

with \(A_0\) empty and \(\Delta_0=1\).  If \(\Delta_\ell\neq0\), the
next normalized block after eliminating all earlier blocks is

\[
 K_\ell(\Gamma)=R_\ell(\Gamma)
 -R_\ell(\Gamma_{<\ell})A_\ell^{-1}R_{<\ell}(\Gamma).          \tag{2.2}
\]

Every scalar entry is a bordered determinant divided by \(\Delta_\ell\).
For a full block \(\Gamma_\ell\), Schur's identity gives the telescoping
field identity

\[
 \det K_\ell(\Gamma_\ell)={\Delta_{\ell+1}\over\Delta_\ell}.
                                                                    \tag{2.3}
\]

More generally, for \(q\) selected next rows and columns,

\[
 \det\bigl(\Delta_\ell K_{\ell;I,J}\bigr)
 =\Delta_\ell^{q-1}
   \det\begin{pmatrix}A_\ell&B_J\\ C_I&D_{I,J}\end{pmatrix}. \tag{2.4}
\]

Equations (2.1)--(2.4) are the desired inductive normal form.  There is
no structural break at the second jet over the field.

## 3. The three requested small normal forms

The notation \([a^r,b^s]f\) means a confluent divided difference with
\(r\) copies of \(a\) and \(s\) copies of \(b\).

### 3.1 Two centres and base multiplicity one

For \(S=2,T=1\),

\[
 R_0(\beta)=
 \binom{[x_1^2,x_2]X^\beta}{[x_1,x_2^2]X^\beta},\qquad
 R_1(\beta)=
 \binom{[x_1^3,x_2]X^\beta}{[x_1,x_2^3]X^\beta}.              \tag{3.1}
\]

For a first pivot pair \(\Gamma_0=(\gamma_1,\gamma_2)\), the second
extra-jet normal form is exactly

\[
 K_1(\delta)=R_1(\delta)
 -R_1(\Gamma_0)R_0(\Gamma_0)^{-1}R_0(\delta).                 \tag{3.2}
\]

Each entry of (3.2) is a three-by-three bordered minor divided by
\(\Delta_1=\det R_0(\Gamma_0)\), and for a second pair
\(\Gamma_1\),

\[
 \det K_1(\Gamma_1)=
 {\det\binom{R_0(\Gamma_0,\Gamma_1)}
                  {R_1(\Gamma_0,\Gamma_1)}}
  {\det R_0(\Gamma_0)}.                                      \tag{3.3}
\]

### 3.2 Two centres and base multiplicity two

For \(S=2,T=2\), the same formula holds with

\[
 R_0(\beta)=
 \binom{[x_1^3,x_2^2]X^\beta}{[x_1^2,x_2^3]X^\beta},\qquad
 R_1(\beta)=
 \binom{[x_1^4,x_2^2]X^\beta}{[x_1^2,x_2^4]X^\beta}.          \tag{3.4}
\]

Thus increasing the old multiplicity changes only the fixed background
multiset; it does not change the Schur recursion.

### 3.3 Three centres and base multiplicity one

For \(S=3,T=1\),

\[
 \begin{aligned}
 R_0(n,\beta)&=[x_1,\ldots,x_n^2,\ldots,x_3]X^\beta,\\
 R_1(n,\beta)&=[x_1,\ldots,x_n^3,\ldots,x_3]X^\beta.
                                                               \tag{3.5}
 \end{aligned}
\]

Now \(R_0(\Gamma_0)\) and \(K_1(\Gamma_1)\) are three-by-three, every
second-level entry is a four-by-four bordered minor divided by
\(\Delta_1\), and

\[
 \det K_1(\Gamma_1)=\Delta_2/\Delta_1.                        \tag{3.6}
\]

These are exact normal forms, not numerical experiments.  In all three
cases the second-level object is generally a ratio of determinants; it
does not collapse to one scalar repeated-knot divided difference.

## 4. Why the complete alternant still proves qualitative nonvanishing

Adjoin to the polynomial frequencies \(P_0\) the frequencies in
\(\Gamma_0,\ldots,\Gamma_{L-1}\).  Form the complete confluent
alternant with jets of orders \(0,\ldots,T+L-1\) at every centre.
Eliminating the polynomial block first and then applying (1.2) gives,
up to the explicit row-permutation sign,

\[
 \det \mathcal E_L
 =\det B_0\,
   \left(\prod_{n=1}^S Q'(x_n)^{TL}\right)\Delta_L,           \tag{4.1}
\]

where \(B_0\) is the base polynomial Hermite matrix.  With derivatives
divided by their factorials,

\[
 \det B_0=\prod_{a<b}(x_b-x_a)^{T^2}.                         \tag{4.2}
\]

For positive distinct centres and distinct real frequencies,
\(X^\beta=e^{\beta\log X}\) is an extended complete Chebyshev system.
After sorting rows and columns, \(\mathcal E_L\) is a strictly signed
confluent exponential alternant.  Therefore \(\Delta_L\neq0\) at every
finite level.  This supplies exactly the qualitative conclusion that
the first-layer argument of Note 1675 left open: consecutive higher
jets remain embedded in a larger complete alternant.

This does not assert that every displayed Schur matrix is entrywise or
totally positive in the original block ordering.  The polynomial and
nonpolynomial frequency blocks need not be contiguous after sorting,
and a non-principal Schur complement can acquire checkerboard signs.
What follows unconditionally is the nonvanishing and computable sign of
the complete block determinant.

## 5. Naive clearing fails to telescope, but Bareiss removes the artificial powers

Over the field, (2.3) telescopes:

\[
 \prod_{\ell=0}^{L-1}\det K_\ell=\Delta_L.                   \tag{5.1}
\]

But clearing the common denominator \(\Delta_\ell\) entry by entry in
an \(S\)-by-\(S\) block gives instead

\[
 \det(\Delta_\ell K_\ell)
 =\Delta_\ell^{S-1}\Delta_{\ell+1}.                           \tag{5.2}
\]

The extra power \(\Delta_\ell^{S-1}\) shows why clearing every entry and
then taking a determinant is a bad height ledger.  It is not, however,
an intrinsic obstruction.  If rows and columns are adjoined one at a
time, Desnanot--Jacobi gives

\[
 \det M_{r+1}\det M_{r-1}
 =\det M_r\det M'_r-\det M_r^{\nearrow}\det M_r^{\swarrow}.    \tag{5.3}
\]

Consequently the Bareiss numerator at step \(r+1\) is exactly divisible
by the preceding pivot \(\det M_{r-1}\).  Fraction-free elimination
therefore computes the larger alternant minors with exact divisions and
does **not** accumulate the artificial product of all powers displayed
in (5.2).  Equivalently, (5.2) is the block Sylvester identity, while a
scalar Bareiss refinement supplies the internal cancellations that its
left side conceals.

This exact division must not be confused with primitive saturation.
Bareiss removes denominators forced by one chosen nested pivot chain.
It does not prove that the bordered minors in
\(\Delta_\ell K_\ell\) have a common factor \(\Delta_\ell\), and it does
not compute the gcd of *all* maximal minors of the orbit--Hermite matrix.
That latter determinantal divisor is the Fitting content relevant to a
primitive integral kernel.  Nor does exact division give a small
Archimedean height: the surviving objects are still large confluent
alternant minors.

Consequently the Schur tower answers the structural question but not the
selected-place estimate:

1. second and higher extra jets do remain repeated-knot
   divided-difference determinant minors;
2. their full block determinants are nonzero by one larger confluent
   Chebyshev alternant;
3. individual higher-level entries are determinant ratios, not single
   positive divided differences;
4. Bareiss exact division avoids fake accumulated determinant powers,
   but quantitative lower bounds and the full Fitting content remain
   separate; no nonvanishing statement here is being used as such a
   bound.

`tools/check-higher-jet-schur-tower.py` verifies (1.1)--(1.3), all three
small normal forms, the Schur identities (2.3)--(2.4), a symbolic
Desnanot--Jacobi exact division, and the complete alternant factorization
(4.1) in exact rational examples.
